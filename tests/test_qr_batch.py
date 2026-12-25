import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import biochar  # noqa: E402
import equipment  # noqa: E402
import fertilizer  # noqa: E402
from qr_batch import QrBatchGenerator, read_values  # noqa: E402


class QrBatchTest(unittest.TestCase):
    def test_file_names_per_category(self):
        names = [QrBatchGenerator(m.CATEGORY).filename(1)
                 for m in (biochar, equipment, fertilizer)]
        self.assertEqual(names, ["001_biochar.png", "001_equipments.png",
                                 "001_fertilizer.png"])

    def test_generates_one_png_per_value(self):
        with tempfile.TemporaryDirectory() as tmp:
            category = replace(fertilizer.CATEGORY, output_dir=Path(tmp) / "out")
            paths = QrBatchGenerator(category).generate(["a", "b"])
            self.assertEqual([p.name for p in paths],
                             ["001_fertilizer.png", "002_fertilizer.png"])
            self.assertTrue(all(p.is_file() for p in paths))

    def test_reads_file_and_arguments(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "values.txt"
            source.write_text("one\ntwo three\n", encoding="utf-8")
            self.assertEqual(read_values(["four"], source),
                             ["one", "two", "three", "four"])


if __name__ == "__main__":
    unittest.main()
