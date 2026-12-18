# Tasks reserved for freecode (round 2)

**Claude: don't work on anything in this file.** These tasks are set aside for another AI (freecode). Don't pick them up in nightly runs, tracker prompts or any other work, and don't edit this file unless Tian asks. When freecode's work comes back, Claude reviews it and adds it to the projects as pull requests on Tian's word.

Round 1 (HX-01 to HX-12, PL-01 to PL-03, ST-01 to ST-04) is finished: its work was reviewed on 18 Dec 2026 and added to the projects. Don't redo any of it. Round 2 task IDs carry on from where round 1 stopped.

The full list for all three projects is `TASKS.md` in `m3gabraintin-c/main`.

**Handing work back.** Put each task's files in `m3gabraintin-c/main` under `work/<task ID>/`, mirroring the target repo's paths (for example `work/HX-13/content/glossary/methods.json`). A branch of `main` or a zip uploaded to `main` both work. Add `work/<task ID>/NOTE.md` with: what you did, the commands you ran with their last lines of output, and anything you skipped or weren't sure of, with the reason.

**Ground rules for every task**

- Write everything yourself. Don't copy text from textbooks, past exams or websites, and never claim a question is an official VCAA or exam-board question.
- Australian English (except GCSE Biology, which uses UK English). Plain words.
- Work from the latest default branch of the target repo. Clone it read-only: `git clone https://github.com/m3gabraintin-c/<repo>`. If a repo is private and you can't clone it, say so and stop that task.
- Keep each change to the files the task names. Don't reformat other files.
- Run the commands listed for the task and put their last lines of output in your NOTE.md.
- If something in a task doesn't match what you find in the repo, stop that task and describe what you found rather than guessing.
- Partial work is fine. Hand back what you finished and list what's left; don't pad to hit a number.

---

## Maths holiday planner (repo `m3gabraintin-c/vce-maths-summer-planner`)

A static self-study site built from sources in `src/`. Read `CLAUDE.md` in the repo first; it wins over this file. These tasks only add answer checks (`chk`) to questions that already exist. They don't change any question, answer, lesson or id.

**Setup and checks:**

```
pip install sympy antlr4-python3-runtime==4.11
npm install --no-save katex@0.16.11      # optional
bash tests/check.sh
```

**Conventions:**

- Never hand-edit generated files (`index.html`, `methods.html`, `specialist.html`, `specialist34.html`, `sw.js`, every `data.js`, `testprep.js`, `drills.js` and `rules.js`, and the `*_report.md` files). Rebuild with `bash tests/check.sh` and hand back what it rewrites along with your source change.
- If a check you write disagrees with the question's worked answer, don't change the answer. Leave the check out and list the question in NOTE.md with both values.
- If a question can't be checked by machine (an answer in words, a sketch, a proof, a "show that"), leave it unchecked and list its id in NOTE.md with a few words on why.

### PL-04 to PL-12: Answer checks for Methods lessons 1 to 63

548 Methods questions have no `chk`; their ids are listed in `src/methods/unchecked.txt`. These lessons keep their checks in Mathematica syntax, which `src/methods/sympy_check.py` translates and runs with SymPy.

- **Where:** add the `chk` to the question in its `src/methods/d0*.js` file only. `src/methods/data.js` doesn't carry checks, so leave it alone.
- **Format:** copy the questions that already have one, for example `d33q1` in `d01.js`: `chk:["lhs","rhs"]` for one check, or `chk:[["lhs","rhs"],["lhs","rhs"]]` for several (one per part is ideal). Use only the functions `sympy_check.py` handles (`D`, `Integrate`, `Solve`, `Limit`, `Sum`, `CDF`/`PDF`/`InverseCDF` of `NormalDistribution` and `BinomialDistribution`, `MaxValue`, plain arithmetic). No patterns or pure functions (`_`, `/;`, `&`, `#`).
- **Then:** delete each checked id's line from `src/methods/unchecked.txt`. Run `python3 src/methods/sympy_check.py` (every new check must pass, and it rewrites `src/methods/chk_report.md`) and `bash tests/check.sh`.
- **Done when:** every question in your file either has a passing `chk` or is listed in NOTE.md, `unchecked.txt` has no checked ids left, and both commands pass.

| ID | File | Lessons | Unchecked questions |
|---|---|---|---|
| PL-04 | `src/methods/d05.js` | 1 to 7 | 66 |
| PL-05 | `src/methods/d06.js` | 8 to 14 | 65 |
| PL-06 | `src/methods/d07.js` | 15 to 21 | 55 |
| PL-07 | `src/methods/d03.js` | 47 to 49 and 22 to 25 | 65 |
| PL-08 | `src/methods/d04.js` | 26 to 32 | 59 |
| PL-09 | `src/methods/d01.js` | 33 to 39 | 51 |
| PL-10 | `src/methods/d02.js` | 40 to 46 | 65 |
| PL-11 | `src/methods/d08.js` | 50 to 56 | 63 |
| PL-12 | `src/methods/d09.js` | 57 to 63 | 59 |

Hand each back separately, because they all edit `unchecked.txt`.

### PL-13: Answer checks for Specialist extra lessons

42 questions in `src/specialist/extra.py` (Specialist Units 1 and 2, lessons 64 on) have no `chk` and aren't proofs: `d64q10 d68q11 d69q7 d69q9 d70q1 d70q9 d72q9 d73q2 d73q3 d73q10 d74q7 d74q9 d77q2 d77q6 d77q7 d77q10 d79q2 d79q10 d80q11 d81q11 d82q11 d83q1 d83q9 d85q3 d85q9 d86q11 d86q12 d88q2 d88q3 d90q9 d90q10 d90q11 d91q2 d91q3 d91q5 d91q11 d92q7 d93q10 d95q2 d95q10 d96q11 d97q2`.

- **Format:** `chk=[(expr, expected)]` in SymPy syntax, as in the questions around them. `x y a b c h k n r t u v` are positive symbols and `m` is real; write `Integer(3)/4` or `Rational(3,4)`, not `3/4`.
- **Done when:** each of the 42 has a passing `chk` or is listed in NOTE.md, and `bash tests/check.sh` passes (the build stops on a failing check).

### PL-14: Make the last 8 Methods checks run in SymPy

`src/methods/chk_report.md` lists 8 checks SymPy can't run because they use Mathematica patterns or pure functions (days 1, 6, 10 and 34). Rewrite each into an equivalent form that `sympy_check.py` can run and that's still valid Mathematica (for example, count the outcomes with `Sum` over both dice instead of `Count[Tuples[...]]`), in the `d0*.js` files.

- **Done when:** `python3 src/methods/sympy_check.py` reports 297 of 297 run and passed (or says which ones still can't run and why), and `bash tests/check.sh` passes.
