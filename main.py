"""Tulis baris entri roast bahasa ke entry.txt."""

LINE = "TypeScript: JavaScript in a suit, apologizing for itself one `any` at a time."


def main() -> None:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
