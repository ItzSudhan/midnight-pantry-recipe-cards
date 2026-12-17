"""Write the midnight pantry recipe card entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 1000

ENTRY = """MIDNIGHT PEANUT SESAME NOODLES
Serves 1 | 10 min | 1 pot + your bowl

INGREDIENTS
100 g dried noodles (or 1 instant ramen block, sachet binned)
2 tbsp (30 g) peanut butter, smooth or crunchy
1 tbsp soy sauce
1 tsp vinegar (rice, cider or white)
1 tsp sugar or honey
1/2 tsp chilli flakes (or 1 tsp chilli oil)
1 tsp sesame oil (optional)

METHOD
1. Boil 1 litre of water. Cook the noodles for the packet time (instant ramen: 3 minutes).
2. Meanwhile, stir everything else together in your serving bowl.
3. Spoon 3 tbsp (45 ml) of the boiling noodle water into the bowl. Whisk with a fork until smooth and glossy, like pouring cream.
4. Drain the noodles, tip them into the bowl and toss for 30 seconds until every strand is coated. Too thick? Add 1 more tbsp of water.

PRO TIP
Don't skip the vinegar. Without it peanut sauce tastes flat and heavy; one teaspoon of any vinegar cuts the richness and makes it taste like takeaway.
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
