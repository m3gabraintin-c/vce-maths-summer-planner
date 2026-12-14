# Specialist answer check

Written by `python3 verify_answers.py` (in `src/specialist`). It recomputes answers with SymPy and changes no question.

1043 questions: **654 checked** (654 matched, 0 mismatched), 389 skipped.

| Skipped because | Questions |
|---|---|
| no machine-checkable form | 179 |
| multiple choice: worked value not readable | 109 |
| proof | 52 |
| answer in words | 36 |
| graph or diagram | 8 |
| no boxed answer | 5 |

| Check | Passed | Failed | Not confirmed |
|---|---|---|---|
| chk | 706 | 0 | 0 |
| rewrite | 44 | 0 | 0 |
| solve | 2 | 0 | 0 |
| mc | 99 | 0 | 0 |
| arith | 717 | 0 | 0 |
| mma | 62 | 0 | 0 |

See the top of `verify_answers.py` for what each check does.

## Mismatches

None.
## Not confirmed by the Mathematica output

A boxed number in a CAS answer that doesn't appear among the numbers Mathematica printed for that question. Often fine (the number comes from a later hand step), but worth a glance.

None.
