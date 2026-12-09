import os
from pathlib import Path

ENTRY_TEXT = "fix: checkout 500s on orders over $100 — patched 16:58, gone by 17:00"


def main():
    """Write the entry (100 characters max) to entry.txt without a trailing newline.

    Use MAKEFUN_OUTPUT_DIR if set, and /output otherwise.
    """
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
