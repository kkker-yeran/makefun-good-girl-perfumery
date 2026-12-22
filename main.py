#!/usr/bin/env python3
"""Kitchen Perfumery: A Good Girl-Inspired Recipe (max 1000 chars)."""
import argparse, os
from pathlib import Path
TEXT = "Good Girl-inspired kitchen perfume, 30 g (unofficial)\nProfile: almond-coffee top, tuberose/jasmine sambac heart, tonka-cacao-vanilla base.\nWeigh (cosmetic-grade): perfumer's alcohol 25.5 g; tuberose 0.8 g; tonka bean 0.8 g; coffee 0.7 g; almond 0.6 g; jasmine sambac 0.6 g; cacao 0.5 g; vanilla 0.5 g (absolutes/oils). Fragrance 4.5 g = 15%.\nSteps: 1) Stir tonka, cacao, vanilla in clean glass. 2) Add tuberose, jasmine sambac; stir 1 min. 3) Add almond, coffee last so the opening stays bright. 4) Add alcohol slowly, stir, funnel into dark glass, label date/ingredients.\nCure: cool/dark 2-3 weeks, shake daily in week 1; rest 1 more week if coffee smells harsh. Chill 24 h, paper-filter if cloudy. Test on paper weekly; wear only when coffee stops shouting over the tuberose.\nSafety: obey supplier IFRA/skin limits (pre-dilute/cut any oil over limit, top up with alcohol). Patch-test inside elbow 24 h; stop if red/itchy. Avoid eyes/broken skin; flammable until dry."
def main():
    p = argparse.ArgumentParser(description="Write the entry text.")
    p.add_argument("--output", default="/output/entry.txt")
    args = p.parse_args()
    assert TEXT and TEXT == TEXT.strip() and "  " not in TEXT
    assert TEXT.isascii() and len(TEXT) <= 1000, len(TEXT)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(TEXT)
if __name__ == "__main__":
    main()
