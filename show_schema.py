import duckdb

con = duckdb.connect("tpch.duckdb", read_only=True)
for (table,) in con.execute("SHOW TABLES").fetchall():
    print(f"\n## {table}")
    for row in con.execute(f"DESCRIBE {table}").fetchall():
        print(f"  {row[0]}  {row[1]}")
con.close()