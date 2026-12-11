import sqlglot
from sqlglot import exp

def validate_sql(sql: str) -> str:
    cleaned = sql.strip().rstrip(";")
    if not cleaned:
        raise ValueError("Empty query")
    try:
        statements = sqlglot.parse(cleaned, read="duckdb")
    except sqlglot.errors.ParseError as e:
        raise ValueError(f"SQL parse error: {e}")
    if len(statements) != 1:
        raise ValueError("Ek se zyada statements allowed nahi hain")
    tree = statements[0]
    if not isinstance(tree, (exp.Select, exp.Union, exp.Subquery)):
        raise ValueError("Sirf SELECT queries allowed hain")
    for node in tree.walk():
        if isinstance(node, (exp.Insert, exp.Update, exp.Delete, exp.Drop,
                             exp.Create, exp.Alter, exp.Copy, exp.Attach,
                             exp.Pragma, exp.Command)):
            raise ValueError("Query mein forbidden operation hai")
    return cleaned