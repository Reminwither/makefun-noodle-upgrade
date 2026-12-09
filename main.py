import os
from pathlib import Path

ENTRY_TEXT = (
    "Crack an egg into the final 90 seconds, heat off, and let the broth poach it "
    "silky; drizzle the oil packet over the top, never in. Instant noodles, deluxe mode."
)


def main():
    """Write the entry (limit 180 characters) verbatim to entry.txt.

    Create the directory if needed, using MAKEFUN_OUTPUT_DIR when set or
    /output by default. Write UTF-8 without adding a trailing newline.
    """
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
