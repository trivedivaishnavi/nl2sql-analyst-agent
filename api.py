import time
from fastapi import FastAPI
from pydantic import BaseModel
from runner import answer
from schema import get_schema
from history import init_db, log_query

DB = "tpch.duckdb"
app = FastAPI(title="NL2SQL Analyst Agent")
SCHEMA = get_schema(DB)
init_db()

class Question(BaseModel):
    question: str

class Answer(BaseModel):
    sql: str
    rows: list[dict] | None
    error: str | None

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/schema")
def schema():
    return {"schema": SCHEMA}

@app.post("/ask", response_model=Answer)
def ask(q: Question):
    start = time.time()
    result = answer(DB, q.question, SCHEMA)
    latency_ms = int((time.time() - start) * 1000)
    rows = result["df"].to_dict(orient="records") if result["df"] is not None else None
    log_query(q.question, result["sql"], result["error"] is None, result["error"], latency_ms)
    return Answer(sql=result["sql"], rows=rows, error=result["error"])