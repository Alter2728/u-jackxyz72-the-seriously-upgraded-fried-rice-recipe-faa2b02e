#!/usr/bin/env python3
"""Write the upgraded fried rice recipe entry for the make.fun text bounty."""

import os

RECIPE = """GARLIC-CHILI CRISP CHICKEN FRIED RICE
Serves 2. Start with 3 cups (450 g) cold cooked jasmine rice, ideally day-old, broken into separate grains.
Sauce: 1 tablespoon light soy sauce, 2 teaspoons dark soy sauce, 1 teaspoon oyster sauce, 1 teaspoon sugar, 1/2 teaspoon white pepper, and 1 teaspoon sesame oil.
Protein: 180 g chicken thigh cut into 1 cm pieces, mixed with 1 teaspoon soy sauce and 1 teaspoon cornstarch for 10 minutes.
Egg and vegetables: 2 eggs beaten with a pinch of salt; 80 g peas, 60 g finely diced carrot, 40 g sweet corn, and 3 scallions sliced, whites and greens separated.
Aromatics and fat: 4 garlic cloves minced, 1 teaspoon grated ginger, 1 tablespoon chili crisp, and 2 tablespoons neutral oil.
Method: 1) Stir the sauce together. Heat a wok over medium-high heat, add 1 teaspoon oil, scramble the eggs for 45 seconds until just set, then remove them. 2) Raise the heat to high, add 1 tablespoon oil, and stir-fry the chicken for 3-4 minutes until browned and cooked through. 3) Add the remaining oil, garlic, ginger, scallion whites, carrot, peas, and corn; stir-fry for 2 minutes. 4) Add the rice and spread it across the wok. Leave it undisturbed for 45 seconds, then toss for 2-3 minutes over high heat until the grains are hot and lightly toasted at the edges. 5) Pour the sauce around the hot edge of the wok, toss for 1 minute, then fold in the eggs, chili crisp, and scallion greens. Taste and add a pinch of salt only if needed.
Variations: 1) Shrimp version: replace the chicken with 150 g peeled shrimp and cook it for only 90 seconds. 2) Vegetarian version: use 180 g firm tofu and 120 g mushrooms, and replace the oyster sauce with mushroom sauce.
Three tips for separate, smoky, never-soggy grains: 1) Use cold, dry rice and break up every clump before it hits the wok. 2) Keep the wok very hot and avoid crowding it; cook in two batches if the rice steams instead of sizzling. 3) Add the sauce late and around the wok's edge so it sizzles and coats the grains instead of pooling under them."""


def main() -> None:
    required = ("Sauce:", "Protein:", "Egg and vegetables:", "Aromatics", "Method:", "Variations:", "Three tips")
    if len(RECIPE.strip()) < 500 or any(part not in RECIPE for part in required):
        raise ValueError("recipe entry is missing a required section")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
