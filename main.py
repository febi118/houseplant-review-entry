import os

LINE = (
    "Overall: Needs Improvement — watering by guilt, sunlight by rumor, "
    "three leaves yellowed without a support plan, and your three-week "
    "absence had no delegate, only a closed blind."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
