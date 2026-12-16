import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(page_title="NL2SQL Analyst Agent", page_icon="🧮")
from history import recent_queries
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
        try:
            resp = requests.post(API_URL, json={"question": question}, timeout=120)
            resp.raise_for_status()
            data = resp.json()
        except requests.RequestException as e:
            st.error(f"Could not reach the API. Make sure the FastAPI server is running. ({e})")
            st.stop()

    st.subheader("Generated SQL")
    st.code(data["sql"], language="sql")

    if data["error"]:
        st.error(data["error"])
    else:
        st.subheader("Result")
        st.dataframe(data["rows"])
with st.sidebar:
    st.header("Recent queries")
    for q, sql, ok, ms in recent_queries(10):
        st.write(("OK" if ok else "ERR") + f" ({ms} ms): {q}")