import re

FORBIDDEN = re.compile(
    r"\b(insert|update|delete|drop|alter|create|attach|copy|pragma|install|load|call)\b",
    re.IGNORECASE,
)

def validate_sql(sql: str) -> str:
    cleaned = sql.strip().rstrip(";")
    if ";" in cleaned:
        raise ValueError("Ek se zyada statements allowed nahi hain")
    if not cleaned.lower().startswith(("select", "with")):
        raise ValueError("Sirf SELECT queries allowed hain")
    if FORBIDDEN.search(cleaned):
        raise ValueError("Query mein forbidden keyword hai")
    return cleaned