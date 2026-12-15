# SPDX-License-Identifier: MIT
"""Write the single to-do list item that never gets done."""

import os
from pathlib import Path

ENTRY = "Send Aunt Carol a thank-you note for the wedding gift (2019)"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
