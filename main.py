"""One line: a Wi-Fi router finally confesses why it dies every night."""

import os

LINE = (
    "I don't die at 11:47 every night; I clock out, because nobody pays me "
    "overtime to buffer your movie, your brother's ranked match, and your "
    "fridge's firmware update."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
