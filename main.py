"""Write the midnight pantry recipe card entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 1000

ENTRY = """MIDNIGHT EGG FRIED RICE
Rescues leftover rice | Serves 1 | 10 min | 1 frying pan

INGREDIENTS
300 g (2 cups) cold cooked rice, clumps crumbled
2 eggs, beaten
1 tbsp neutral oil
1 garlic clove, chopped (or 1/4 tsp garlic powder)
4 tsp soy sauce
1/2 tsp sugar
Optional: handful of frozen peas, 1/2 tsp sesame oil

RATIO: per 1 cup of rice, 1 egg and 2 tsp soy sauce.

METHOD
1. Heat the oil in your largest frying pan on high until it shimmers, about 1 minute.
2. Pour in the eggs. Stir for 20 seconds, until just set but still glossy. Push them to one side.
3. Add the rice, garlic and peas. Press flat, leave 1 minute to crisp, then toss. Repeat 3 times (4 minutes) until every grain is hot.
4. Pour the soy around the hot edge of the pan so it sizzles, add the sugar and toss everything together for 30 seconds. Off the heat, add the sesame oil.

PRO TIP
Only fresh rice? Spread it thin on a plate and microwave it uncovered for 2 minutes. Dry grains fry; wet grains steam into mush.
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
