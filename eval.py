import json
import os
import time
from runner import answer, run_sql
from schema import get_schema

DB = "tpch.duckdb"
DELAY = 15
PROGRESS = "eval_progress.jsonl"
MAX_TRIES = int(os.environ.get("MAX_TRIES", "2"))

def fmt(v):
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    if isinstance(v, float):
        return f"{v:.2f}"
    return str(v)

def normalize(df):
    df = df.copy()
    df.columns = range(len(df.columns))
    df = df.map(fmt)
    return df.sort_values(by=list(df.columns)).reset_index(drop=True)

def normalize_keep_order(df):
    df = df.copy()
    df.columns = range(len(df.columns))
    return df.map(fmt).reset_index(drop=True)

def same_result(a, b, ordered: bool = False) -> bool:
    if a is None or b is None:
        return False
    if a.shape != b.shape:
        return False
    if ordered:
        return normalize_keep_order(a).equals(normalize_keep_order(b))
    return normalize(a).equals(normalize(b))

def load_progress():
    done = {}
    if os.path.exists(PROGRESS):
        with open(PROGRESS, encoding="utf-8") as f:
            for line in f:
                rec = json.loads(line)
                done[rec["question"]] = rec
    return done

if __name__ == "__main__":
    schema = get_schema(DB)
    gold = json.load(open("gold.json", encoding="utf-8"))
    done = load_progress()

    for i, item in enumerate(gold, 1):
        if item["question"] in done:
            print(f"{i:2d} (saved) {'PASS' if done[item['question']]['ok'] else 'FAIL'} - {item['question']}")
            continue
        try:
            expected = run_sql(DB, item["sql"], limit=False)
            result = answer(DB, item["question"], schema, max_tries=MAX_TRIES, limit=False)
            ordered = "LIMIT" in item["sql"].upper()
            ok = same_result(result["df"], expected, ordered=ordered)
        except Exception as e:
            result = {"sql": "", "df": None, "error": str(e)}
            ok = False
        rec = {"question": item["question"], "ok": bool(ok),
               "sql": result["sql"], "error": result["error"]}
        with open(PROGRESS, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        print(f"{i:2d} {'PASS' if ok else 'FAIL'} - {item['question']}")
        time.sleep(DELAY)

    done = load_progress()
    passed = sum(1 for r in done.values() if r["ok"])
    total = len(gold)
    print(f"\nExecution accuracy: {passed}/{total} = {passed / total:.1%}")

    with open("eval_failures.txt", "w", encoding="utf-8") as f:
        for r in done.values():
            if not r["ok"]:
                f.write(f"Q: {r['question']}\nSQL: {r['sql']}\nERROR: {r['error']}\n\n")
    print("Failures saved in eval_failures.txt")