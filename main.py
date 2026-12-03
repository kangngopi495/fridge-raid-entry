"""Fridge Raid Breakfast entry.

Writes one complete 10-minute, high-protein student breakfast recipe
to ``entry.txt`` inside the output directory given by
``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

The dish: a runny-egg oat skillet slid onto toast, finished with cold
Greek yogurt. Hot runny egg against cold yogurt, crisp toast underneath.
"""

import os

RECIPE = (
    "Runny-Egg Oat Toast: 10 Minutes, ~31g Protein\n"
    "\n"
    "Serves 1. One pan, one hob, 10 minutes. Rough protein per serving: "
    "~31g (2 eggs ~12g, 40g oats ~5g, 100g Greek yogurt ~10g, "
    "1 slice bread ~4g).\n"
    "\n"
    "Ingredients: 2 large eggs; 40g rolled oats; 100g Greek yogurt; "
    "1 slice bread; 80g frozen spinach; 1 tsp butter or oil; "
    "1/4 tsp salt; a pinch of black pepper; a pinch of paprika; "
    "a pinch of chilli flakes.\n"
    "\n"
    "Steps:\n"
    "1. Toast the bread in the dry pan, 1 minute a side, then set it aside.\n"
    "2. Melt the butter in the same pan over medium heat, add the spinach "
    "and cook 2 minutes until wilted and the water has gone.\n"
    "3. Whisk the eggs with the oats, salt and pepper, then pour over "
    "the spinach.\n"
    "4. Cook 3 minutes, nudging the edges in, until set at the edges but "
    "still slightly runny in the middle.\n"
    "5. Slide the egg-oat skillet onto the toast.\n"
    "6. Dollop the cold yogurt on top, then finish with paprika and "
    "chilli flakes. Hot runny egg, cold yogurt, crisp toast - eat at once."
)


def main() -> None:
    # Validate the entry contract before writing: UTF-8 text,
    # 1-1000 characters, not only whitespace.
    assert RECIPE.strip(), "recipe must not be blank"
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)  # no trailing newline


if __name__ == "__main__":
    main()
