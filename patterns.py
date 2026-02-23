"""
Takadimi Rhythm Pattern Definitions
Each pattern is a tuple: (name, category, syllable_display, time_sig, beats_list)

beats_list is a list of (beat_type, slots) where:
  beat_type = STRAIGHT (4 slots: ta ka di mi) or TRIPLET (3 slots: ta ki da)
  slots     = list of syllable names or None for rests

time_sig is a string like "4/4", "5/4", "7/4", "3/4" — displayed on the title
card for any non-4/4 time signature.

The engine calculates each beat's slot duration independently, so STRAIGHT
and TRIPLET beats can be freely mixed within a single pattern, and any number
of beats per measure is supported.
"""

STRAIGHT = 'straight'   # 4 equal slots per beat
TRIPLET  = 'triplet'    # 3 equal slots per beat
S = STRAIGHT
T = TRIPLET

PATTERNS = [

    # ══════════════════════════════════════════════════════════════════════════
    # 1-BEAT STRAIGHT  (8 patterns)
    # ══════════════════════════════════════════════════════════════════════════

    ("Quarter Note",
     "1-Beat Straight", "Ta", "4/4",
     [(S, ['ta', None, None, None])]),

    ("Two 8th Notes",
     "1-Beat Straight", "Ta · Di ·", "4/4",
     [(S, ['ta', None, 'di', None])]),

    ("Four 16th Notes",
     "1-Beat Straight", "Ta-ka-Di-mi", "4/4",
     [(S, ['ta', 'ka', 'di', 'mi'])]),

    ("Gallop",
     "1-Beat Straight", "Ta · · mi", "4/4",
     [(S, ['ta', None, None, 'mi'])]),

    ("Reverse Gallop",
     "1-Beat Straight", "Ta-ka · ·", "4/4",
     [(S, ['ta', 'ka', None, None])]),

    ("8th + Two 16ths",
     "1-Beat Straight", "Ta · Di-mi", "4/4",
     [(S, ['ta', None, 'di', 'mi'])]),

    ("Three 16ths + Rest",
     "1-Beat Straight", "Ta-ka-Di ·", "4/4",
     [(S, ['ta', 'ka', 'di', None])]),

    ("Funky Syncopation",
     "1-Beat Straight", "Ta-ka · mi", "4/4",
     [(S, ['ta', 'ka', None, 'mi'])]),

    # ══════════════════════════════════════════════════════════════════════════
    # 2-BEAT STRAIGHT  (9 patterns)
    # ══════════════════════════════════════════════════════════════════════════

    ("Two Quarters",
     "2-Beat Straight", "Ta · · ·  Ta", "4/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, None, None])]),

    ("Dotted Quarter + 8th",
     "2-Beat Straight", "Ta (hold) Di ·", "4/4",
     [(S, ['ta', None, None, None]),
      (S, [None, None, 'di', None])]),

    ("8th-8th-Quarter",
     "2-Beat Straight", "Ta · Di ·  Ta", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None])]),

    ("Quarter + Two 8ths",
     "2-Beat Straight", "Ta · · ·  Ta · Di ·", "4/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None])]),

    ("Habanera",
     "2-Beat Straight", "Ta · · mi  Ta", "4/4",
     [(S, ['ta', None, None, 'mi']),
      (S, ['ta', None, None, None])]),

    ("Offbeat 8ths",
     "2-Beat Straight", "· ka · ·  · ka · ·", "4/4",
     [(S, [None, 'ka', None, None]),
      (S, [None, 'ka', None, None])]),

    ("Cross Syncopation",
     "2-Beat Straight", "Ta · Di ·  · ka · ·", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, [None, 'ka', None, None])]),

    ("Mini-Tresillo",
     "2-Beat Straight", "Ta · · mi · · Di ·", "4/4",
     [(S, ['ta', None, None, 'mi']),
      (S, [None, None, 'di', None])]),

    ("Tumbling Landing",
     "2-Beat Straight", "Ta · Di-mi  Ta", "4/4",
     [(S, ['ta', None, 'di', 'mi']),
      (S, ['ta', None, None, None])]),

    # ══════════════════════════════════════════════════════════════════════════
    # 1-MEASURE STRAIGHT  (16 patterns — 2 new)
    # ══════════════════════════════════════════════════════════════════════════

    ("Four Quarters",
     "1-Measure Straight", "Ta | Ta | Ta | Ta", "4/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None])]),

    ("Eight 8th Notes",
     "1-Measure Straight", "Ta-Di × 4 beats", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None])]),

    ("Tresillo",
     "1-Measure Straight", "Ta···  ·Di·  ····  Ta···", "4/4",
     [(S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, None, None])]),

    ("3+3+2+3+3+2 in 16ths",
     "1-Measure Straight", "Ta··mi··Di· × 2", "4/4",
     [(S, ['ta', None, None, 'mi']),
      (S, [None, None, 'di', None]),
      (S, ['ta', None, None, 'mi']),
      (S, [None, None, 'di', None])]),

    ("Gallop x4",
     "1-Measure Straight", "Ta · · mi × 4 beats", "4/4",
     [(S, ['ta', None, None, 'mi']),
      (S, ['ta', None, None, 'mi']),
      (S, ['ta', None, None, 'mi']),
      (S, ['ta', None, None, 'mi'])]),

    ("Quarter + 8th-8th Groove",
     "1-Measure Straight", "Ta | Ta-Di | Ta | Ta-Di", "4/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None])]),

    ("8th-8th + Quarter Groove",
     "1-Measure Straight", "Ta-Di-Ta | Ta-Di-Ta", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None])]),

    ("Anticipated Beat 3",
     "1-Measure Straight", "Ta·Di · ka · · Ta · · Ta", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, [None, 'ka', None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None])]),

    ("And of 4 Push",
     "1-Measure Straight", "8ths × 3 beats | Ta · Di-mi", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', 'mi'])]),

    ("Full Ska Bar",
     "1-Measure Straight", "· ka · · × 4 beats", "4/4",
     [(S, [None, 'ka', None, None]),
      (S, [None, 'ka', None, None]),
      (S, [None, 'ka', None, None]),
      (S, [None, 'ka', None, None])]),

    ("Funk 16th Groove",
     "1-Measure Straight", "Ta·Di-mi-Ta × 2", "4/4",
     [(S, ['ta', None, 'di', 'mi']),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', 'mi']),
      (S, ['ta', None, None, None])]),

    ("Rumba Clave 3-side",
     "1-Measure Straight", "Ta···  ·Di·  ····  ··Di·", "4/4",
     [(S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, None, None]),
      (S, [None, None, 'di', None])]),

    ("Bossa Nova",
     "1-Measure Straight", "Ta·Di · · · Ta·Di · Ta", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None])]),

    ("Dotted Quarter Loop",
     "1-Measure Straight", "Ta (hold) Di | Ta (hold) Di", "4/4",
     [(S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, [None, None, 'di', None])]),

    # New — Joy Division / The Cure / The National
    # Driving 8ths throughout; in context the snare falls on beat 3 only (half-time)
    ("Post-Punk Motorik",
     "1-Measure Straight", "Ta-Di | Ta-Di | Ta-Di | Ta-Di", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None])]),

    # New — Pyramid Song / Radiohead floating feel
    # 4 evenly-spaced notes across the bar that don't land on obvious subdivisions
    ("Floating Quarters",
     "1-Measure Straight", "Ta · · · · Di · · Ta · · Di · · ·", "4/4",
     [(S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, [None, None, 'di', None])]),

    # ══════════════════════════════════════════════════════════════════════════
    # 2-MEASURE STRAIGHT  (7 patterns — 1 new)
    # ══════════════════════════════════════════════════════════════════════════

    ("Son Clave 3-2",
     "2-Measure Straight", "Tresillo | 2-side", "4/4",
     [(S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, None, None]),
      (S, [None, None, None, None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, None, None]),
      (S, [None, None, 'di', None])]),

    ("Son Clave 2-3",
     "2-Measure Straight", "2-side | Tresillo", "4/4",
     [(S, [None, None, None, None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, None, None])]),

    ("Rumba Clave 3-2",
     "2-Measure Straight", "Shifted tresillo | 2-side", "4/4",
     [(S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, None, None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, None, None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, None, None]),
      (S, [None, None, 'di', None])]),

    ("2-Bar Pop Phrase",
     "2-Measure Straight", "8ths resolving | 8ths with and-of-4 push", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', 'mi'])]),

    ("2-Bar R&B Phrase",
     "2-Measure Straight", "Push bar | Resolving bar", "4/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', 'mi']),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None])]),

    ("Extended Tresillo",
     "2-Measure Straight", "Tresillo | Tresillo without 3rd hit", "4/4",
     [(S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, None, None]),
      (S, [None, None, None, None])]),

    # New — New Order Blue Monday syncopated stutter kick feel
    ("Blue Monday Stutter",
     "2-Measure Straight", "Ta-ka · mi · ka · ·  (×2)", "4/4",
     [(S, ['ta', 'ka', None, 'mi']),
      (S, [None, 'ka', None, None]),
      (S, ['ta', 'ka', None, 'mi']),
      (S, ['ta', None, None, None]),
      (S, ['ta', 'ka', None, 'mi']),
      (S, [None, 'ka', None, None]),
      (S, ['ta', 'ka', None, 'mi']),
      (S, ['ta', None, None, None])]),

    # ══════════════════════════════════════════════════════════════════════════
    # 1-BEAT TRIPLET  (6 patterns)
    # ══════════════════════════════════════════════════════════════════════════

    ("Full Triplet",
     "1-Beat Triplet", "Ta-ki-da", "4/4",
     [(T, ['ta', 'ki', 'da'])]),

    ("Shuffle Beat",
     "1-Beat Triplet", "Ta · da", "4/4",
     [(T, ['ta', None, 'da'])]),

    ("Triplet Downbeat Only",
     "1-Beat Triplet", "Ta · ·", "4/4",
     [(T, ['ta', None, None])]),

    ("Triplet Middle + Up",
     "1-Beat Triplet", "· ki-da", "4/4",
     [(T, [None, 'ki', 'da'])]),

    ("Triplet Upbeat Only",
     "1-Beat Triplet", "· · da", "4/4",
     [(T, [None, None, 'da'])]),

    ("Triplet Down + Middle",
     "1-Beat Triplet", "Ta-ki ·", "4/4",
     [(T, ['ta', 'ki', None])]),

    # ══════════════════════════════════════════════════════════════════════════
    # 2-BEAT TRIPLET  (7 patterns)
    # ══════════════════════════════════════════════════════════════════════════

    ("Shuffle Classic",
     "2-Beat Triplet", "Ta·da Ta·da", "4/4",
     [(T, ['ta', None, 'da']),
      (T, ['ta', None, 'da'])]),

    ("Slow Blues Landing",
     "2-Beat Triplet", "Ta·da Ta · ·", "4/4",
     [(T, ['ta', None, 'da']),
      (T, ['ta', None, None])]),

    ("Jazz Swing Ride",
     "2-Beat Triplet", "Ta·DA Ta·DA", "4/4",
     [(T, ['ta', None, 'da']),
      (T, ['ta', None, 'da'])]),

    ("Two Spacious Quarters",
     "2-Beat Triplet", "Ta · · Ta · ·", "4/4",
     [(T, ['ta', None, None]),
      (T, ['ta', None, None])]),

    ("Offbeat Triplet Churn",
     "2-Beat Triplet", "· ki-da · ki-da", "4/4",
     [(T, [None, 'ki', 'da']),
      (T, [None, 'ki', 'da'])]),

    ("Full Six Triplets",
     "2-Beat Triplet", "Ta-ki-da Ta-ki-da", "4/4",
     [(T, ['ta', 'ki', 'da']),
      (T, ['ta', 'ki', 'da'])]),

    ("Triplet + Quarter Landing",
     "2-Beat Triplet", "Ta · da Ta", "4/4",
     [(T, ['ta', None, 'da']),
      (T, ['ta', None, None])]),

    # ══════════════════════════════════════════════════════════════════════════
    # 1-MEASURE TRIPLET  (6 patterns)
    # ══════════════════════════════════════════════════════════════════════════

    ("Full Shuffle Bar",
     "1-Measure Triplet", "Ta·da × 4 beats", "4/4",
     [(T, ['ta', None, 'da']),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, 'da'])]),

    ("Gospel Shout Groove",
     "1-Measure Triplet", "Shuffle×2 | full triplet | land", "4/4",
     [(T, ['ta', None, 'da']),
      (T, ['ta', None, 'da']),
      (T, ['ta', 'ki', 'da']),
      (T, ['ta', None, None])]),

    ("12/8 Ballad Motown",
     "1-Measure Triplet", "Ta·da Ta | Ta·da Ta", "4/4",
     [(T, ['ta', None, 'da']),
      (T, ['ta', None, None]),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, None])]),

    ("Quarter Note Triplet",
     "1-Measure Triplet", "3 evenly spaced over 4 beats", "4/4",
     [(T, ['ta', None, None]),
      (T, [None, None, 'da']),
      (T, [None, None, None]),
      (T, ['ta', None, None])]),

    ("Afrobeat Triplet Clave",
     "1-Measure Triplet", "Ta·da Ta | Ta·da Ta·da", "4/4",
     [(T, ['ta', None, 'da']),
      (T, ['ta', None, None]),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, 'da'])]),

    ("Slow Blues Measure",
     "1-Measure Triplet", "Shuffle × 3 beats | land", "4/4",
     [(T, ['ta', None, 'da']),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, None])]),

    # ══════════════════════════════════════════════════════════════════════════
    # MIXED FEEL  (9 patterns — 1 new)
    # ══════════════════════════════════════════════════════════════════════════

    ("Swung 16ths",
     "Mixed Feel", "Ta-ka-Di-mi | Ta·da-Ta·da", "4/4",
     [(S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi']),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, 'da'])]),

    ("Triplet Stumble into Straight",
     "Mixed Feel", "Ta·da | Ta-ka-Di-mi × 3", "4/4",
     [(T, ['ta', None, 'da']),
      (S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi'])]),

    ("Straight then Triplet Ending",
     "Mixed Feel", "Ta-Di × 3 beats | Ta·da", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (T, ['ta', None, 'da'])]),

    ("Hemiola",
     "Mixed Feel", "Ta (B1) · · · da (B2+) · · · Ta (B4)", "4/4",
     [(S, ['ta', None, None, None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, None, None])]),

    ("Afrobeat Hybrid",
     "Mixed Feel", "Ta-Di | Ta-Di | Ta·da | Ta·da", "4/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, 'da'])]),

    ("Trap Triplet Hi-Hat",
     "Mixed Feel", "Ta-ka-Di-mi × 4 beats", "4/4",
     [(S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi'])]),

    ("Shuffle Pickup into Straight",
     "Mixed Feel", "· · da | Ta-ka-Di-mi × 3", "4/4",
     [(T, [None, None, 'da']),
      (S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi'])]),

    ("Half-Measure Switch",
     "Mixed Feel", "Full 16th bar | Full shuffle bar", "4/4",
     [(S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi']),
      (S, ['ta', 'ka', 'di', 'mi']),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, 'da'])]),

    # New — The Smiths / How Soon Is Now? languorous offbeat feel
    # Ska offbeats on straight beats, triplet upbeat on the resolution
    ("Offbeat Landing",
     "Mixed Feel", "· ka · · | · ka · · | · ki-da | · ka · ·", "4/4",
     [(S, [None, 'ka', None, None]),
      (S, [None, 'ka', None, None]),
      (T, [None, 'ki', 'da']),
      (S, [None, 'ka', None, None])]),

    # ══════════════════════════════════════════════════════════════════════════
    # ODD METER — 3/4 WALTZ  (4 patterns)
    # ══════════════════════════════════════════════════════════════════════════

    ("Waltz Quarter Notes",
     "Odd Meter", "Ta | Ta | Ta", "3/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None])]),

    ("Waltz 8th Notes",
     "Odd Meter", "Ta-Di | Ta-Di | Ta-Di", "3/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None])]),

    ("Waltz with 16th Run",
     "Odd Meter", "Ta | Ta | Ta-ka-Di-mi", "3/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', 'ka', 'di', 'mi'])]),

    ("Waltz Syncopated",
     "Odd Meter", "Ta · Di-mi | · ka · · | Ta · · ·", "3/4",
     [(S, ['ta', None, 'di', 'mi']),
      (S, [None, 'ka', None, None]),
      (S, ['ta', None, None, None])]),

    # ══════════════════════════════════════════════════════════════════════════
    # ODD METER — 5/4  (5 patterns)
    # ══════════════════════════════════════════════════════════════════════════

    ("Five Four — Five Quarters",
     "Odd Meter", "Ta | Ta | Ta | Ta | Ta", "5/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None])]),

    # 5/4 felt as 3+2 — first 3 beats grouped, last 2 grouped
    ("Five Four — Three Plus Two",
     "Odd Meter", "Ta-Di | Ta-Di | Ta | Ta-Di | Ta", "5/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None])]),

    # 5/4 felt as 2+3 — first 2 beats grouped, last 3 grouped
    ("Five Four — Two Plus Three",
     "Odd Meter", "Ta-Di | Ta | Ta-Di | Ta-Di | Ta", "5/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None])]),

    # Everything In Its Right Place feel (Radiohead) — 5/4 sparse
    # Strong landing on beat 1 and beat 4, open space elsewhere
    ("Five Four Sparse",
     "Odd Meter", "Ta · · · Ta · · · · ·", "5/4",
     [(S, ['ta', None, None, None]),
      (S, [None, None, None, None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, None, None]),
      (S, [None, None, None, None])]),

    # 5/4 syncopated — push against the 5-beat grid
    ("Five Four Syncopated",
     "Odd Meter", "Ta-ka · mi | Ta · Di · | · ka · · | Ta-Di | Ta", "5/4",
     [(S, ['ta', 'ka', None, 'mi']),
      (S, ['ta', None, 'di', None]),
      (S, [None, 'ka', None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None])]),

    # ══════════════════════════════════════════════════════════════════════════
    # ODD METER — 7/4  (5 patterns)
    # ══════════════════════════════════════════════════════════════════════════

    ("Seven Four — Seven Quarters",
     "Odd Meter", "Ta × 7 beats", "7/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None])]),

    # 7/4 felt as 4+3
    ("Seven Four — Four Plus Three",
     "Odd Meter", "Ta-Di × 4 beats | Ta-Di | Ta-Di | Ta", "7/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None])]),

    # 7/4 felt as 3+4
    ("Seven Four — Three Plus Four",
     "Odd Meter", "Ta-Di × 3 beats | Ta-Di × 4 beats", "7/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None])]),

    # 7/4 felt as 2+2+3
    ("Seven Four — Two Plus Two Plus Three",
     "Odd Meter", "Ta | Ta | Ta | Ta | Ta-Di | Ta-Di | Ta", "7/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None])]),

    # Money by Pink Floyd feel — syncopated 7/4
    ("Seven Four Money Feel",
     "Odd Meter", "Ta · Di · Ta · · | Ta · Di-mi · ka · Ta", "7/4",
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', None, None, None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, 'di', 'mi']),
      (S, [None, 'ka', None, None]),
      (S, [None, None, None, None]),
      (S, ['ta', None, None, None])]),

    # ══════════════════════════════════════════════════════════════════════════
    # SONG SIGNATURES
    # Named after the songs that made these rhythmic shapes iconic.
    # The same shapes appear in abstract form elsewhere in this library —
    # these versions exist because the name IS the practice cue.
    # ══════════════════════════════════════════════════════════════════════════

    # ── COLDPLAY ──────────────────────────────────────────────────────────────

    # Viva La Vida — the string syncopation (2 bars)
    # Bar 1: steady 8ths, then the chord drops off the beat and hits "and of 4" only
    # Bar 2: "and of 1" and "and of 2" both syncopated, then resolve to straight 8ths
    ("Viva La Vida",
     "Song Signatures", "8ths · · Di | Di · Di · | Ta-Di × 2", "4/4",
     [(S, ['ta', None, 'di', None]),   # bar 1, beat 1
      (S, ['ta', None, 'di', None]),   # bar 1, beat 2
      (S, ['ta', None, 'di', None]),   # bar 1, beat 3
      (S, [None, None, 'di', None]),   # bar 1, beat 4 — only "and of 4"
      (S, [None, None, 'di', None]),   # bar 2, beat 1 — only "and of 1"
      (S, [None, None, 'di', None]),   # bar 2, beat 2 — only "and of 2"
      (S, ['ta', None, 'di', None]),   # bar 2, beat 3 — back to 8ths
      (S, ['ta', None, None, None])]), # bar 2, beat 4 — resolve to quarter

    # Clocks — the 3-3-2 tresillo accent pattern
    # 8 eighth notes grouped 3+3+2: accents land on beat 1, "and of 2", beat 4
    # The steady 8ths are implied; this is the melodic/harmonic accent skeleton
    ("Clocks 3-3-2",
     "Song Signatures", "Ta · · · | · · Di · | · · · · | Ta · Di ·", "4/4",
     [(S, ['ta', None, None, None]),   # group 1 accent: beat 1
      (S, [None, None, 'di', None]),   # group 2 accent: "and of 2"
      (S, [None, None, None, None]),   # (group 2 tail + group 3 start implied)
      (S, ['ta', None, 'di', None])]), # group 3 accent: beat 4, "and of 4"

    # A Sky Full of Stars — 4-bar piano groove
    # Beat 1 always: ta··mi (downbeat + "a")
    # Beats 2 & 3 always: ··di· (just the "and")
    # Beat 4 varies: M1=quarter, M2/M3="and", M4=downbeat+"and"
    ("A Sky Full of Stars",
     "Song Signatures", "ta··mi | ··di | ··di | ta (×4 bars)", "4/4",
     # M1
     [(S, ['ta', None, None, 'mi']),
      (S, [None, None, 'di', None]),
      (S, [None, None, 'di', None]),
      (S, ['ta', None, None, None]),
      # M2
      (S, ['ta', None, None, 'mi']),
      (S, [None, None, 'di', None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, 'di', None]),
      # M3
      (S, ['ta', None, None, 'mi']),
      (S, [None, None, 'di', None]),
      (S, [None, None, 'di', None]),
      (S, [None, None, 'di', None]),
      # M4
      (S, ['ta', None, None, 'mi']),
      (S, [None, None, 'di', None]),
      (S, [None, None, 'di', None]),
      (S, ['ta', None, 'di', None])])

    # Paradise — Intro groove (4 bars)
    # The iconic piano intro: beat 1 lands, beat 2 has di-mi ("and-a"),
    # beat 3 lands, beat 4 empty — except bars 2 and 4 which add activity.
    ("Paradise — Intro",
     "Song Signatures", "ta | ··di·mi | ta | [varies] (4 bars)", "4/4",
     # M1: ta | di·mi | ta | silence
     [(S, ['ta', None, None, None]),
      (S, [None, None, 'di', 'mi']),
      (S, ['ta', None, None, None]),
      (S, [None, None, None, None]),
      # M2: ta | di·mi | ta | ta
      (S, ['ta', None, None, None]),
      (S, [None, None, 'di', 'mi']),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, None, None]),
      # M3: ta | di·mi | ta | silence
      (S, ['ta', None, None, None]),
      (S, [None, None, 'di', 'mi']),
      (S, ['ta', None, None, None]),
      (S, [None, None, None, None]),
      # M4: ta | di·mi | ta | ta·di
      (S, ['ta', None, None, None]),
      (S, [None, None, 'di', 'mi']),
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None])]),

    # Paradise — Verse groove (2 bars)
    # Busier 8th/16th piano movement in the verse. Beat 2 in bar 1 has
    # a ta-ka-di figure (3 16ths), giving it more urgency than bar 2.
    ("Paradise — Verse",
     "Song Signatures", "ta·di | ta·ka·di | ··di | ta·di·mi (2 bars)", "4/4",
     # M1: ta·di | ta·ka·di | ··di | ta·di·mi
     [(S, ['ta', None, 'di', None]),
      (S, ['ta', 'ka', 'di', None]),
      (S, [None, None, 'di', None]),
      (S, ['ta', None, 'di', 'mi']),
      # M2: ta·di | ta··di | ··di | ta·di·mi
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      (S, [None, None, 'di', None]),
      (S, ['ta', None, 'di', 'mi'])])



    # ── DEPECHE MODE ──────────────────────────────────────────────────────────

    # Personal Jesus — 2-bar groove in 12/8 (4 triplet beats per bar)
    # M1: [ta··] [ta·da] [ta··] [ta·da]
    # M2: [··da] [ta·da] [ta··] [ta·da]
    ("Personal Jesus",
     "Song Signatures", "12/8: ta | ta·da | ta | ta·da (2 bars)", "4/4",
     # M1
     [(T, ['ta', None, None]),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, None]),
      (T, ['ta', None, 'da']),
      # M2
      (T, [None, None, 'da']),
      (T, ['ta', None, 'da']),
      (T, ['ta', None, None]),
      (T, ['ta', None, 'da'])]),

    # Enjoy the Silence — Intro groove (4 bars)
    # M1/M2/M4: [ta···] [ta·di·] [taka·di·] [ta·di·]
    # M3:       [ta···] [ta·di·mi] [ta·di·] [ta·di·]
    ("Enjoy the Silence — Intro",
     "Song Signatures", "ta | ta·di | taka·di | ta·di (4 bars)", "4/4",
     # M1
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', 'ka', 'di', None]),
      (S, ['ta', None, 'di', None]),
      # M2
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', 'ka', 'di', None]),
      (S, ['ta', None, 'di', None]),
      # M3
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', 'mi']),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', None, 'di', None]),
      # M4
      (S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, ['ta', 'ka', 'di', None]),
      (S, ['ta', None, 'di', None])]),

    # Enjoy the Silence — Main hook
    # M1: [ta···] [ta·di·] [··di·] [ta···]
    ("Enjoy the Silence — Hook",
     "Song Signatures", "ta | ta·di | ··di | ta", "4/4",
     [(S, ['ta', None, None, None]),
      (S, ['ta', None, 'di', None]),
      (S, [None, None, 'di', None]),
      (S, ['ta', None, None, None])]),


    # ── THE SMITHS ────────────────────────────────────────────────────────────

    # This Charming Man — the iconic Marr jangle
    # Constant 8th-note upstrokes (offbeats) with one downstroke on beat 4.
    # Three beats of pure "and" attacks, then the resolution lands on the beat.
    ("This Charming Man",
     "Song Signatures", "· Di · Di · Di | Ta · Di ·", "4/4",
     [(S, [None, None, 'di', None]),   # offbeat 8th only
      (S, [None, None, 'di', None]),   # offbeat 8th only
      (S, [None, None, 'di', None]),   # offbeat 8th only
      (S, ['ta', None, 'di', None])]), # beat 4 finally lands on the downbeat

]
