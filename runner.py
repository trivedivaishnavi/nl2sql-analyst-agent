import duckdb
from safety import validate_sql
from llm import generate_sql

def run_sql(db_path: str, sql: str, limit: bool = True):
    sql = validate_sql(sql)
    con = duckdb.connect(db_path, read_only=True)
    try:
        if limit:
            return con.execute(f"SELECT * FROM ({sql}) LIMIT 1000").df()
        return con.execute(sql).df()
    finally:
        con.close()

def answer(db_path: str, question: str, schema: str, max_tries: int = 2, limit: bool = True) -> dict:
    error, sql = None, ""
    for _ in range(max_tries):
        sql = generate_sql(question, schema, error)
        try:
            df = run_sql(db_path, sql, limit=limit)
            return {"sql": sql, "df": df, "error": None}
        except Exception as e:
            error = str(e)
    return {"sql": sql, "df": None, "error": error}