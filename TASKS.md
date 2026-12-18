# Tasks reserved for freecode

**Claude: don't work on anything in this file.** These tasks are set aside for another AI (freecode). Don't pick them up in nightly runs, tracker prompts or any other work, and don't edit this file unless Tian asks. When freecode's work comes back, Claude adds it here as pull requests on Tian's word.

The full list for all three projects is `TASKS.md` in `m3gabraintin-c/main`. freecode hands work back on its own branch in that repo, one folder per task ID (for example `work/HX-01/...`), mirroring this repo's paths.

**Ground rules for every task**

- Write everything yourself. Don't copy text from textbooks, past exams or websites, and never claim a question is an official VCAA or exam-board question.
- Australian English (except GCSE Biology, which uses UK English). Plain words.
- Work from the latest default branch of the target repo. Clone it read-only: `git clone https://github.com/m3gabraintin-c/<repo>`. If a repo is private and you can't clone it, say so and stop that task.
- Keep each change to the files the task names. Don't reformat other files.
- Run the commands listed for the task and include their last lines of output in your hand-back note.
- If something in a task doesn't match what you find in the repo, stop and describe what you found rather than guessing.

---

## Maths holiday planner (repo `m3gabraintin-c/vce-maths-summer-planner`)

A generator that builds `index.html`, `methods.html` and `specialist.html` from sources in `src/`. **Start these only once the repo's `tests/check.sh` exists on the default branch**; if it doesn't yet, stop and say so.

**Setup and checks:**

```
pip install sympy antlr4-python3-runtime==4.11
npm install --no-save katex@0.16.11
bash tests/check.sh
```

**Conventions** (read `CLAUDE.md` in the repo; it wins over this file):

- Never hand-edit `index.html`, `methods.html`, `specialist.html` or other generated files. Edit `src/`, then rebuild with `python3 src/build.py` and commit the rebuilt files with the source change.
- A question is a dict with `id, sec, kind (drill|worded|mc|proof|ext), tech (TF|CAS), q, s`, plus optional `parts`, `opts` (exactly 5 for `mc`), `min` and `chk`. `chk` is a list of `(expression, expected)` pairs in SymPy syntax that the build checks.
- Question ids are permanent and never reused. After adding any, run `python3 src/build.py && node tests/question-ids.mjs` and commit the updated files in `tests/question-ids/`.
- New lessons go at the **end** of their list. Never insert, reorder or renumber existing lessons, because saved progress depends on the order.
- Each lesson's question minutes must add to between 60 and 120.
- In maths use `\lt` and `\gt`, never a bare `<` or `>`.
- Don't add dates or pacing.

### PL-01: Specialist proof practice lessons

- **File:** `src/specialist/extra.py`, appending to `X` with `X.append(dict(ch=..., focus=..., qs=[...]))` like the lessons already there.
- **What:** 3 lessons of proof practice at Specialist Units 1 and 2 level: direct proof, contrapositive, contradiction, counterexamples and induction (divisibility, sums, inequalities). Questions use `kind="proof"`, a full model proof in `s`, and `chk` items wherever a step is checkable (for example a sum formula at several values of n).
- **Ids:** continue the existing pattern for new lessons; check `tests/question-ids/` for the highest used.
- **Done when:** `bash tests/check.sh` passes and the three lessons show at the end of the Specialist page.

### PL-02: Methods technology-free drill lessons

- **File:** `src/methods/testprep.py`, appending to `L` like the existing `L.append(dict(type="learn", ...))` and `type="review"` lessons.
- **What:** one drill lesson per Methods part already in the course (`meta.js` lists them), each 20 to 30 short technology-free questions (`tech="TF"`, mostly `kind="drill"`) with a worked solution and a `chk` on every question.
- **Done when:** `bash tests/check.sh` passes, every new question has `chk`, and the id registry is updated.

### PL-03: Add answer checks to Specialist extra questions that lack one

- **File:** `src/specialist/extra.py` only.
- **What:** about 56 of its 460 questions have no `chk`. Add a `chk` list to each one whose answer can be checked with SymPy. Leave proofs and wording-only answers alone and list them in your hand-back note. Don't change any question's text, id, order or solution; if you find a wrong answer, don't fix it, list it.
- **Done when:** `bash tests/check.sh` passes and your note lists the questions you skipped and any wrong answers you found.
