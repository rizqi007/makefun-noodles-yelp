"""Instant noodles leave a one-line Yelp review of your life choices."""

import os


def build_review():
    stars = "★☆☆☆☆"
    review = (
        f"{stars} Third night this week: skipped the gym, the budget, "
        "and replying to Mom, then called me dinner. "
        "Ambiance: sink. Lighting: fridge. Growth: pending."
    )
    return review


def main():
    line = build_review()
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
