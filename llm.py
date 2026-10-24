import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-flash-latest"  # AI Studio mein current model ka naam check karo

def generate_sql(question: str, schema: str, error: str | None = None) -> str:
    prompt = f"""You are an expert in DuckDB SQL.
Use ONLY this schema:
{schema}

Write one SELECT query that answers the question.
Return only the SQL. No markdown, no explanation.

Question: {question}
"""
    if error:
        prompt += f"\nYour previous query failed with this error:\n{error}\nFix the query."
    resp = client.models.generate_content(model=MODEL, contents=prompt)
    sql = resp.text.strip()
    return sql.replace("```sql", "").replace("```", "").strip()