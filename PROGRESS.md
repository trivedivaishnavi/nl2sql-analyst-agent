\# NL2SQL Analyst Agent: Progress Log



\## Resume (every session)

cd C:\\Users\\Vaishnavi\\nl2sql-analyst-agent

venv\\Scripts\\activate.bat

set GROQ\_API\_KEY=gsk\_poqNNo6GcYljbomv3dTcWGdyb3FYvd4zxSNa625dGkCZ0KtTzCIF



python eval.py



\## Status

\- Step 1 to 6: Done, committed

\- Week 1: Complete



\## Eval numbers

| Run | Questions | Strict | Tolerant |

|---|---|---|---|

| Groq baseline | 29 | 82.8% | 96.6% |

| Float fix | 32 | 81.2% | 100% |

| Clean 44-question run (Week 1 final) | 44 | 84.1% | 100% |

| Few-shot prompt | 44 | 38/44 (86.4%) | 44/44 (100%) | One run, 3 examples not from gold set |

| Retry off (max\_tries=1), few-shot prompt | 44 | 38/44 (86.4%) | 43/44 (97.7%) | Retry adds 1 tolerant pass; failures are shape, not execution errors |



Resume ke liye use karo: clean 44-question run.



\## Known issues

\- Strict misses are mostly column shape (extra helper columns). Values are correct.

\- Groq key was shared in chat earlier. Revoked and replaced.



\## Next (Week 2)

1\. Few-shot examples in prompt, re-run eval.

2\. AST-based SQL validation with sqlglot, expand tests to 12.

3\. Measure retry impact (max\_tries 1 vs 2).

4\. Logging, clear error for missing API key.



\## Session log

\- A: Groq setup, resumable eval.

\- B: Row-limit bug fix, column-selection prompt, frozen 26/32 run.

\- C: 12 harder questions, clean 44-question run.

\- D: Week 1 complete, pushed to GitHub.

