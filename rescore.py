import json
from runner import run_sql
from eval import same_result, fmt

DB = "tpch.duckdb"

def row_match(er, gr):
    return all(v in gr for v in er) or all(v in er for v in gr)

def tolerant_match(got, expected, ordered=False):
    if got is None or expected is None:
        return False
    if len(got) != len(expected):
        return False
    gen_rows = [tuple(fmt(v) for v in r) for r in got.itertuples(index=False)]
    exp_rows = [tuple(fmt(v) for v in r) for r in expected.itertuples(index=False)]
    if ordered:
        return all(row_match(er, gr) for er, gr in zip(exp_rows, gen_rows))
    used = [False] * len(gen_rows)
    for er in exp_rows:
        found = False
        for i, gr in enumerate(gen_rows):
            if not used[i] and row_match(er, gr):
                used[i] = True
                found = True
                break
        if not found:
            return False
    return True

gold = {g["question"]: g["sql"] for g in json.load(open("gold.json", encoding="utf-8"))}
records = [json.loads(line) for line in open("eval_progress.jsonl", encoding="utf-8")]

strict_pass = 0
tolerant_pass = 0
for r in records:
    ordered = "LIMIT" in gold[r["question"]].upper()
    expected = run_sql(DB, gold[r["question"]], limit=False)
    try:
        got = run_sql(DB, r["sql"], limit=False) if r["sql"] else None
    except Exception:
        got = None
    s = same_result(got, expected, ordered=ordered)
    t = tolerant_match(got, expected, ordered=ordered)
    strict_pass += s
    tolerant_pass += t
    print(f"strict={'PASS' if s else 'FAIL'}  tolerant={'PASS' if t else 'FAIL'}  {r['question']}")

n = len(records)
print(f"\nStrict accuracy:   {strict_pass}/{n} = {strict_pass/n:.1%}")
print(f"Tolerant accuracy: {tolerant_pass}/{n} = {tolerant_pass/n:.1%}")