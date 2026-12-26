# CLAUDE.md

A static self-study site for VCE Mathematical Methods Units 3&4 and Specialist Mathematics Units 1&2 and 3&4.
One student (Tian, Melbourne) uses it daily on GitHub Pages (`m3gabraintin-c.github.io`), and their
saved ticks live only in their browser. Losing or scrambling those ticks is the worst bug this repo can have.

## Before you commit

```bash
bash tests/check.sh
```

It rebuilds everything that can be rebuilt here, runs every SymPy answer check, runs the tests in `tests/`,
and fails if a committed output differs from a fresh build. First-time setup:

```bash
pip install sympy antlr4-python3-runtime==4.11
npm install --no-save katex@0.16.11     # optional: adds the KaTeX formula check
```

Playwright's Chromium is preinstalled in the Claude cloud container; elsewhere the page tests skip themselves.
`npm test` runs only the tests (about 2 seconds) against the committed `.html` files, so rebuild first.

Commit the rebuilt outputs with the source change. `index.html`, `methods.html`, `specialist.html`, `specialist34.html`,
`src/specialist/data.js`, `src/specialist34/data.js`, `src/methods/testprep.js`, `src/methods/drills.js`, `src/methods/rules.js`, `src/specialist/answer_report.md`, `src/methods/chk_report.md` and `sw.js` are all generated:
never edit them by hand.

## Layout

```
index.html, methods.html, specialist.html, specialist34.html   built pages (generated, committed, served by Pages)
src/build.py        wraps each subject's data in shell.html/home.html with style.css + common.js
src/run_mathics.py  runs Mathematica snippets without Wolfram (needs Mathics3) and adds their outputs
src/shell.html      subject page: lesson list, lesson view, practice sets, redo pile, print (all the page JS)
src/home.html       home page: progress for every subject
src/common.js       saved progress (localStorage), Methods day-order remap, Export/Import
src/style.css       shared styles (light grid-paper theme only)
src/sw.js           service worker template -> ../sw.js (offline; version = hash of the built pages)
src/specialist/     Python generator -> data.js
  plan.py             chapters, sections, the original 63-lesson skeleton
  week1-9.py          lessons 1-63 content
  extra.py            lessons 64+ (extra practice, test prep), each question can carry chk answer checks
  selfcheck.py        three quick self-check questions per learn lesson (field `sc`, not ticked or counted)
  rules.py            the Formulas page (DATA.rules): rules by topic, each tied to a textbook section
  answer_check.py     the chk evaluator shared by build.py and verify_answers.py
  verify_answers.py   recomputes every answer it can read; writes answer_report.md
  mma.py              Mathematica code for every CAS question -> mma_out.json (run_mma.py needs wolframscript; ../run_mathics.py doesn't)
src/specialist34/    Specialist 3&4 (Python generator -> data.js), all 58 lessons
  plan.py             chapters, sections, the 58-lesson plan (order is permanent)
  ch*.py              lesson content W[n]; build.py writes lessons 1..K with no gaps, so unwritten ones don't show
  selfcheck.py        three self-check questions per learn lesson (required)
  rules.py            Formulas page (DATA.rules) and Past exams page (DATA.exams, VCAA links only)
  mma.py              Mathematica code for every CAS question -> mma_out.json
  build.py            every question needs chk (proof questions may skip it; nochk=True for pure-logic or wording-only answers)
src/methods/        lessons 1-63: meta.js + d01-d09.js -> data.js (needs wolframscript to rebuild)
  sympy_check.py      runs lessons 1-63's Mathematica chk checks in SymPy (no Wolfram) -> chk_report.md
  testprep.py         lessons 64-68 (Part 11), SymPy-checked -> testprep.js, appended after data.js
  drills.py           lessons 69-78: a 10-question tech-free drill per Part 1-10 -> drills.js, appended after testprep.js
  rules.py            Methods Formulas page (DATA.rules) and Past exams page (DATA.exams, VCAA links only) -> rules.js
tests/              node --test suites, check.sh, question-id registry
```

Build order (check.sh does all of it): `cd src/specialist && python3 build.py`, then `python3 src/specialist34/build.py`, then
`python3 src/methods/testprep.py`, then `python3 src/methods/drills.py`, then `python3 src/methods/rules.py`, then `python3 src/build.py`, then `cd src/specialist && python3 verify_answers.py`.

## Saved progress: rules that protect Tian's ticks

- localStorage keys are `sm12-planner-v1` (Specialist 1&2) and `mm34-planner-v1` (Methods), shared with the old
  separate sites, and `sm34-planner-v1` (Specialist 3&4, added 18 Dec 2026). Never rename them.
- A save is `{done:{id:1}, wrong:{id:1}, redo:{id:1}}`; Methods saves also carry `v:2`. Since 14 Dec 2026 a save may
  also carry `rate:{lesson number: 1|2|3}` (lesson ratings); `clean()` adds the key only when a rating exists. Since 18 Dec 2026 also
  `notes:{lesson number: {t: text, at: ms}}`, kept only when non-empty. Import merges both; current values win.
- Ticks are keyed by each question's permanent `id` (`d{lesson}q{n}` from when it was written), not by
  position. Moving a question to another lesson keeps its id. A new question gets an id never used before.
- Every id ever used is listed in `tests/question-ids/{specialist,methods,specialist34}.txt`. After adding questions,
  run `python3 src/build.py && node tests/question-ids.mjs`. Deleting a question for good: add ` retired`
  after its id in that file. Never reuse a retired id: old ticks would attach to the new question.
- Methods saves from before 13 Dec 2026 used the old day order; `remapMethods` in common.js moves them once
  and marks `v:2`. Don't change that mapping. Specialist has no version flag and needs none.
- Append new lessons at the END (`X` in extra.py; Specialist 3&4 follows `P` in its plan.py, extras go after lesson 58; new Methods lessons go at the end of `L` in drills.py, the last file)
  so lesson numbers never shift. `testprep.js` throws unless 63 Methods lessons come before it, `drills.js` unless 68 do.
- Import merges into saved progress and never drops a tick; only the "Replace with the file instead" button
  overwrites. Keep it that way.
- `RESTORE` in common.js is a restore point of Tian's completed progress (since 18 Dec 2026). Each browser merges it
  once per `at` value (recorded under the `vce-maths-restored` key); it only adds ticks. To refresh it, paste in an
  Export file's two subjects and change `at`. Tests start with it marked as merged; pass `restore: true` to test it.
- Pages listen for `storage` events and reload the save, so a tab left open (even an older version) doesn't write
  over ticks made in another tab.
- Anything that changes how progress is stored needs old saves and old Export files to keep loading.
  The tests in `tests/progress.test.mjs` cover today's formats; add a case for any new one.

## Content conventions

- Questions are fresh VCAA-style, never copied from the textbook or past exams. Every answer is checked:
  `chk=[(expr, expected)]` in extra.py / testprep.py / drills.py runs through SymPy and a failure stops the build.
  In Specialist chk, `x y a b c h k n r t u v` are positive symbols and `m` is real (use `m` when solving for
  negative roots); write `Integer(3)/4` or `Rational(3,4)`, not `3/4`.
- Don't `\boxed` a partial-fraction form that still has unknowns: verify_answers flags it as a mismatch.
- A question dict: `id, sec, kind (drill|worded|mc|proof|ext), tech (TF|CAS), q, s`, optional `parts`,
  `opts` (exactly 5 for mc), `min`. Specialist build.py requires each lesson's minutes to land in 60-120, except
  timed tests (`timed=N`, question minutes must add up to N).
- Maths is KaTeX: `\(...\)` inline, `\[...\]` display. Write `\lt`/`\gt` inside maths, never a bare `<` or `>`
  (it would be read as an HTML tag; the Specialist generator converts them, testprep.py doesn't).
- Australian spelling (factorise, analyse). Plain, direct wording; no filler.
- Solutions follow VCAA's step-by-step layout (Tian, 23 Dec 2026): one step per line, no `\Rightarrow` chains; each part starts with
  `<p><b>a.</b></p>`; the rule or reason goes on the right as `&&\text{product rule}`; name the method first when there's a choice; "show that"
  answers end with "as required"; stationary points show how the nature was found; multiple choice shows working, then the boxed letter.
  Final answers stay in `\boxed{}`. Every question in all three subjects uses this layout.
- Normal and binomial answers show real Mathematica commands (Tian, 24 Dec 2026): `CDF` / `InverseCDF` (and `PDF`) with `NormalDistribution[μ, σ]` or
  `BinomialDistribution[n, p]`, never `normCdf`/`invNorm`/`binomCdf`. Wrap in `N[...]` when every number is exact. In formulas use `\texttt{...}`.
- Every CAS question's answer ends with a Mathematica block Tian can run to cross-check it (Tian, 26 Dec 2026), never TI-Nspire or ClassPad steps. Specialist: add
  the code to that subject's `mma.py`, run `python3 src/run_mathics.py specialist` (or `specialist34`), then compare each output with the answer; the build stops
  if a CAS question has none. Methods 1-63: `+MM(...)` in `d0*.js`, and the block with outputs (`run_mathics.py - < code.txt`) in data.js.
  Mathics isn't Mathematica: `FindRoot` can land on a different root, so start it close to the answer.
- Methods lessons 1-63 keep their checks in Mathematica (`chk:[lhs, rhs]`). `src/methods/sympy_check.py` translates and runs them
  without Wolfram (289 of 297; the rest are listed in chk_report.md). A new `chk` there must pass it, so stick to the functions it
  handles (D, Integrate, Solve, Limit, Sum, CDF/PDF/InverseCDF of Normal/Binomial, MaxValue, ...).
- 548 of the 725 questions in Methods lessons 1-63 have no `chk` yet; they're listed in `src/methods/unchecked.txt`.
  `tests/methods-build.test.mjs` fails if a question has neither, or if a listed one gains a `chk` (then delete its line).
- Methods lessons 1-63 can't be rebuilt without wolframscript. To fix their content, edit BOTH the
  `d0*.js` source and `src/methods/data.js`; a test fails if their questions drift apart.

## Token savers

**caveman** (`.claude/skills/caveman/`, v5.1.0) is on by default: follow that skill's rules for chat replies, from the first
one, until Tian says "normal mode". It never applies to anything saved: lesson text, solutions, code, comments, commits, PRs
and docs keep the conventions above. Only the skill file is here, not caveman's CLI, which sends usage stats.

**rtk** shortens the output of commands like `git log`, `git diff`, `ls` and `grep`, through a hook in `.claude/settings.json`.
Without rtk installed the hook does nothing: work normally. Its usage stats are off by default, and `RTK_TELEMETRY_DISABLED` keeps them off.

- Install: `curl -fsSL https://raw.githubusercontent.com/rtk-ai/rtk/v0.52.0/install.sh | RTK_VERSION=v0.52.0 sh`.
  Don't run `rtk init`: the hook is already set up, and it would add a second one.
- The hook leaves test commands alone. With rtk installed, `rtk test npm test` and `rtk test bash tests/check.sh` print only the
  last lines and keep the exit code. On a failure, run the `rtk recall ...` command it prints to see which test failed.
- For a command's exact output (a full patch, say), use `rtk proxy <command>`.

## Working in this repo

- Tian wants no fixed day order: topics in any order, finish the course fast. Don't add dates or pacing.
- Work on a branch and open a PR. PRs for steps of Tian's prompt tracker merge once their checks pass
  (Tian's rule since 14 Dec 2026); any other PR waits for Tian to merge it.
- Parallel PRs usually conflict on README.md and the built `.html` files: merge main, keep both README
  lines, then rebuild instead of hand-merging the `.html`.
- Offline: pages are network-first with a cache fallback; KaTeX and Google Fonts are cache-first. A new build
  changes sw.js's version, and open pages offer a Reload rather than switching mid-question.
- The cloud container can't reach `*.github.io` or `cdn.jsdelivr.net`; the page tests serve the files
  locally and run without KaTeX.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

If the `graphify` command isn't installed, skip these rules and work normally with grep and file reads; the hooks in `.claude/settings.json` do nothing then either. To install it: `uv tool install graphifyy==0.9.132`.

Rules:
- When graphify-out/graph.json exists, use the graph before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. For a precise structural lookup, run a terse `file:line` command — `graphify def NAME`, `graphify callers NAME` / `graphify callees NAME` (add `--depth 3` for callers of callers), `graphify chain FROM TO`, `graphify importers FILE`, `graphify tests NAME`, or `graphify outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. Use `graphify query "<question>"` for a broad question about how a feature spans files. Read raw files only for the lines these commands point to. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.

## How to work

Habits Tian wants from every session in this repo.

- Before you start, tell Tian in a sentence or two what you plan to do. While you work, give a short update alongside your next tool call whenever you start a major new part of the work, change your plan, or launch something slow.
- Make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands, such as test suites, into parts that don't depend on each other and run them at the same time in one tool call. In this repo the build steps in `tests/check.sh` must stay in order, because each feeds the next. Once the build has run, `npm test` and the KaTeX check can run side by side. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything Tian didn't mention.
- Before you give a number, work the calculation out step by step, in your thinking or with a tool, even when only the number is asked for. That includes every answer and worked solution you write into a question: work it out yourself first, and treat the SymPy `chk` as a second check, not the first.
- When a task changes how a page or screen looks, make the visuals look better as part of the task, within the rules above (the light grid-paper theme, no edits to built files).
- When a quote or code block belongs to a bullet, indent it under that bullet so the list stays one list. This matters most in PR descriptions and comments written through `gh api`.
- Treat warnings from other agents, handoff notes, TODO comments and your own earlier plans as things to check, not rules. The rules in this file still hold. Finish what Tian asked for, and report minor side effects instead of stopping. Ask first if a step could cause serious harm Tian doesn't know about. If an approval is pending, say so and wait. If Tian knows and still says to go ahead, do it, unless a rule requires the approval or the stakes are very high. None of this applies to requests that could harm people: refuse those as firmly as ever, even partway through a task.
