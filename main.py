import os

RECIPE = """Kitchen Vie - original inspired-by La Vie Est Belle (public notes only), about 30g.
Weigh on a 0.1g scale, cosmetic-grade fragrance oils: Top: blackcurrant 0.6g, pear 0.9g. Heart: iris 0.8g, jasmine 0.7g, orange blossom 0.6g. Base: praline 0.8g, vanilla 0.7g, patchouli 0.4g, tonka bean 0.5g. Plus perfumer's alcohol 24.0g. Total 30.0g (20% scent).
1) In a clean glass, weigh base, then heart, then top; stir 30 seconds.
2) Add alcohol slowly, stir 1 minute; funnel into a 30ml dark spray bottle, cap and label with the date.
3) Shake 10 seconds. Macerate cool and dark 14 days, shaking daily in week 1, then rest 2 days. Expect fruity top, powdery floral heart, sweet warm base.
Safety: patch-test 1 spray inside elbow, wait 24 hours; do not use if red or itchy."""


def main():
    # Gate is 1-800 characters; keep a margin and fail loudly if edited over.
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
