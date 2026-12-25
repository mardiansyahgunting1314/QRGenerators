# QRGenerators

Command-line Python scripts that generate QR code images in batches, one color per category.

## Features

- One numbered PNG per value
- Values from arguments, a text file, or both
- A separate color and output folder for each category

| Script | Color | Output folder | File name pattern |
| --- | --- | --- | --- |
| `biochar.py` | black | `biochar/` | `NNN_biochar.png` |
| `equipment.py` | red | `equipment/` | `NNN_equipments.png` |
| `fertilizer.py` | green | `fertilizer/` | `NNN_fertilizer.png` |

## Requirements

- Python 3.9 or later
- `qrcode` with the Pillow extra (`qrcode[pil]`)

## Installation

```bash
git clone https://github.com/mardiansyahgunting1314/QRGenerators.git
cd QRGenerators
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python biochar.py ITEM-001 ITEM-002
python equipment.py --input values.txt
python fertilizer.py --input values.txt --output-dir labels
```

| Argument | Description |
| --- | --- |
| `values` | Values to encode |
| `--input` | UTF-8 text file with values separated by spaces or new lines |
| `--output-dir` | Output folder; defaults to the category name in the current directory |

Values from the file are numbered first, then values from the arguments.

## Tests

```bash
python -m unittest discover -s tests
```

## Project structure

```text
qr_batch.py        # QrCategory, QrBatchGenerator and the shared CLI
biochar.py         # black QR codes
equipment.py       # red QR codes
fertilizer.py      # green QR codes
tests/             # unit tests
requirements.txt
```

## Limitations

- A value that contains spaces is split into several QR codes.
- Numbering restarts at 001 on every run, so files with the same number are overwritten.
