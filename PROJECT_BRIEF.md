# StatementSnap

Turn any bank statement (text PDF, scanned PDF or phone photo) into a clean Excel file, 100% on a local AI worker.

## What it must do
1. Read 3 different bank layouts (samples/01-03), including European number and date format (03).
2. Read a scanned PDF (04) and a phone photo (05) with OCR.
3. Output one standard transaction list: date, description, debit, credit, balance.
4. Auto-categorise each transaction (Food, Groceries, Rent, Income, ...).
5. Excel file with 3 sheets: Transactions (formatted), Summary (in/out per category and totals), Chart (spending by category).
6. Simple web app (Streamlit): drop a file, see the table, download the Excel.

## Done means
- `python judge/score.py` reports at least 95% of rows correct on samples 01-03 and at least 80% on 04-05.
- `python -m src.cli samples/01_maplestone_nov.pdf -o out.xlsx` produces a valid Excel file.
- `streamlit run src/app.py` works for all 5 samples.

All sample data is fictional.
