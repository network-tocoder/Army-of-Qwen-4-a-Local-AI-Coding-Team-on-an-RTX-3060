# Contract (shared by all agents; only the orchestrator may change it)

## Transaction (one dict per row)
| key | type | rule |
|---|---|---|
| date | str | ISO `YYYY-MM-DD` |
| description | str | upper-case, trimmed, no reference numbers |
| debit | float | money out, positive, 2 decimals, 0.0 if none |
| credit | float | money in, positive, 2 decimals, 0.0 if none |
| balance | float | running balance after the row, 2 decimals (can be negative) |
| category | str | from `src/categorize.py` (optional for parsers) |

## Functions and owners
| File | Function | Owner |
|---|---|---|
| src/parsers/__init__.py | `parse_statement(path: str) -> list[dict]` (routes by file type and layout) | Parser |
| src/parsers/pdf_text.py | `parse_text_pdf(path: str) -> list[dict]` | Parser |
| src/parsers/ocr.py | `ocr_lines(path: str) -> list[str]`, `parse_ocr(path: str) -> list[dict]` | Parser |
| src/categorize.py | `categorize(description: str) -> str` | Exporter |
| src/export/excel.py | `write_excel(rows: list[dict], out_path: str, title: str = "") -> None` | Exporter |
| src/cli.py | `python -m src.cli <file> -o <out.xlsx>` | App |
| src/app.py | Streamlit UI | App |
| tests/ | pytest tests | QA |

## Libraries (pip only)
pdfplumber, pymupdf, rapidocr-onnxruntime, openpyxl, streamlit, pytest
