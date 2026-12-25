"""Generate green QR codes for fertilizer values."""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

from qr_batch import QrCategory, run

CATEGORY = QrCategory(name="fertilizer", color="green",
                      output_dir=Path("fertilizer"), suffix="fertilizer")


def main(argv: Optional[Sequence[str]] = None) -> int:
    return run(CATEGORY, argv)


if __name__ == "__main__":
    raise SystemExit(main())
