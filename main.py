#!/usr/bin/env python3
"""Write one short DIY perfume recipe inspired by Coco Mademoiselle's public notes."""
import os

RECIPE = """Paris Morning, My Way - 10 ml inspired-by EDP
You need: a 10 ml glass spray bottle, small funnel, 8 ml perfumer's alcohol (or 190-proof vodka), and cosmetic fragrance/essential oils.
1. Base first: patchouli 3 drops, vetiver 1, vanilla 3, white musk 5.
2. Heart next: May rose 7 drops, jasmine 5, lychee 3. Lychee is my bridge: it makes the rose sparkle instead of turning powdery.
3. Top last: Sicilian orange 6 drops, bergapten-free bergamot 5.
4. Fill with the alcohol, cap, shake 30 seconds, chill 1 hour. Wear it today; it turns rounder after 24 hours, no long maceration.
5. Patch-test first, then 2 sprays over unscented lotion on wrists and neck.
Bright citrus opens, rose-jasmine-lychee blooms, then patchouli, vetiver, vanilla and white musk linger clean, warm and polished.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
