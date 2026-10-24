import duckdb

def get_schema(db_path: str) -> str:
    con = duckdb.connect(db_path, read_only=True)
    lines = []
    for (table,) in con.execute("SHOW TABLES").fetchall():
        cols = con.execute(f"DESCRIBE {table}").fetchall()
        col_str = ", ".join(f"{c[0]} {c[1]}" for c in cols)
        lines.append(f"{table}({col_str})")
    con.close()
    notes = open("schema_notes.md", encoding="utf-8").read()
    return "\n".join(lines) + "\n\nNotes:\n" + notes