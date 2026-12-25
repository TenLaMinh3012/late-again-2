"""Late again: revolving door hostage."""

import os

# Three extra rotations, wrong street, total confidence.
HOSTAGE = "The revolving door took me hostage for three extra rotations,"
RELEASE = "then released me facing the wrong street"
CONFIDENCE = "with complete confidence."
LIMIT = 200


def build_line() -> str:
    beats = [HOSTAGE, RELEASE, CONFIDENCE]
    return " ".join(beats).strip()


def check(line: str) -> None:
    assert line, "line must not be empty"
    assert len(line) <= LIMIT, len(line)
    assert "\n" not in line


def emit(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    excuse = build_line()
    check(excuse)
    emit(excuse)
