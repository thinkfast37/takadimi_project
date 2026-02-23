"""
Takadimi Audio/Video Engine
Core rendering functions — audio synthesis, title card, video output.
"""

import numpy as np
import scipy.io.wavfile as wav
import subprocess
import tempfile
import os
from PIL import Image, ImageDraw, ImageFont
from config import *


# ─── Asset loader ─────────────────────────────────────────────────────────────

def load_wav_resampled(path, rate=TARGET_RATE):
    """Load any WAV file as mono int16 at target sample rate via ffmpeg."""
    cmd = [
        'ffmpeg', '-i', path,
        '-ar', str(rate),
        '-ac', '1',
        '-f', 's16le',
        '-acodec', 'pcm_s16le',
        'pipe:1',
        '-loglevel', 'quiet'
    ]
    result = subprocess.run(cmd, capture_output=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed loading {path}: {result.stderr.decode()}")
    return np.frombuffer(result.stdout, dtype=np.int16).copy()


def load_assets():
    """Load all syllable WAVs and the click sound. Returns (syllable_dict, click_array)."""
    syllable_names = ['ta', 'ka', 'di', 'mi', 'ki', 'da']
    syllable_audio = {}
    for name in syllable_names:
        path = os.path.join(SYLLABLES_DIR, f'{name}.wav')
        if not os.path.exists(path):
            raise FileNotFoundError(f"Syllable file not found: {path}")
        syllable_audio[name] = load_wav_resampled(path)

    if not os.path.exists(CLICK_FILE):
        raise FileNotFoundError(f"Click file not found: {CLICK_FILE}")
    click_raw = load_wav_resampled(CLICK_FILE)

    # Trim and fade the click
    click_len = int(CLICK_TRIM_MS * TARGET_RATE / 1000)
    click_len = min(click_len, len(click_raw))
    click_f = click_raw[:click_len].astype(np.float64)
    fade_n = click_len // 4
    if fade_n > 0:
        click_f[click_len - fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    click_f *= CLICK_VOLUME
    click_audio = np.round(click_f).astype(np.int16)

    return syllable_audio, click_audio


# ─── Audio rendering ──────────────────────────────────────────────────────────

def get_voiced_length(audio):
    """Find the sample index where the voiced portion ends (trailing silence removed)."""
    win = int(0.005 * TARGET_RATE)  # 5ms analysis window
    last_active = 0
    max_e = float(np.abs(audio).max())
    if max_e == 0:
        return 0
    for i in range(0, len(audio) - win, win):
        e = float(np.sqrt(np.mean(audio[i:i+win].astype(np.float64) ** 2)))
        if e > max_e * 0.05:
            last_active = i + win
    return last_active


def prepare_syllable(audio, max_samples):
    """
    Trim syllable to fit within max_samples.
    Uses the natural voiced length if it fits, otherwise hard-trims.
    Applies a short fade-out to avoid clicks.
    """
    voiced_end = get_voiced_length(audio)
    trim_end = min(voiced_end + int(0.01 * TARGET_RATE), len(audio), max_samples)
    trim_end = max(trim_end, 1)
    trimmed = audio[:trim_end].astype(np.float64).copy()
    fade_len = min(int(0.02 * TARGET_RATE), len(trimmed) // 4)
    if fade_len > 0:
        trimmed[len(trimmed) - fade_len:] *= np.linspace(1.0, 0.0, fade_len)
    return np.round(trimmed).astype(np.int16)


def mix_into(base, overlay, position):
    """Mix overlay into base buffer starting at position (in-place, clipped)."""
    avail = len(base) - position
    if avail <= 0:
        return
    n = min(len(overlay), avail)
    base[position:position + n] = np.clip(
        base[position:position + n].astype(np.int32) + overlay[:n].astype(np.int32),
        -32768, 32767
    ).astype(np.int16)


def render_audio(beats_list, bpm, loops, syllable_audio, click_audio):
    """
    Render a rhythm pattern to a numpy int16 audio array.

    beats_list: [(beat_type, slots), ...]
        beat_type: 'straight' (4 slots) or 'triplet' (3 slots)
        slots:     list of syllable names or None for rests

    Each beat independently calculates its slot duration based on type.
    The click fires on the first slot of every beat.
    """
    beat_dur_sec = 60.0 / bpm

    # Pre-calculate sample layout for one loop
    beat_info = []
    loop_samples = 0
    for beat_type, slots in beats_list:
        n_slots = len(slots)  # should be 3 (triplet) or 4 (straight)
        slot_sec = beat_dur_sec / n_slots
        slot_samples = int(round(slot_sec * TARGET_RATE))
        beat_info.append((slot_samples, slots))
        loop_samples += slot_samples * n_slots

    total_samples = loop_samples * loops
    output = np.zeros(total_samples, dtype=np.int16)

    # Cache for prepared syllables keyed by (name, max_samples)
    prep_cache = {}

    def get_prepped(name, max_samples):
        key = (name, max_samples)
        if key not in prep_cache:
            prep_cache[key] = prepare_syllable(syllable_audio[name], max_samples)
        return prep_cache[key]

    for loop in range(loops):
        base = loop * loop_samples
        beat_pos = 0

        for slot_samples, slots in beat_info:
            max_syl = int(slot_samples * 0.85)

            for i, syl in enumerate(slots):
                pos = base + beat_pos + i * slot_samples
                # Click on beat downbeat (first slot of each beat)
                if i == 0:
                    mix_into(output, click_audio, pos)
                if syl is not None:
                    mix_into(output, get_prepped(syl, max_syl), pos)

            beat_pos += slot_samples * len(slots)

    return output


# ─── Title card ───────────────────────────────────────────────────────────────

def make_title_card(pattern_name, syllables, category, bpm, time_sig="4/4"):
    """Render a 1280×720 title card image for the given pattern/tempo."""
    W, H = VIDEO_WIDTH, VIDEO_HEIGHT
    img = Image.new('RGB', (W, H), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Horizontal rule lines
    draw.line([(80, 155), (W - 80, 155)], fill=ACCENT_COLOR, width=2)
    draw.line([(80, H - 155), (W - 80, H - 155)], fill=ACCENT_COLOR, width=2)

    # Category label
    draw.text(
        (W // 2, 100),
        category.upper(),
        font=ImageFont.truetype(FONT_REG, 30),
        fill=ACCENT_COLOR,
        anchor='mm'
    )

    # Pattern name (auto-shrink for long names)
    name_size = 72 if len(pattern_name) <= 22 else 54
    draw.text(
        (W // 2, H // 2 - 70),
        pattern_name,
        font=ImageFont.truetype(FONT_BOLD, name_size),
        fill=TEXT_COLOR,
        anchor='mm'
    )

    # Syllable display
    syl_size = 48 if len(syllables) <= 28 else 36
    draw.text(
        (W // 2, H // 2 + 40),
        syllables,
        font=ImageFont.truetype(FONT_BOLD, syl_size),
        fill=ACCENT_COLOR,
        anchor='mm'
    )

    # Tempo (and time sig if non-4/4)
    tempo_str = f"\u2669 = {bpm} BPM"
    if time_sig and time_sig != "4/4":
        tempo_str = f"{time_sig}  |  \u2669 = {bpm} BPM"
    draw.text(
        (W // 2, H - 100),
        tempo_str,
        font=ImageFont.truetype(FONT_REG, 38),
        fill=DIM_COLOR,
        anchor='mm'
    )

    return img


# ─── Video output ─────────────────────────────────────────────────────────────

def safe_filename(s):
    """Convert a string to a safe filename."""
    return ''.join(c if c.isalnum() or c in '-_ ' else '_' for c in s).replace(' ', '_')


def render_video(pattern_name, syllables_str, category, beats_list,
                 bpm, loops, syllable_audio, click_audio, out_path, time_sig="4/4"):
    """
    Render a complete video: title card image + rhythm audio → MP4.
    Returns True on success, False on failure.
    """
    audio = render_audio(beats_list, bpm, loops, syllable_audio, click_audio)

    tmp_wav = tempfile.mktemp(suffix='.wav')
    tmp_png = tempfile.mktemp(suffix='.png')

    try:
        wav.write(tmp_wav, TARGET_RATE, audio)
        card = make_title_card(pattern_name, syllables_str, category, bpm, time_sig)
        card.save(tmp_png)

        result = subprocess.run([
            'ffmpeg', '-y',
            '-loop', '1', '-i', tmp_png,
            '-i', tmp_wav,
            '-c:v', 'libx264',
            '-tune', 'stillimage',
            '-crf', str(VIDEO_CRF),
            '-c:a', 'aac',
            '-b:a', AUDIO_BITRATE,
            '-pix_fmt', 'yuv420p',
            '-shortest',
            out_path
        ], capture_output=True)

        return result.returncode == 0, result.stderr.decode() if result.returncode != 0 else ''

    finally:
        for f in [tmp_wav, tmp_png]:
            if os.path.exists(f):
                os.unlink(f)
