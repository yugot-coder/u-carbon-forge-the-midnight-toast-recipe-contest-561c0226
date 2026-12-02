"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt.
Standard library only.
"""

import os

RECIPE = """Midnight Churro Toast

One thick slice of white bread, buttered on both sides with 1 tbsp soft butter. Fry it in a dry pan over medium heat, 2 minutes a side, until the edges turn golden and crisp and the middle stays soft. While it sizzles, mix 2 tsp sugar with 1/4 tsp cinnamon. Lift the hot toast onto a plate, shower it with the cinnamon sugar so it melts into a crackling coat, and finish with 1 tsp honey drizzled in slow ribbons. Eat it at once, standing in the dark kitchen: hot, sticky, sparkling -- five minutes from craving to first bite."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    path = OUTPUT_PATH
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        # Fallback for local runs where /output is not writable.
        path = os.path.join(os.path.dirname(__file__), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    print("wrote %s (%d characters)" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
