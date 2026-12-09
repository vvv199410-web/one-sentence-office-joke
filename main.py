"""One-Sentence Office Joke-Off: write the joke to /output/entry.txt.

The joke (Gemini revision): the company's "open-door policy" stays
strictly open so management can watch you panic while your calendar
fills with meetings about why nobody has time to do actual work.
"""

import os

# Second pass: one breath, no setup — the meetings pile up inside one sentence.
JOKE = (
    'Our company\'s "open-door policy" stays strictly open so management can watch you panic while your calendar fills with meetings about why nobody has time to do actual work.'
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
