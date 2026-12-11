import os
import time
from openai import OpenAI, APIStatusError

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1",
)
MODEL = "openai/gpt-oss-120b"

def call_with_retry(prompt: str, tries: int = 4) -> str:
    for attempt in range(tries):
        try:
            resp = client.chat.completions.create(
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
Return only the SQL. No markdown, no explanation.
Select only the columns the question asks for. Do not add IDs or extra columns.

Question: {question}
"""
    if error:
        prompt += f"\nYour previous query failed with this error:\n{error}\nFix the query."
    text = call_with_retry(prompt)
    sql = text.strip()
    return sql.replace("```sql", "").replace("```", "").strip()