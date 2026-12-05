from pathlib import Path

# Keep the submitted line reproducible across runs.


def main() -> None:
    Path("/output/entry.txt").write_text(
        "It was a dry run—production just had the same connection string."
    )


if __name__ == "__main__":
    main()
