"""One-Sentence Office Joke-Off: write the joke to /output/entry.txt.

The joke: the office printer only jams when someone whispers "this is
urgent," which makes it the only one here who truly enforces
work-life balance.
"""

import os

JOKE = (
    "The office printer only jams when someone whispers 'this is urgent,' "
    "which is why we all agree it is the only one here who truly enforces "
    "work-life balance."
)


def validate(joke):
    """The gate: UTF-8 text of 1 to 199 characters, exactly one sentence."""
    assert 1 <= len(joke) <= 199, f"joke is {len(joke)} characters"
    assert joke.endswith(".") and joke.count(".") == 1, "must be one sentence"


def main():
    validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
