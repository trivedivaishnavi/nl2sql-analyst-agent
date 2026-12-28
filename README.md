\# NL2SQL Analyst Agent



> Ask questions about a relational database in plain English. The agent writes SQL with an LLM, validates it, runs it read-only, and self-corrects on execution errors.



\[!\[CI](https://github.com/trivedivaishnavi/nl2sql-analyst-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/trivedivaishnavi/nl2sql-analyst-agent/actions/workflows/ci.yml)

\[!\[License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)



\*\*Live demo:\*\* https://nl2sql-analyst-agent.streamlit.app/



\---



\## Why this exists



Analysts ask the same kinds of data questions every day, and writing SQL for each one is slow. LLMs can write SQL, but an unchecked model can also run unsafe queries or return plausible-looking wrong answers. This project addresses both: it \*\*limits what can run\*\* and \*\*measures how often answers are right\*\*.



\## Architecture



```mermaid

flowchart LR

&#x20;   Q\[Question] --> S\[Schema context<br/>tables, columns, join notes]

&#x20;   S --> L\[LLM<br/>Groq, gpt-oss-120b]

&#x20;   L --> V{sqlglot validation<br/>one SELECT or WITH}

&#x20;   V -- rejected --> E\[Error to user]

&#x20;   V -- ok --> D\[(DuckDB<br/>read-only, max 1000 rows)]

&#x20;   D -- error --> R\[Retry with<br/>error message]

&#x20;   R --> L

&#x20;   D -- result --> O\[SQL + result table]

```



| Layer | Tool | Why |

|---|---|---|

| LLM | Groq API, `openai/gpt-oss-120b` | Fast, OpenAI-compatible, free tier |

| Validation | sqlglot (AST) | Parses the query and blocks non-SELECT statements |

| Database | DuckDB, TPC-H (sf 0.1) | Embedded analytics engine, standard benchmark schema |

| API | FastAPI | Typed endpoints, testable with `TestClient` |

| UI | Streamlit | Fast interactive front end |

| Quality | pytest, GitHub Actions | Tests run on every push |



\## Results



Evaluated on \*\*44 hand-labeled questions\*\* over TPC-H, covering single-table counts, multi-table joins, subqueries, `HAVING`, and date ranges. Each gold SQL was checked by running it against the database.



| Metric | Result |

|---|---|

| Strict execution accuracy (values and column shape must match) | \*\*40/44 (90.9%)\*\* |

| Tolerant execution accuracy (values match, extra helper columns allowed) | \*\*44/44 (100%)\*\* |



\*\*How to read these numbers\*\*

\- \*Strict\* is the headline. It requires the same columns and values as the gold answer.

\- \*Tolerant\* shows that the remaining strict misses are column-shape differences, such as an extra ID column, and not wrong values.

\- Ranking questions (`LIMIT`) also check row order. Other questions compare rows as a set.

\- This is one run on a pilot set. It measures this setup, not general NL2SQL performance.



Full evaluation history is in \[PROGRESS.md](PROGRESS.md).



\## Safety



\- \*\*Read-only connection:\*\* DuckDB is opened with `read\_only=True`, so the database file cannot be modified.

\- \*\*AST validation:\*\* `sqlglot` parses the query. Only a single `SELECT` or `WITH` statement is allowed. `INSERT`, `UPDATE`, `DELETE`, `DROP`, `CREATE`, `ATTACH`, `COPY`, and `PRAGMA` are rejected before execution.

\- \*\*Row cap:\*\* results are limited to 1000 rows in the app.



Tests cover these cases, including comments and multiple statements that try to hide a `DROP`.



\## Known limitations



\- \*\*Column shape:\*\* the model sometimes adds helper columns or omits a count that the question did not explicitly ask for.

\- \*\*Ambiguous wording:\*\* questions such as "total order value" can mean different columns. The gold set states the column explicitly for these.

\- \*\*One dataset:\*\* tested only on TPC-H, not on real business data.

\- \*\*No conversation memory:\*\* each question is independent.

\- \*\*Latency:\*\* dominated by the LLM call, typically 0.5 to 8 seconds.



\## Run it locally



```bash

python -m venv venv

venv\\Scripts\\activate.bat        # Windows

pip install -r requirements.txt

set GROQ\_API\_KEY=your\_key\_here   # never commit this

streamlit run app.py

```



Run the tests:



```bash

python -m pytest -v

```



The live LLM test runs only when `GROQ\_API\_KEY` is set, so CI passes without a key.



Run the evaluation:



```bash

python eval.py        # generates SQL and compares to gold

python rescore.py     # re-scores saved results, no LLM calls

```



\## Project structure



```

app.py          Streamlit UI

api.py          FastAPI endpoints (/ask, /schema, /health)

runner.py       validate -> execute -> retry loop

llm.py          Groq client, prompt with few-shot examples

safety.py       sqlglot-based SQL validation

schema.py       schema text for the prompt (tables + notes)

history.py      query log in SQLite

eval.py         evaluation over gold.json

rescore.py      re-scoring without LLM calls

make\_db.py      builds the TPC-H database

gold.json       44 labeled questions with gold SQL

tests/          pytest suite

```



\## Roadmap



\- Schema retrieval (embeddings) for databases with many tables

\- Larger, independently labeled evaluation set

\- Query explanations in plain English

\- Dataset swap to test generality (e-commerce or HR data)



\## License



MIT. See \[LICENSE](LICENSE).

