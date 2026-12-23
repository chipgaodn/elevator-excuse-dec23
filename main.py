"""The elevator explains itself: one petty line, written to /output/entry.txt."""

import os

LINE = (
    "I stopped between 4 and 5 because Mrs. Chen's chihuahua has nosed my "
    "alarm button 38 times this month, and today I finally pressed back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
