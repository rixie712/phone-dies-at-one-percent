import os

JOKE = (
    "At 1% my phone becomes a monk: screen dim, apps closed, and me "
    "whispering 'just one OTP' like a prayer it has no intention of answering."
)


def main():
    """Write the one-line joke where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(JOKE)


if __name__ == "__main__":
    main()
