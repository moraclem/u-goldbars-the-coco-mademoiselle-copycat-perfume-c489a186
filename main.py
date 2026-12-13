"""Write a short DIY perfume recipe inspired by Coco Mademoiselle."""

import os

RECIPE = """Two-Morning Mademoiselle (10 ml spray)
Need: 10 ml spray bottle, 8 ml perfumer's alcohol (or 190-proof vodka), dropper oils; lychee and white musk as fragrance oils.
1. Pour in the alcohol. Base: 2 drops patchouli, 1 vetiver, 3 vanilla, 3 white musk.
2. Heart: 3 drops May rose, 3 jasmine, 2 lychee.
3. Half the top: 3 drops Sicilian orange, 2 bergamot. Cap; shake 30 seconds.
4. Label it with the date. Rest overnight in a dark cupboard; the rose settles into the musk.
5. Next morning add the remaining top: 3 drops Sicilian orange, 2 bergamot. Shake; rest 2 hours.
6. Spray your wrist once; wait 15 minutes before judging. Patch-test first, avoid broken skin, use within 3 months.
Two-stage citrus keeps the opening bright instead of fading into the base overnight.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
