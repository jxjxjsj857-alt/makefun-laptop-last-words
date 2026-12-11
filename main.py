"""Write the dying laptop's last words to /output/entry.txt."""

import os

# Shorter and sharper than the first draft: the fans pun carries the joke.
LINE = "Tell my fans I loved them: they were the only ones who ever spun for me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
