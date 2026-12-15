"""An 8g inspired-by La Vie Est Belle kitchen batch."""

import os

ENTRY_TEXT = """Inspired by La Vie Est Belle (public notes) — 8g total

Top: Blackcurrant accord 0.32g; Pear accord 0.48g.
Heart: Iris accord 0.80g; Jasmine absolute 0.16g; Orange blossom absolute 0.16g.
Base: Praline accord 1.20g; Vanilla absolute 0.80g; Patchouli oil 0.08g; Tonka bean absolute 0.40g.
Perfumer's alcohol: 3.60g. Total: 8.00g.

1. Weigh base notes into a small glass vial; swirl to blend.
2. Add heart notes, then top notes, weighing each separately; swirl gently.
3. Add alcohol, cap, and shake lightly for 30 seconds.
4. Macerate capped in a cool, dark place for 7 days, swirling daily; rest 24 hours, then dab lightly from the vial.

Patch-test: Apply one diluted dab to inner forearm; wait 24 hours. Stop if irritation occurs; avoid eyes and broken skin."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as output_file:
        output_file.write(ENTRY_TEXT + "\n")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()