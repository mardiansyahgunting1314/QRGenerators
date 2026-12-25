"""Batch generation of colour-coded QR codes."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Iterable, List, Optional, Sequence


@dataclass(frozen=True)
class QrCategory:
    """One kind of QR code: its colour and where its files go."""

    name: str
    color: str
    output_dir: Path
    suffix: str


class QrBatchGenerator:
    """Write one numbered PNG per value for a category."""

    def __init__(self, category: QrCategory, box_size: int = 10, border: int = 4) -> None:
        self.category = category
        self.box_size = box_size
        self.border = border

    def filename(self, index: int) -> str:
        return f"{index:03d}_{self.category.suffix}.png"

    def generate(self, values: Iterable[str]) -> List[Path]:
        """Create the images and return their paths."""
        import qrcode

        self.category.output_dir.mkdir(parents=True, exist_ok=True)
        paths = []
        for index, value in enumerate(values, start=1):
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=self.box_size,
                border=self.border,
            )
            qr.add_data(value)
            qr.make(fit=True)
            path = self.category.output_dir / self.filename(index)
            qr.make_image(fill_color=self.category.color, back_color="white").save(path)
            paths.append(path)
        return paths


def read_values(arguments: Sequence[str], input_file: Optional[Path]) -> List[str]:
    """Split the input file and arguments on whitespace; file values come first."""
    text = input_file.read_text(encoding="utf-8-sig") if input_file else ""
    return text.split() + " ".join(arguments).split()


def run(category: QrCategory, argv: Optional[Sequence[str]] = None) -> int:
    """Command-line entry point shared by the category scripts."""
    parser = argparse.ArgumentParser(description=f"Generate {category.name} QR codes.")
    parser.add_argument("values", nargs="*", help="values to encode")
    parser.add_argument("--input", type=Path,
                        help="text file with values separated by spaces or new lines")
    parser.add_argument("--output-dir", type=Path, default=category.output_dir,
                        help=f"output folder (default: {category.output_dir})")
    args = parser.parse_args(argv)

    try:
        values = read_values(args.values, args.input)
        if not values:
            parser.error("provide at least one value or --input FILE")
        generator = QrBatchGenerator(replace(category, output_dir=args.output_dir))
        paths = generator.generate(values)
    except (OSError, ValueError, ImportError) as exc:
        raise SystemExit(f"Error: {exc}")

    print(f"Saved {len(paths)} QR code(s) to {args.output_dir}")
    return 0
