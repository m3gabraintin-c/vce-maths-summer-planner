# Specialist answer check

Written by `python3 verify_answers.py` (in `src/specialist`). It recomputes answers with SymPy and changes no question.

1098 questions: **738 checked** (738 matched, 0 mismatched), 360 skipped.

| Skipped because | Questions |
|---|---|
| no machine-checkable form | 167 |
| multiple choice: worked value not readable | 97 |
| proof | 54 |
| answer in words | 33 |
| graph or diagram | 8 |
| no boxed answer | 1 |

| Check | Passed | Failed | Not confirmed |
|---|---|---|---|
| chk | 858 | 0 | 0 |
| rewrite | 60 | 0 | 0 |
| solve | 4 | 0 | 0 |
| mc | 102 | 0 | 0 |
| arith | 737 | 0 | 0 |
| mma | 62 | 0 | 0 |

See the top of `verify_answers.py` for what each check does.

## Mismatches

None.
## Not confirmed by the Mathematica output

A boxed number in a CAS answer that doesn't appear among the numbers Mathematica printed for that question. Often fine (the number comes from a later hand step), but worth a glance.

None.
