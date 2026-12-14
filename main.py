"""Houseplant Gossip Day: a tiny invented holiday for today.

Revised from a first draft that was too generic (an unnamed plant,
an unspecified secret) and whose payoff had nothing to do with
gossip. This version keeps the holiday name, makes the ritual
concrete enough to do today, and closes the joke: a houseplant is
the perfect gossip partner because it can never repeat what it
hears, so the secret you would never tell a person is safe with it.

Candidates are scored deterministically below so the shipped line
is the strongest of the set, not just the first one written.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CANDIDATES = (
    "Houseplant Gossip Day: whisper to your fern the secret you'd "
    "never tell a person, bribe it with water, and thank its next "
    "leaf for never repeating it.",
    "Houseplant Gossip Day: confess one unrepeatable secret to your "
    "fern, water it like a bribe, and greet its next leaf as a "
    "standing ovation.",
    "Houseplant Gossip Day: tell your monstera one juicy secret, "
    "water it twice for silence, and celebrate its next leaf like "
    "breaking news.",
    "Houseplant Gossip Day: lean in, tell your fern who annoyed you "
    "today, water it, and let its newest leaf be the only reply "
    "you need.",
)

CONCRETE = ("fern", "monstera", "water", "leaf")
PAYOFFS = ("never repeating", "silence", "standing ovation", "only reply")
SPECIFICS = ("never", "unrepeatable", "juicy", "today", "person")


def score(line):
    """Rank a candidate: concrete ritual, three beats, closed joke."""
    text = line.lower()
    points = 0
    points += 3 * sum(word in text for word in CONCRETE)
    points += 4 * sum(phrase in text for phrase in PAYOFFS)
    points += 2 * sum(word in text for word in SPECIFICS)
    # Two commas give the three-beat ritual: confess, bribe, thank.
    points -= 3 * abs(line.count(",") - 2)
    # Sweet spot for a one-liner: long enough for detail, still one breath.
    points -= abs(len(line) - 140) // 10
    if not 60 <= len(line) <= 200:
        points -= 100
    if "\n" in line or not line.endswith("."):
        points -= 100
    return points


def pick_holiday():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    best = ranked[0]
    assert 60 <= len(best) <= 200, len(best)
    assert best.startswith("Houseplant Gossip Day: ")
    return best


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(pick_holiday())


if __name__ == "__main__":
    main()
