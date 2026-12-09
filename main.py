import os

JOKE = (
    "The office printer only jams when someone whispers 'this is urgent,' "
    "which is why we all agree it is the only one here who truly enforces "
    "work-life balance."
)


def main():
    assert 1 <= len(JOKE) <= 199, f"joke is {len(JOKE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
