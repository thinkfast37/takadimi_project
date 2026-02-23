"""
Generate YouTube metadata CSV for all 384 Takadimi videos.
Outputs: youtube_metadata.csv
"""

import csv
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from patterns import PATTERNS
from config import TEMPOS

# ── Category descriptions ──────────────────────────────────────────────────────

CATEGORY_DESCRIPTIONS = {
    "1-Beat Straight": "single-beat patterns using 16th note subdivisions (Ta-ka-Di-mi). These are the fundamental building blocks of rhythm.",
    "2-Beat Straight": "two-beat patterns using 16th note subdivisions. These span two beats and include classic grooves like the Habanera and ska offbeats.",
    "1-Measure Straight": "full four-beat measure patterns using 16th note subdivisions. Complete grooves including tresillo, funk patterns, and bossa nova feel.",
    "2-Measure Straight": "two-bar phrase patterns using 16th note subdivisions. Extended grooves including son clave, rumba clave, and classic pop/R&B phrases.",
    "1-Beat Triplet": "single-beat patterns using triplet subdivisions (Ta-ki-da). The shuffle beat and other essential triplet building blocks.",
    "2-Beat Triplet": "two-beat patterns using triplet subdivisions. Classic shuffle grooves, jazz swing feel, and blues phrases.",
    "1-Measure Triplet": "full four-beat measure patterns using triplet subdivisions. Complete shuffle grooves, Motown 12/8 feel, gospel, and Afrobeat.",
    "Mixed Feel": "patterns that combine straight 16th notes and triplet subdivisions within the same measure. Advanced grooves used in neo-soul, trap, gospel, and Afrobeat.",
}

# ── Genre/feel tags per category ──────────────────────────────────────────────

CATEGORY_TAGS = {
    "1-Beat Straight": "funk, latin, pop, rock, country, hip-hop, R&B",
    "2-Beat Straight": "tango, ska, reggae, folk, pop, blues, funk",
    "1-Measure Straight": "afro-cuban, funk, bossa nova, ska, latin, pop, R&B",
    "2-Measure Straight": "salsa, latin jazz, afro-cuban, pop, R&B, soul",
    "1-Beat Triplet": "blues, jazz, gospel, shuffle, swing, R&B",
    "2-Beat Triplet": "blues, rock shuffle, jazz, gospel, Afrobeat",
    "1-Measure Triplet": "blues, Motown, soul, gospel, Afrobeat, 12/8",
    "Mixed Feel": "neo-soul, trap, hip-hop, gospel, Afrobeat, J Dilla, D'Angelo",
}

# ── Playlist names (fill in URLs after creating playlists) ────────────────────

PLAYLIST_SECTION = """
📋 PLAYLISTS
▶ All Patterns (Master): [add link]
▶ 1-Beat Straight: [add link]
▶ 2-Beat Straight: [add link]
▶ 1-Measure Straight: [add link]
▶ 2-Measure Straight: [add link]
▶ 1-Beat Triplet: [add link]
▶ 2-Beat Triplet: [add link]
▶ 1-Measure Triplet: [add link]
▶ Mixed Feel: [add link]
""".strip()

COMMON_FOOTER = """
🎹 HOW TO PRACTICE
1. Listen through once at this tempo without playing
2. Say the syllables out loud along with the audio
3. Play along once you can speak it comfortably
4. Move to the next tempo when this one feels automatic

📖 TAKADIMI SYSTEM
Straight (16th notes): Ta = beat | ka = e | Di = and | mi = a
Triplet: Ta = beat | ki = middle | da = upbeat

🎬 INTRO VIDEO: [add link]
""".strip()

COMMON_TAGS = [
    "takadimi", "rhythm practice", "music practice", "rhythm training",
    "piano practice", "music theory", "rhythm exercises", "metronome",
    "sight reading rhythm", "music education", "piano lesson",
    "rhythm internalization", "takida", "16th notes", "triplets",
]


def safe_filename(s):
    return ''.join(c if c.isalnum() or c in '-_ ' else '_' for c in s).replace(' ', '_')


def generate_title(pattern_name, category, bpm):
    return f"Takadimi — {pattern_name} | {category} | {bpm} BPM"


def generate_description(pattern_name, category, syllables, bpm):
    cat_desc = CATEGORY_DESCRIPTIONS.get(category, "")
    genre_tags = CATEGORY_TAGS.get(category, "")

    lines = [
        f"Practice the \"{pattern_name}\" rhythm pattern at {bpm} BPM.",
        f"Syllables: {syllables}",
        "",
        f"This is a {cat_desc}",
        "",
        f"The pattern loops 40 times so you have plenty of repetitions to internalize it.",
        f"A metronome click sounds on every beat so you always know where you are.",
        "",
        f"Genre/feel: {genre_tags}",
        "",
        "─" * 40,
        "",
        PLAYLIST_SECTION,
        "",
        "─" * 40,
        "",
        COMMON_FOOTER,
    ]
    return "\n".join(lines)


def generate_tags(pattern_name, category, bpm):
    tags = COMMON_TAGS.copy()
    # Add category-specific tags
    cat_tags = CATEGORY_TAGS.get(category, "").split(", ")
    tags.extend(cat_tags)
    # Add pattern-specific tags
    tags.append(pattern_name.lower())
    tags.append(f"{bpm} bpm")
    tags.append(category.lower())
    # Deduplicate and clean
    seen = set()
    clean = []
    for t in tags:
        t = t.strip()
        if t and t not in seen:
            seen.add(t)
            clean.append(t)
    return ", ".join(clean)


def main():
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "youtube_metadata.csv")

    rows = []
    for pattern_name, category, syllables, time_sig, _ in PATTERNS:
        for bpm in TEMPOS:
            filename = f"{safe_filename(pattern_name)}_{bpm}bpm.mp4"
            title = generate_title(pattern_name, category, bpm)
            description = generate_description(pattern_name, category, syllables, bpm)
            tags = generate_tags(pattern_name, category, bpm)

            rows.append({
                "filename": filename,
                "category": category,
                "pattern_name": pattern_name,
                "syllables": syllables,
                "bpm": bpm,
                "title": title,
                "description": description,
                "tags": tags,
            })

    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=[
            "filename", "category", "pattern_name", "syllables",
            "bpm", "title", "description", "tags"
        ])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated {len(rows)} rows → {output_path}")

    # Also print a sample to verify
    sample = rows[2]  # Four 16th Notes at 57 BPM
    print(f"\n── SAMPLE ENTRY ──────────────────────────────")
    print(f"File    : {sample['filename']}")
    print(f"Title   : {sample['title']}")
    print(f"Tags    : {sample['tags'][:80]}...")
    print(f"\nDescription preview:\n")
    print("\n".join(sample['description'].split("\n")[:12]))
    print("...")


if __name__ == '__main__':
    main()
