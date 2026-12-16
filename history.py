import sqlite3
import time
from pathlib import Path

DB_PATH = Path("query_log.db")

def init_db():
    con = sqlite3.connect(DB_PATH)
    con.execute("""
        CREATE TABLE IF NOT EXISTS query_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            sql TEXT,
            ok INTEGER NOT NULL,
            error TEXT,
            latency_ms INTEGER,
            created_at REAL NOT NULL
        )
    """)
    con.commit()
    con.close()

def log_query(question: str, sql: str, ok: bool, error: str | None, latency_ms: int):
    con = sqlite3.connect(DB_PATH)
    con.execute(
        "INSERT INTO query_log (question, sql, ok, error, latency_ms, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (question, sql, int(ok), error, latency_ms, time.time()),
    )
    con.commit()
    con.close()

def recent_queries(limit: int = 10):
    con = sqlite3.connect(DB_PATH)
    rows = con.execute(
        "SELECT question, sql, ok, latency_ms FROM query_log ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    con.close()
    return rows