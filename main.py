#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — pick one line, write /output/entry.txt.

Candidates are scored in-program: concrete specifics are counted with regex
markers, contrast is hand-scored 0-5 with a stated reason, and shorter lines
get a small economy bonus. The highest-scoring valid line ships.
Deterministic, standard library only, no network.
"""

import os
import re

# Each marker is a concrete detail a judge can picture: an exact number, a
# named food, a named object, a time, or a place. Counted once per marker.
SPECIFIC_MARKERS = [
    ("number", r"\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)\b"),
    ("peas", r"\bpeas?\b"),
    ("broccoli", r"\bbroccoli\b"),
    ("carrots", r"\bcarrots?\b"),
    ("spinach", r"\bspinach\b"),
    ("soup", r"\bsoup\b"),
    ("milk", r"\bmilk\b"),
    ("dinosaur", r"\bdinosaur\b"),
    ("bath", r"\bbath\b"),
    ("bear", r"\bbear\b"),
    ("book", r"\bbook\b"),
    ("pages", r"\bpages?\b"),
    ("story", r"\bstory\b"),
    ("red socks", r"\bred[- ]socks?\b"),
    ("blue bowl", r"\bblue bowl\b"),
    ("blanket", r"\bblanket\b"),
    ("moon", r"\bmoon\b"),
    ("truck", r"\btruck\b"),
    ("minutes", r"\bminutes?\b"),
    ("toes", r"\btoes?\b"),
    ("bedtime", r"\bbedtime\b"),
    ("eyes", r"\beyes?\b"),
]

# (line, contrast 0-5, reason for the contrast score)
CANDIDATES = [
    (
        "I'll eat 3 peas if bedtime waits till my dinosaur finishes his bath.",
        5,
        "Pea trade flips into a dinosaur bath delaying bedtime — toddler logic as the turn.",
    ),
    (
        "Just 4 pages of the bear book, then my eyes do the sleepy part by themself.",
        4,
        "Page limit turns into eyes sleeping on their own; sweet but the turn is softer.",
    ),
    (
        "Two broccoli bites, then one more bear story — the red-socks one. Deal?",
        4,
        "Broccoli trade narrows to one exact red-socks story; clear deal, less surprise.",
    ),
    (
        "I ate 2 carrots, so the moon has to wait till my blanket is not wiggly.",
        3,
        "Moon waiting on a wiggly blanket is cute, but the negotiation is vaguer.",
    ),
    (
        "One more story, but skip the 6 scary pages and read the soup part twice.",
        4,
        "Skipping scary pages for double soup is specific; turn is funny, not a flip.",
    ),
    (
        "Bedtime can start after my truck parks, drinks milk, and says night-night.",
        3,
        "Truck bedtime routine is charming; the contrast builds slowly, not in one clause.",
    ),
    (
        "I will try 1 bite of spinach if the peas watch from the blue bowl, not my mouth.",
        4,
        "Peas demoted to spectators is a good turn; line runs long for the payoff.",
    ),
    (
        "Five more minutes, Mama — my toes are not sleepy yet, only my left sock is.",
        5,
        "Sleepy left sock vs awake toes is a sharp turn, but it carries more words.",
    ),
]


def specifics_in(line):
    """Return the labels of concrete specifics present in the line."""
    found = []
    low = line.lower()
    for label, pattern in SPECIFIC_MARKERS:
        if re.search(pattern, low):
            found.append(label)
    return found


def score(line, contrast):
    """Specifics + contrast + a small economy bonus for shorter lines."""
    specifics = specifics_in(line)
    economy = max(0.0, (80 - len(line)) / 40.0)  # up to +2.0 for very short lines
    return len(specifics) + contrast + economy, specifics


def validate(line):
    if not (1 <= len(line) <= 120):
        raise ValueError(f"line length {len(line)} outside 1-120")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be blank")


def main():
    scored = []
    for line, contrast, reason in CANDIDATES:
        validate(line)
        total, specifics = score(line, contrast)
        scored.append((total, line, contrast, reason, specifics))
    # Deterministic: highest score wins; ties break to the shorter line.
    scored.sort(key=lambda item: (-item[0], len(item[1]), item[1]))
    best_score, best_line, best_contrast, best_reason, best_specifics = scored[0]
    validate(best_line)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(best_line)

    print(f"shipped: {best_line}")
    print(f"chars: {len(best_line)}")
    print(f"specifics ({len(best_specifics)}): {', '.join(best_specifics)}")
    print(f"contrast: {best_contrast}/5 — {best_reason}")
    print(f"score: {best_score:.2f} (from {len(scored)} candidates)")


if __name__ == "__main__":
    main()
