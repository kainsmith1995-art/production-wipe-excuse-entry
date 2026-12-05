from pathlib import Path


def main() -> None:
    Path("/output/entry.txt").write_text(
        "The backup is fine; I just deleted production to make sure it had something to restore."
    )


if __name__ == "__main__":
    main()
