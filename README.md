# merge-pdf

Merge two PDF files into one.

## Install

```
pip install -r requirements.txt
```

## Usage

```
python merge_pdf.py file1.pdf file2.pdf              # -> file1_file2.pdf
python merge_pdf.py file1.pdf file2.pdf merged.pdf   # -> merged.pdf
```

The second file's pages are appended after the first's. If no output path is given,
the result is saved next to the first file as `<file1>_<file2>.pdf`.
