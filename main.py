"""Write the selected make.fun entry to the configured output directory."""

import os
from pathlib import Path


ENTRY = "A cybersecurity analyst protects your online accounts like a grandma guards her cookie tin, except burglars keep asking for her maiden name.\n"


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
