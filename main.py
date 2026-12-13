"""Orange-Peel Rose Veil: a DIY perfume inspired by Coco Mademoiselle.

The blend is built upside down -- base first, citrus last -- so a bright
orange-bergamot veil lifts a rosy heart off an earthy, musky floor.
"""

import os

TITLE = "Orange-Peel Rose Veil (inspired by Coco Mademoiselle)"
IDEA = "Build it upside down, base first: citrus veil, rosy heart, earthy musky floor."
NEEDS = "You need: a 10 ml glass spray bottle, small funnel, dropper oils, perfumer's alcohol (or high-proof vodka)."
STEPS = [
    "1. Base: 5 drops patchouli, 2 vetiver, 3 vanilla, 3 white musk.",
    "2. Heart: 6 drops May rose, 4 jasmine, 3 lychee -- lychee keeps the flowers juicy, not powdery.",
    "3. Top, last for sparkle: 6 drops Sicilian orange, 6 bergamot.",
    "4. Funnel in 8 ml alcohol, cap, and shake for 30 seconds.",
    "5. Rest overnight in a dark cupboard, shake, label, spray pulse points.",
]
TUNE = "Tune it: too earthy, add 2 drops orange; too sharp, 1 vanilla; too sweet, 1 vetiver."
SAFETY = "Patch-test first; avoid eyes, flames and broken skin; pick bergapten-free (FCF) bergamot for sunny skin."

NOTES = [
    "Sicilian orange", "bergamot", "May rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white musk",
]


def build_entry():
    lines = [TITLE, IDEA, NEEDS, *STEPS, TUNE, SAFETY]
    entry = "\n".join(lines) + "\n"
    missing = [note for note in NOTES if note not in entry]
    if missing:
        raise ValueError(f"recipe is missing notes: {missing}")
    if not 1 <= len(entry) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(entry)}")
    return entry


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry, end="")


if __name__ == "__main__":
    main()
