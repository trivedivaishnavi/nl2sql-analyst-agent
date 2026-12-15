\# NL2SQL Analyst Agent: Progress Log



\## Start a session

cd C:\\Users\\Vaishnavi\\nl2sql-analyst-agent

venv\\Scripts\\activate.bat

set GROQ\_API\_KEY=gsk\_poqNNo6GcYljbomv3dTcWGdyb3FYvd4zxSNa625dGkCZ0KtTzCIF

python -c "import llm; print('OK')"



\## Status

\- Steps 1 to 6: Done, committed

\- Week 1: Complete. Pushed to GitHub.

\- Week 2 Day 1: Few-shot examples. Done. 38/44 strict (86.4%), 44/44 tolerant.

\- Week 2 Day 2: sqlglot AST validation. Done. 10 tests passing.

\- Week 2 Day 3: Retry on vs off. Done. Off gives 38/44 strict, 43/44 tolerant.

\- Week 2 Day 4: Clear error when API key is missing. Done.

\- Week 2 Day 5: Order-sensitive comparison. Rule changed from "ORDER BY" to "LIMIT"

&#x20; because ORDER BY is often for display only. Order only matters for ranking questions.

&#x20; Result: 38/44 strict (86.4%), 43/44 tolerant (97.7%).



\## Eval numbers

| Run | Questions | Strict | Tolerant | Notes |

|---|---|---|---|---|

| Clean run, no few-shot | 44 | 37/44 (84.1%) | 44/44 (100%) | Week 1 final |

| Few-shot prompt | 44 | 38/44 (86.4%) | 44/44 (100%) | Week 2 Day 1 |

| Few-shot, retry off | 44 | 38/44 (86.4%) | 43/44 (97.7%) | Week 2 Day 3 |

| Clean run, final gold (LIMIT ordering rule) | 44 | 40/44 (90.9%) | 44/44 (100%) | Current best. Pilot set, one run. |



Use for resume: the few-shot run (86.4% strict, 100% tolerant), with the note that it is one run.



\## Known issues

\- Strict misses are mostly extra or missing columns. Values are correct.

\- Groq key was shared in chat earlier. Revoked and replaced.



\## Session log

\- A: Groq setup, resumable eval.

\- B: Row-limit fix, column-selection rule, float fix.

\- C: 12 harder questions, clean 44-question run.

\- D: Week 1 complete, pushed to GitHub.

\- E: Week 2 Days 1 to 4 done.

