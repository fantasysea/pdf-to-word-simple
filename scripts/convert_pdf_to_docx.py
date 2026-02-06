#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from docx import Document
from pypdf import PdfReader


def convert_pdf_to_docx(input_path: Path, output_path: Path) -> None:
    reader = PdfReader(str(input_path))
    doc = Document()

    for page_index, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        lines = text.splitlines()

        if lines:
            previous_blank = False
            for line in lines:
                line = line.strip()
                if not line:
                    if previous_blank:
                        continue
                    doc.add_paragraph("")
                    previous_blank = True
                    continue
                doc.add_paragraph(line)
                previous_blank = False

        if page_index < len(reader.pages) - 1:
            doc.add_page_break()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert a PDF to DOCX (best-effort).")
    parser.add_argument("input", help="Path to input PDF file")
    parser.add_argument("--out", help="Output DOCX path (default: same name, .docx)")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite output if it exists")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        parser.error(f"Input PDF not found: {input_path}")

    if input_path.suffix.lower() != ".pdf":
        parser.error("Input file must be a .pdf")

    output_path = Path(args.out) if args.out else input_path.with_suffix(".docx")
    if output_path.exists() and not args.overwrite:
        parser.error(f"Output exists: {output_path} (use --overwrite)")

    convert_pdf_to_docx(input_path, output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
