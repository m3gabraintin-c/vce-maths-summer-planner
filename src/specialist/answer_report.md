# Specialist answer check

Written by `python3 verify_answers.py` (in `src/specialist`). It recomputes answers with SymPy and changes no question.

1098 questions: **816 checked** (816 matched, 0 mismatched), 282 skipped.

| Skipped because | Questions |
|---|---|
| no machine-checkable form | 133 |
| multiple choice: worked value not readable | 60 |
| proof | 53 |
| answer in words | 29 |
| graph or diagram | 6 |
| no boxed answer | 1 |

| Check | Passed | Failed | Not confirmed |
|---|---|---|---|
| chk | 858 | 0 | 0 |
| rewrite | 60 | 0 | 0 |
| solve | 4 | 0 | 0 |
| mc | 146 | 0 | 0 |
| arith | 1196 | 0 | 0 |
| mma | 109 | 0 | 2 |

See the top of `verify_answers.py` for what each check does.

## Mismatches

None.
## Not confirmed by the Mathematica output

A boxed number in a CAS answer that doesn't appear among the numbers Mathematica printed for that question. Often fine (the number comes from a later hand step), but worth a glance.

| Question | Boxed answer | Number |
|---|---|---|
| Lesson 90 Q7 (`d90q7`) | `3\text{ of }\$1,\ 6\text{ of }\$2,\ 3\text{ of }\$5` | 2 |
| Lesson 90 Q7 (`d90q7`) | `3\text{ of }\$1,\ 6\text{ of }\$2,\ 3\text{ of }\$5` | 5 |
