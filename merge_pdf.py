"""Merge two PDF files into one.

Usage:
    python merge_pdf.py <file1.pdf> <file2.pdf> [output.pdf]

If no output path is given, the result is written next to file1 as
"<file1name>_<file2name>.pdf".
"""

import argparse
import sys
from pathlib import Path

try:
    from pypdf import PdfWriter
except ImportError:
    sys.exit("pypdf is required: pip install pypdf")


def main() -> None:
    parser = argparse.ArgumentParser(description="Merge two PDF files.")
    parser.add_argument("file1", type=Path, help="first PDF")
    parser.add_argument("file2", type=Path, help="second PDF (appended after the first)")
    parser.add_argument("output", type=Path, nargs="?", help="output path (optional)")
    args = parser.parse_args()

    for f in (args.file1, args.file2):
        if not f.is_file():
            sys.exit(f"Error: file not found: {f}")

    output = args.output or args.file1.with_name(f"{args.file1.stem}_{args.file2.stem}.pdf")
    if not output.suffix:
        output = output.with_suffix(".pdf")

    writer = PdfWriter()
    for f in (args.file1, args.file2):
        writer.append(str(f))

    output.parent.mkdir(parents=True, exist_ok=True)
    with open(output, "wb") as fh:
        writer.write(fh)

    print(f"Merged -> {output}")


if __name__ == "__main__":
    main()
