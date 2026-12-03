#!/usr/bin/env python3
"""Write the upgraded fried rice recipe entry for the make.fun text bounty."""

import os

RECIPE = """MISO-BUTTER SHRIMP FRIED RICE (serves 2). Rice: 450g cold cooked jasmine rice. Sauce: 1 tbsp white miso, 1 tbsp soy, 1 tsp mirin, 1 tsp sugar, 1/2 tsp black pepper. Protein: 180g peeled shrimp with 1/2 tsp salt. Egg & veg: 2 eggs; 100g edamame, 60g diced zucchini, 2 scallions sliced. Aromatics: 20g butter, 2 garlic cloves minced, 1 tsp lemon zest, 1 tbsp neutral oil. Method: 1) Whisk sauce. Medium heat, oil, scramble eggs 45s, remove. 2) High heat, butter, shrimp 90s until pink, remove. 3) Garlic and veg 2 min. 4) Rice in, spread, leave 45s, toss 2-3 min. 5) Sauce around the edge, toss 1 min; return shrimp and egg, add zest and scallions. Variations: salmon flakes or edamame-only vegetarian with extra mushrooms. Tips: dry cold rice; hot uncrowded wok; sauce last, at the edge, for smoky separate grains."""


def main() -> None:
    required = ("Sauce:", "Protein:", "Egg & veg:", "Aromatics:", "Method:", "Variations:", "Tips:")
    if not 500 <= len(RECIPE) <= 1000 or any(part not in RECIPE for part in required):
        raise ValueError("recipe entry is missing a required section")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
