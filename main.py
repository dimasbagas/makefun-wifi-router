"""One-line excuse from a Wi-Fi router that dropped your call."""

import os

LINE = (
    "I didn't drop your call; I handed it to the microwave for one "
    "second, and it has been telling your boss about leftovers ever since."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
