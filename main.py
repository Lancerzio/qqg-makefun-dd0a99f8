from pathlib import Path


def main() -> None:
    destination = Path("/output/entry.txt")
    warning = (
        "WARNING: Do not ask me to think outside the box "
        "while the box is a dropdown with three approved answers."
    )
    destination.write_bytes(warning.encode("utf-8"))


if __name__ == "__main__":
    main()
