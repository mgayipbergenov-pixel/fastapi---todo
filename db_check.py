import sqlite3
from pathlib import Path

db_path = Path(__file__).resolve().parent.parent / "sql_app.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(todo);")
columns = [col[1] for col in cursor.fetchall()]

cursor.execute("SELECT * FROM todo;")
rows = cursor.fetchall()

col_widths = {
    col: max(len(col), *(len(str(row[i])) for row in rows))
    for i, col in enumerate(columns)
}

header = " | ".join(f"{col:<{col_widths[col]}}" for col in columns)
separator = "-+-".join("-" * col_widths[col] for col in columns)

print(header)
print(separator)
for row in rows:
    print(" | ".join(f"{str(val):<{col_widths[columns[i]]}}" for i, val in enumerate(row)))

conn.close()