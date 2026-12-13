import os

ENTRY = """Mademoiselle at Home (30 ml spray)
You need: small spray bottle, 2 tbsp vodka, 1 tsp distilled water, 1/2 tsp lychee syrup (from canned lychees).
Drops: bergamot 12, sweet orange 10, rose 8, jasmine 6, patchouli 4, vanilla extract 4, white musk oil 3, vetiver 2.
1. Base first: patchouli, vetiver, vanilla, musk into the bottle.
2. Heart next: rose, jasmine, lychee syrup — the syrup is the juicy bridge carrying rose into the citrus.
3. Top last: bergamot and orange, so the sparkle stays bright.
4. Add vodka and water, cap, shake hard one minute.
5. Stand in warm tap water 10 minutes, shake again. Wearable tonight, rounder tomorrow. Spray pulse points: orange first, rose-lychee middle, patchouli-musk warmth underneath."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
