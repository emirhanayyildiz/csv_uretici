# CSV Generator

A small Tkinter utility that creates local synthetic CSV sample files for testing and learning.

## Features

- Generate between 1 and 10,000 sample rows.
- Write UTF-8-with-BOM CSV files for spreadsheet compatibility.
- Save to a location selected through the native file dialog.
- Use Python's standard-library `csv` module.
- No network access or external Python packages required.

## Requirements

- Python 3.10+
- Tkinter

## Run

```bash
python csv_uretici.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Note

The generated names are synthetic placeholders for testing; they do not represent real people.

## License

MIT. See [LICENSE](LICENSE).
