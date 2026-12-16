import os
import time
from openai import OpenAI, APIStatusError

_client = None

def get_client() -> OpenAI:
    global _client
    if _client is None:
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError(
                "GROQ_API_KEY is not set. Run: set GROQ_API_KEY=your_key in this window."
            )
        _client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
    return _client
MODEL = "openai/gpt-oss-120b"

def call_with_retry(prompt: str, tries: int = 4) -> str:
    for attempt in range(tries):
        try:
            resp = get_client().chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
            )
            return resp.choices[0].message.content
        except APIStatusError:
            if attempt == tries - 1:
                raise
            time.sleep(10 * (attempt + 1))
    raise RuntimeError("retry loop khatam")

def generate_sql(question: str, schema: str, error: str | None = None) -> str:
    prompt = f"""You are an expert in DuckDB SQL.
Use ONLY this schema:
{schema}

Write one SELECT query that answers the question.
Select only the columns the question asks for. Do not add IDs or extra columns.
Return only the SQL. No markdown, no explanation.

Examples:
Q: How many nations are in each region?
SQL: SELECT r.r_name, COUNT(*) AS nations FROM nation n JOIN region r ON n.n_regionkey = r.r_regionkey GROUP BY r.r_name

Q: Which suppliers have an account balance above 9000? Return the supplier name.
SQL: SELECT s_name FROM supplier WHERE s_acctbal > 9000

Q: How many line items are there for each order status?
SQL: SELECT o.o_orderstatus, COUNT(*) AS items FROM lineitem l JOIN orders o ON l.l_orderkey = o.o_orderkey GROUP BY o.o_orderstatus

Question: {question}
"""
    if error:
        prompt += f"\nYour previous query failed with this error:\n{error}\nFix the query."
    text = call_with_retry(prompt)
    sql = text.strip()
    return sql.replace("```sql", "").replace("```", "").strip()