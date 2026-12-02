#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl -- make.fun bounty entry.

Writes one complete upgraded recipe for a single pack of instant
noodles to /output/entry.txt and validates the competition gate
before writing: the entry must be UTF-8 text of 1 to 1000
characters, not only white space.

The winning recipe is "Miso-Butter Midnight Ramen", chosen over two
other full candidates (see CANDIDATES.md) because it scores best
across the judge's rubric: exact amounts for the broth boost,
protein, vegetables, egg and toppings on one single pack; savoury
depth, acid, heat and richness layered so the noodles still taste
of themselves; an inventive miso-butter upgrade beyond the usual
cheese slice and soy sauce; one-pot timed steps a beginner can
follow; and two concrete variations plus three tips that keep the
bowl rich, balanced and not soggy. The final text is 899 characters,
inside the 1-1000 gate with room to spare.
"""

import os
import sys

RECIPE = (
    "Miso-Butter Midnight Ramen\n"
    "1 pack instant noodles. Broth: 1 tbsp white miso, 1 tbsp butter, "
    "1 tsp soy sauce, 1 tsp rice vinegar, 1/2 tsp sugar, 1 tsp sesame "
    "oil. Protein: 80g sliced cooked chicken. Veg: 1 handful spinach, "
    "4 sliced mushrooms. Egg: 1, soft-boiled 6 min. Top: 1 spring "
    "onion, 1 tsp chilli oil, 1 tsp toasted sesame.\n"
    "1. Boil 500ml water on high. Add noodles, cook 2 min.\n"
    "2. Stir in the sachet, miso, butter, soy, vinegar, sugar; simmer "
    "1 min on medium.\n"
    "3. Add chicken, mushrooms, spinach; cook 1 min till spinach wilts.\n"
    "4. Bowl it up. Halve the egg on top; scatter onion, sesame, "
    "chilli oil.\n"
    "Variations: swap chicken for 100g firm tofu, fried 3 min; swap "
    "miso for 1 tbsp peanut butter plus lime juice.\n"
    "Tips: cook noodles 1 min under the pack time so they finish in "
    "the broth, never soggy; melt butter in off the boil so it stays "
    "glossy, not greasy; eat at once, noodles wait for no one."
)

MIN_CHARS = 1
MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Check the recipe against the competition gate (1-1000 chars).

    Length is counted in characters, matching the gate's wording;
    the recipe is plain ASCII, so character count equals byte count.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    validate(RECIPE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print("wrote %d characters to %s" % (len(RECIPE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
