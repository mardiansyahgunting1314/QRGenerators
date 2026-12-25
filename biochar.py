"""Generate black QR codes for biochar values."""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

from qr_batch import QrCategory, run

CATEGORY = QrCategory(name="biochar", color="black",
                      output_dir=Path("biochar"), suffix="biochar")


def main(argv: Optional[Sequence[str]] = None) -> int:
    return run(CATEGORY, argv)


if __name__ == "__main__":
    raise SystemExit(main())
