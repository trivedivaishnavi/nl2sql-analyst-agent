import os
import subprocess
import time

import streamlit as st

from history import init_db, log_query, recent_queries
from runner import answer
from schema import get_schema

DB = "tpch.duckdb"

# The database file is not in the repo, so build it on first start.
import duckdb

if not os.path.exists(DB):
    con = duckdb.connect(DB)
    con.execute("INSTALL tpch; LOAD tpch;")
    con.execute("CALL dbgen(sf = 0.1);")
    con.close()
init_db()
SCHEMA = get_schema(DB)

st.set_page_config(page_title="NL2SQL Analyst Agent", page_icon="🧮")
st.title("NL2SQL Analyst Agent")
st.caption("Ask questions about the TPC-H database in plain English.")

EXAMPLES = [
    "How many customers are there?",
    "What is the total order total price per nation for customers in EUROPE, using orders.o_totalprice?",
    "Which brands have an average retail price above 1410?",
    "How many orders were placed in each quarter of 1996?",
]

st.write("Sample questions:")
cols = st.columns(2)
for i, ex in enumerate(EXAMPLES):
    if cols[i % 2].button(ex, key=f"ex{i}"):
        st.session_state["question"] = ex

question = st.text_input(
    "Your question",
    value=st.session_state.get("question", ""),
    placeholder="Which region has the highest total order value?",
)

if st.button("Ask") and question.strip():
    with st.spinner("Generating SQL..."):
        start = time.time()
        result = answer(DB, question, SCHEMA)
        latency_ms = int((time.time() - start) * 1000)
        log_query(question, result["sql"], result["error"] is None, result["error"], latency_ms)

    st.subheader("Generated SQL")
    st.code(result["sql"], language="sql")

    if result["error"]:
        st.error(result["error"])
    else:
        st.subheader("Result")
        st.dataframe(result["df"])

with st.sidebar:
    st.header("Recent queries")
    for q, sql, ok, ms in recent_queries(10):
        st.write(("OK" if ok else "ERR") + f" ({ms} ms): {q}")