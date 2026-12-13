"""Grandma's chicken noodle soup, in one line.

Ginger and soy sauce are the quiet workhorses of a home kitchen:
they turn plain bones and water into something that smells like
someone is looking after you. That is what "taste of home" means.
"""

import os

LINE = (
    "Grandma's chicken noodle soup: simmer the bones with a whole knob "
    "of ginger and a splash of soy sauce until the kitchen smells like a hug."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
