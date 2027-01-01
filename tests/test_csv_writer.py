import csv
import tempfile
import unittest
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location

spec = spec_from_file_location(
    "csv_writer",
    Path(__file__).resolve().parents[1] / "csv_uretici.py",
)
module = module_from_spec(spec)
spec.loader.exec_module(module)


class CsvWriterTests(unittest.TestCase):
    def test_writes_csv_header_and_requested_rows(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "sample.csv"
            module.generate_sample_csv(output, 3)
            with output.open(encoding="utf-8-sig", newline="") as source:
                rows = list(csv.reader(source))
        self.assertEqual(rows[0], ["id", "name", "surname"])
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[1], ["1", "Name1", "Surname1"])

    def test_rejects_invalid_row_count(self):
        for count in (0, -1, 10001, True, 2.5):
            with self.subTest(count=count):
                with self.assertRaises(ValueError):
                    module.generate_sample_csv("unused.csv", count)


if __name__ == "__main__":
    unittest.main()
