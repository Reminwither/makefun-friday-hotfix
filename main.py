import os
from pathlib import Path

ENTRY_TEXT = "fix: checkout 500s on orders over $100 — patched 16:58, gone by 17:00"


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
