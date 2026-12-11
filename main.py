"""Write the dying laptop's last words to /output/entry.txt."""

import os

LINE = "At 1%, I die as I lived: overheating, undercharged, and blamed for your Wi-Fi."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
