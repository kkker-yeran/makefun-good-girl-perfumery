#!/usr/bin/env python3
import argparse
import os

TEXT = """Good Girl-inspired kitchen perfumery (original DIY, 10 g batch)
Base: tonka bean absolute 0.30 g, cacao absolute 0.20 g, vanilla absolute 0.25 g.
Heart: tuberose absolute 0.35 g, jasmine sambac absolute 0.30 g.
Top: bitter almond oil (diluted, cosmetic grade) 0.10 g, coffee absolute 0.20 g.
Carrier: perfumer alcohol 8.30 g. Total 10.00 g.
Steps: weigh base into a clean glass vial, swirl until dissolved. Add heart oils, swirl again. Add top notes last, then alcohol. Cap, shake 30 seconds.
Mature: rest in a dark cool place 14 days, shake daily for the first week. Label with date and batch. If almond smells harsh on day 3, rest 7 more days before judging. Strain if cloudy, bottle in dark glass.
Use: patch-test on inner elbow for 24 hours first. Stop if irritated. Keep away from eyes, children, and open flame. For personal use only."""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args()
    assert TEXT.isascii(), "text must be ASCII"
    assert "  " not in TEXT, "no double spaces"
    assert len(TEXT) <= 1000, len(TEXT)
    parent = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(parent, exist_ok=True)
    with open(args.output, "w", encoding="ascii", newline="\n") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
