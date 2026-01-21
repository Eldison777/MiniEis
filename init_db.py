import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "sms.db"
SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"
SEED_PATH = BASE_DIR / "database" / "seed.sql"

def run_sql_file(conn, path: Path):
    with path.open("r", encoding="utf-8") as f:
        conn.executescript(f.read())

def main():
    # Always recreate the database to avoid old schema conflicts
    if DB_PATH.exists():
        DB_PATH.unlink()

    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")

    run_sql_file(conn, SCHEMA_PATH)
    run_sql_file(conn, SEED_PATH)

    conn.commit()
    conn.close()
    print("Database created:", DB_PATH)

if __name__ == "__main__":
    main()
