---
name: pdf-to-word-simple
description: Convert PDF files to editable Word (.docx) on request. Use when users ask for "PDF 转 Word", "PDF转成Word", "PDF to Word", "pdf to docx", or want a PDF made editable in Word. Best-effort text extraction; no OCR for scanned PDFs.
---

# PDF to Word (Simple)

## Workflow

1. Obtain the PDF file or path.
2. Set expectation if user wants perfect layout: best-effort text extraction; layout may differ.
3. Run the conversion script internally. Do not show commands to the user.
4. Return the generated .docx file.
5. If output has no text, explain the PDF is likely scanned and ask for OCR or the original text source.

## Command (internal only)

Run from the skill root:

```bash
python scripts/convert_pdf_to_docx.py "<input.pdf>" --out "<output.docx>" --overwrite
```

## Output rules

- Default output: same directory, same base name with .docx
- If user provides an output name, use it
- Preserve file name characters

## Limitations to communicate

- Best-effort conversion; tables and columns may shift
- Scanned PDFs may yield empty output (no OCR)
