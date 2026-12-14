"""Load the processed data into an in-memory SQLite database and run sql/analysis.sql.

Run from the repository root:  python src/run_sql.py
"""
import re
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load_queries(path=ROOT / "sql" / "analysis.sql"):
    """Split the SQL file into {name: query} on its '-- name:' lines."""
    parts = re.split(r"^-- name: (\w+)\s*$", path.read_text(encoding="utf-8"), flags=re.M)
    return dict(zip(parts[1::2], (q.strip() for q in parts[2::2])))


def run_all():
    connection = sqlite3.connect(":memory:")
    try:
        data = pd.read_csv(ROOT / "data" / "processed" / "passengers.csv")
        data.to_sql("passengers", connection, index=False)
        return {name: pd.read_sql_query(sql, connection)
                for name, sql in load_queries().items()}
    finally:
        connection.close()


if __name__ == "__main__":
    for name, result in run_all().items():
        print(f"\n== {name} ==")
        print(result.to_string(index=False))
