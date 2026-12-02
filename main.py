import os
from pathlib import Path

ENTRY = """Seriously Upgraded Chicken Fried Rice (serves 2)
3 cups cold day-old jasmine rice, grains separated
200g chicken thigh, 1cm dice; marinate 10 min in 1 tsp soy + 1/2 tsp cornstarch
2 eggs, beaten with pinch salt
80g peas, 70g carrot finely diced, 3 spring onions (whites/greens apart)
3 garlic cloves minced, 1 tsp ginger grated, 1 small red chilli sliced
Sauce: 2 tbsp light soy, 1 tsp dark soy, 1 tsp sugar, 1/2 tsp white pepper, 1 tsp sesame oil
1) Smoking wok, high heat, 1 tbsp oil: scramble egg 30 sec, remove.
2) 1 tbsp oil: chicken still 1 min, stir-fry 2 min; remove.
3) 1 tbsp oil: carrot 1 min; garlic, ginger, chilli, whites 20 sec.
4) Rice in, spread flat 45 sec, toss; repeat 2-3 min till toasted.
5) Peas, chicken, egg back; sauce round edge, toss 1 min; greens on top.
Variations: prawn—180g prawns, 90 sec only; veggie—200g tofu + 100g mushrooms, +1 tsp soy.
Tips: cold dry rice only (fresh=soggy); smoking wok, small batch=smoky wok hei; sauce last, round edge, never drown grains."""


def output_path():
    env = os.environ.get("MAKEFUN_OUTPUT")
    if env:
        return Path(env)
    if Path("/output").exists():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main():
    # Gate: complete recipe text must be 1-1000 characters.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-1000")
    if ENTRY.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    # Read back and verify the file matches exactly, byte for byte in text.
    if path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("read-back does not match entry")


if __name__ == "__main__":
    main()
