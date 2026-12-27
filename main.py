"""Entry for make.fun: Sorry I'm Late, the one-line excuse."""

import os

SENTENCE = (
    "Sorry I'm late — I was ready early, then my keys hid, "
    "my shoe broke, and traffic held a parade just for me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
