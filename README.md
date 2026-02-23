# Takadimi Rhythm Video Generator

Generates MP4 practice videos for all takadimi rhythm patterns at multiple tempos.
Each video is a static title card (pattern name + syllables + BPM) with looped audio.

---

## Requirements

### Python packages
```
pip install -r requirements.txt
```

### ffmpeg (required — handles audio/video encoding)

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**
Download from https://ffmpeg.org/download.html and add to your PATH.
Or install via winget: `winget install ffmpeg`

**Linux (Ubuntu/Debian):**
```bash
sudo apt install ffmpeg
```

Verify it works: `ffmpeg -version`

---

## Project structure

```
takadimi_project/
├── generate.py        ← main runner (run this)
├── engine.py          ← audio/video rendering engine
├── patterns.py        ← all 64 rhythm pattern definitions
├── config.py          ← settings (tempos, loops, colours, paths)
├── requirements.txt
├── syllables/
│   ├── ta.wav         ← your recorded syllables
│   ├── ka.wav
│   ├── di.wav
│   ├── mi.wav
│   ├── ki.wav
│   ├── da.wav
│   └── Perc_Clap_hi.wav  ← metronome click sound
└── output/            ← generated videos appear here (created automatically)
```

---

## Usage

### Generate everything (384 videos)
```bash
python generate.py
```
Videos are organised into subfolders by category inside `output/`.
**This will take 30–60 minutes depending on your machine.**

Runs are resumable — if interrupted, re-running will skip already-completed files.

### Generate one category at a time
```bash
python generate.py --category "1-Beat Straight"
python generate.py --category "2-Beat Straight"
python generate.py --category "1-Measure Straight"
python generate.py --category "2-Measure Straight"
python generate.py --category "1-Beat Triplet"
python generate.py --category "2-Beat Triplet"
python generate.py --category "1-Measure Triplet"
python generate.py --category "Mixed Feel"
```

### Generate a single pattern at a specific tempo (useful for testing)
```bash
python generate.py --pattern "Four 16th Notes" --bpm 90
python generate.py --pattern "Gallop" --bpm 120
```

### List all available categories and patterns
```bash
python generate.py --list
```

### Override loops (e.g. 4 loops for quick testing)
```bash
python generate.py --category "1-Beat Straight" --loops 4
```

---

## Configuration (config.py)

| Setting | Default | Description |
|---|---|---|
| `TEMPOS` | [57, 67, 80, 90, 104, 120] | BPM values to generate |
| `LOOPS` | 40 | How many times each pattern repeats |
| `CLICK_VOLUME` | 0.6 | Click volume (0.0–1.0) |
| `VIDEO_CRF` | 23 | Video quality (18=best, 28=smaller) |
| `BG_COLOR` | (15, 15, 30) | Title card background (dark navy) |
| `ACCENT_COLOR` | (255, 200, 60) | Syllables / rules colour (gold) |

---

## Fonts

The config auto-detects your OS and picks an appropriate font:
- **Windows:** Arial (built-in)
- **macOS:** Helvetica (built-in)
- **Linux:** DejaVu Sans (usually pre-installed)

If you get a font error, edit `config.py` and point `FONT_BOLD` and `FONT_REG`
to any `.ttf` file on your system.

---

## Output file naming

Files are named: `{PatternName}_{bpm}bpm.mp4`
Organised into subfolders: `output/{Category}/`

Example:
```
output/
├── 1-Beat_Straight/
│   ├── Four_16th_Notes_57bpm.mp4
│   ├── Four_16th_Notes_67bpm.mp4
│   ...
├── 1-Beat_Triplet/
│   ├── Full_Triplet_57bpm.mp4
│   ...
```

---

## Estimated run time

| Category | Videos | Est. time |
|---|---|---|
| 1-Beat Straight | 48 | ~5 min |
| 2-Beat Straight | 54 | ~8 min |
| 1-Measure Straight | 84 | ~15 min |
| 2-Measure Straight | 36 | ~12 min |
| 1-Beat Triplet | 36 | ~5 min |
| 2-Beat Triplet | 42 | ~7 min |
| 1-Measure Triplet | 36 | ~10 min |
| Mixed Feel | 48 | ~10 min |
| **Total** | **384** | **~60–90 min** |

Times depend on your CPU. The engine is single-threaded — if you want to
speed it up, you can run multiple category commands in parallel in separate
terminal windows.
