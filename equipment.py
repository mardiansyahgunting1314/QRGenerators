"""Generate red QR codes for equipment values."""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

from qr_batch import QrCategory, run

CATEGORY = QrCategory(name="equipment", color="red",
                      output_dir=Path("equipment"), suffix="equipments")


def main(argv: Optional[Sequence[str]] = None) -> int:
    return run(CATEGORY, argv)


if __name__ == "__main__":
    raise SystemExit(main())
