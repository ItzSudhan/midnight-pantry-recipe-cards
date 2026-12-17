"""Write the midnight pantry recipe card entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 1000

ENTRY = """MIDNIGHT TOMATO BUTTER PASTA
Serves 1 | 15 min | one pot, one pan

INGREDIENTS
100 g dried pasta, any shape
1 litre water + 1 tsp salt
2 tbsp (30 g) tomato paste
20 g butter (or 1 tbsp olive oil)
1 garlic clove, sliced
1/4 tsp chilli flakes
20 g grated parmesan (optional)

METHOD
1. Boil the pasta in the salted water 1 minute less than the packet says. Scoop out a mug of the water before draining.
2. Meanwhile, melt the butter in a pan on medium. Add garlic and chilli; sizzle 30 seconds.
3. Add the paste. Stir and fry 2 minutes until it turns from bright red to brick red.
4. Add 60 ml pasta water and stir to a glossy sauce. Add the pasta and toss 1 minute on low, adding splashes of water until it coats every piece.
5. Off the heat, stir in the cheese. Eat from the pan.

PRO TIP
Cook the pasta in just 1 litre of water: the starchier water binds butter and paste into a creamy sauce with no cream.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    if len(text) > LIMIT:
        raise SystemExit("entry is %d characters, over the %d limit" % (len(text), LIMIT))
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
