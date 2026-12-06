from pathlib import Path


def main() -> None:
    warning = "WARNING: Do not ask me to think outside the box when the box is a menu with three approved answers."
    Path("/output/entry.txt").write_text(warning, encoding="utf-8")


if __name__ == "__main__":
    main()
