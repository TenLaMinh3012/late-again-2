"""A one-line excuse for being late again."""

import os

TEXT = (
    "The revolving door took me hostage for three extra rotations, "
    "then released me facing the wrong street with complete confidence."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
