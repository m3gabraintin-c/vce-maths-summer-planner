# Specialist answer check

Written by `python3 verify_answers.py` (in `src/specialist`). It recomputes answers with SymPy and changes no question.

1083 questions: **694 checked** (693 matched, 1 mismatched), 389 skipped.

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
| chk | 794 | 0 | 0 |
| rewrite | 60 | 0 | 0 |
| solve | 4 | 0 | 0 |
| mc | 102 | 0 | 0 |
| arith | 732 | 1 | 0 |
| mma | 62 | 0 | 0 |

See the top of `verify_answers.py` for what each check does.

## Mismatches

### Lesson 71 Q12 (`d71q12`, Mixed, mc)

> How many even four-digit numbers can be made from the digits 1, 2, 3, 4, 5 with no digit repeated?

| Check | What was checked | Site's answer | Recomputed |
|---|---|---|---|
| arith | `4\times3\times2 = 48` | `48` | `24` |

## Not confirmed by the Mathematica output

A boxed number in a CAS answer that doesn't appear among the numbers Mathematica printed for that question. Often fine (the number comes from a later hand step), but worth a glance.

None.
