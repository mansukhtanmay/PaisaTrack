# PaisaTrack — Personal Finance Tracker

A local Streamlit dashboard for recording income and expenses, viewing monthly balances, exploring spending charts, tracking a budget and exporting transactions to CSV.

## Run locally
Install Python 3.10 or later, then open a terminal in this folder:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Transactions are stored in a local SQLite database (`finance.db`) created automatically. The budget setting is a session input, not persisted. This is a single-user learning project, not a production financial service. Use sample data rather than sensitive financial information.

## Features
- Add income and expense records
- Filter by month and view totals
- Interactive Plotly charts and budget progress
- Export monthly data as CSV and delete individual records

## Stack
Python, Streamlit, pandas, Plotly, SQLite.
