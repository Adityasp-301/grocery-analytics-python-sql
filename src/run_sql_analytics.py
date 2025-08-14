
"""Run core analytics in SQL and export CSVs.
Usage: python src/run_sql_analytics.py
"""
import os, sqlite3, re
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
SQL_DIR = os.path.join(BASE_DIR, "sql")
OUT_DIR = os.path.join(BASE_DIR, "outputs")
DB_PATH = os.path.join(BASE_DIR, "ecom.db")

def split_sql_statements(sql_text):
    # Simple splitter by semicolon followed by newline - robust enough for our queries
    parts = [s.strip() for s in sql_text.split(';') if s.strip()]
    return parts

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)

    with open(os.path.join(SQL_DIR, "analysis.sql"), "r", encoding="utf-8") as f:
        sql = f.read()

    statements = split_sql_statements(sql)

    for idx, stmt in enumerate(statements, start=1):
        try:
            df = pd.read_sql_query(stmt, conn)
            out_path = os.path.join(OUT_DIR, f"sql_result_{idx:02d}.csv")
            df.to_csv(out_path, index=False)
            print(f"Saved: {out_path}")
        except Exception as e:
            print(f"Error running statement {idx}: {e}")

    conn.close()

if __name__ == "__main__":
    main()
