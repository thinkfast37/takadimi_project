"""
Takadimi Rhythm Video Generator — Main Runner
Usage:
    python generate.py                        # generate all patterns
    python generate.py --category "1-Beat Straight"
    python generate.py --list                 # list all categories and patterns
    python generate.py --pattern "Gallop" --bpm 90
"""

import os
import sys
import time
import argparse
from collections import Counter, defaultdict

from config import OUTPUT_DIR, TEMPOS, LOOPS
from engine import load_assets, render_video, safe_filename
from patterns import PATTERNS


def list_patterns():
    cats = defaultdict(list)
    for name, cat, syl, time_sig, _ in PATTERNS:
        cats[cat].append(name)
    total_videos = len(PATTERNS) * len(TEMPOS)
    print(f"\n{'─'*60}")
    print(f"  TAKADIMI PATTERNS  ({len(PATTERNS)} patterns × {len(TEMPOS)} tempos = {total_videos} videos)")
    print(f"{'─'*60}")
    for cat, names in cats.items():
        print(f"\n  {cat}  ({len(names)} patterns)")
        for n in names:
            print(f"    • {n}")
    print(f"\n  Tempos: {TEMPOS}")
    print(f"  Loops per file: {LOOPS}")
    print(f"  Output dir: {OUTPUT_DIR}")
    print()


def generate(patterns_to_run, tempos, loops, out_dir, force=False):
    print(f"\nLoading audio assets...")
    syllable_audio, click_audio = load_assets()
    print(f"Assets loaded. Generating {len(patterns_to_run) * len(tempos)} videos...\n")

    os.makedirs(out_dir, exist_ok=True)

    total = len(patterns_to_run) * len(tempos)
    count = 0
    failures = []
    t_start = time.time()

    for pattern_name, category, syllables_str, time_sig, beats_list in patterns_to_run:
        cat_dir = os.path.join(out_dir, safe_filename(category))
        os.makedirs(cat_dir, exist_ok=True)

        for bpm in tempos:
            count += 1
            fname = f"{safe_filename(pattern_name)}_{bpm}bpm.mp4"
            out_path = os.path.join(cat_dir, fname)

            # Skip if already exists (allows resuming interrupted runs)
            if not force and os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
                print(f"[{count:3d}/{total}] SKIP (exists): {category} / {fname}")
                continue

            t0 = time.time()
            ok, err = render_video(
                pattern_name, syllables_str, category,
                beats_list, bpm, loops,
                syllable_audio, click_audio,
                out_path, time_sig
            )
            elapsed = time.time() - t0

            if ok:
                size_kb = os.path.getsize(out_path) / 1024
                print(f"[{count:3d}/{total}] OK  {elapsed:4.1f}s  {size_kb:6.0f}KB  {category} / {fname}")
            else:
                print(f"[{count:3d}/{total}] FAIL: {category} / {fname}")
                print(f"         Error: {err[:200]}")
                failures.append((category, fname, err))

    total_time = time.time() - t_start
    print(f"\n{'─'*60}")
    print(f"Done! {count - len(failures)}/{total} videos generated in {total_time:.0f}s")
    print(f"Output: {out_dir}")
    if failures:
        print(f"\nFailures ({len(failures)}):")
        for cat, fname, err in failures:
            print(f"  {cat} / {fname}")
    print()


def main():
    parser = argparse.ArgumentParser(
        description='Generate Takadimi rhythm practice videos')
    parser.add_argument('--list', action='store_true',
                        help='List all available categories and patterns')
    parser.add_argument('--category', type=str, default=None,
                        help='Only generate patterns in this category')
    parser.add_argument('--pattern', type=str, default=None,
                        help='Only generate this specific pattern (by name)')
    parser.add_argument('--bpm', type=int, default=None,
                        help='Only generate at this tempo (overrides config)')
    parser.add_argument('--loops', type=int, default=LOOPS,
                        help=f'Number of loops per file (default: {LOOPS})')
    parser.add_argument('--out', type=str, default=OUTPUT_DIR,
                        help=f'Output directory (default: {OUTPUT_DIR})')
    parser.add_argument('--force', action='store_true',
                        help='Overwrite existing files (default: skip existing)')
    args = parser.parse_args()

    if args.list:
        list_patterns()
        return

    # Filter patterns
    patterns_to_run = PATTERNS
    if args.category:
        patterns_to_run = [p for p in patterns_to_run if p[1] == args.category]
        if not patterns_to_run:
            # Fuzzy match
            available = sorted(set(p[1] for p in PATTERNS))
            print(f"Category '{args.category}' not found. Available:")
            for c in available:
                print(f"  {c}")
            sys.exit(1)

    if args.pattern:
        patterns_to_run = [p for p in patterns_to_run
                           if args.pattern.lower() in p[0].lower()]
        if not patterns_to_run:
            print(f"No patterns matching '{args.pattern}'")
            sys.exit(1)

    # Filter tempos
    tempos = [args.bpm] if args.bpm else TEMPOS

    print(f"Takadimi Video Generator")
    print(f"  Patterns : {len(patterns_to_run)}")
    print(f"  Tempos   : {tempos}")
    print(f"  Loops    : {args.loops}")
    print(f"  Output   : {args.out}")
    print(f"  Force    : {'yes (overwriting existing)' if args.force else 'no (skipping existing)'}")

    generate(patterns_to_run, tempos, args.loops, args.out, force=args.force)


if __name__ == '__main__':
    main()
