"""A cat's out-of-office auto-reply, left while its human is on vacation."""

import os

# The reply, in the cat's own priorities: whoever holds the can opener
# is management now, and urgency is something to sit on, not answer.
REPLY = (
    "Auto-reply: my human is on vacation, I am out of office, the neighbor "
    "with the can opener is my manager now, and urgent matters will be sat "
    "on until they stop looking important."
)

MAX_CHARS = 200


def destination():
    """The contest output path, with a local fallback for dry runs."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REPLY + "\n")

    with open(path, encoding="utf-8") as handle:
        saved = handle.read().strip()

    assert saved == REPLY, "entry changed on its way to disk"
    assert "\n" not in saved, "the auto-reply must stay on one line"
    assert 1 <= len(saved) <= MAX_CHARS, f"gate is 1-{MAX_CHARS} chars"
    assert "out of office" in saved and "can opener" in saved
    assert saved.endswith("stop looking important.")
    print(saved)
    print(f"({len(saved)} chars, written to {path})")


if __name__ == "__main__":
    main()
