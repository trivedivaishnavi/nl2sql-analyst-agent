import duckdb

con = duckdb.connect("tpch.duckdb")
con.execute("INSTALL tpch; LOAD tpch;")
con.execute("CALL dbgen(sf = 0.1);")

for (table,) in con.execute("SHOW TABLES").fetchall():
    count = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table}: {count} rows")

con.close()