"""
Takadimi Project Configuration
Edit these settings before running generate.py
"""
import os

# ── Paths ──────────────────────────────────────────────────────────────────────
BASE_DIR      = os.path.dirname(os.path.abspath(__file__))
SYLLABLES_DIR = os.path.join(BASE_DIR, 'syllables')
CLICK_FILE    = os.path.join(SYLLABLES_DIR, 'Perc_Clap_hi.wav')
OUTPUT_DIR    = os.path.join(BASE_DIR, 'output')

# ── Generation settings ────────────────────────────────────────────────────────
TEMPOS = [57, 67, 80, 90, 104, 120]   # BPM values to generate
LOOPS  = 40                             # How many times each pattern repeats

# ── Audio settings ─────────────────────────────────────────────────────────────
TARGET_RATE  = 44100    # Sample rate (Hz)
CLICK_VOLUME = 0.6      # Click volume relative to syllables (0.0 - 1.0)
CLICK_TRIM_MS = 60      # Trim click sound to this length (ms)

# ── Video settings ─────────────────────────────────────────────────────────────
VIDEO_WIDTH  = 1280
VIDEO_HEIGHT = 720
VIDEO_CRF    = 23       # Lower = better quality, larger file (18-28 is good range)
AUDIO_BITRATE = '192k'

# ── Title card colours ─────────────────────────────────────────────────────────
BG_COLOR     = (15, 15, 30)       # Dark navy background
ACCENT_COLOR = (255, 200, 60)     # Warm gold — category label, syllables, rules
TEXT_COLOR   = (240, 240, 240)    # Near white — pattern name
DIM_COLOR    = (120, 120, 150)    # Muted blue-grey — BPM label

# ── Font paths ─────────────────────────────────────────────────────────────────
# On Windows these will be different — see README for alternatives
import platform
if platform.system() == 'Windows':
    FONT_BOLD = 'C:/Windows/Fonts/arialbd.ttf'
    FONT_REG  = 'C:/Windows/Fonts/arial.ttf'
elif platform.system() == 'Darwin':  # macOS
    FONT_BOLD = '/System/Library/Fonts/Helvetica.ttc'
    FONT_REG  = '/System/Library/Fonts/Helvetica.ttc'
else:  # Linux
    FONT_BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    FONT_REG  = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
