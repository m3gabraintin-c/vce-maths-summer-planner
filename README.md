# VCE Maths study

One site for self-study in VCE Mathematical Methods Units 3&4 and Specialist Mathematics Units 1&2 and 3&4:
lessons with concept summaries, worked examples and practice questions with step-by-step solutions
(Mathematica code for every CAS-active question).

- `index.html`: home page, with progress for both subjects
- `methods.html`: Methods 3&4 (probability, integration, differentiation), 78 lessons, 882 questions (lessons 64 to 68 are Part 11, prep for the
  technology-free differentiation Orientation Test, ending with a timed 50-minute practice test; lessons 69 to 78
  are tech-free drills, ten exact-answer questions for each of Parts 1 to 10)
- `specialist.html`: Specialist 1&2, 103 lessons, 1,043 questions (lessons 64 to 99 are extra exam-style practice, two sets per chapter; lessons 100 to 103 are test prep for the Chapter 4 test on Mon 1 Feb 2027)

- `specialist34.html`: Specialist 3&4, built from a 58-lesson plan that follows the Cambridge
  Units 3&4 textbook (`src/specialist34/plan.py`). All 58 lessons: preliminary topics, logic and proof, circular
  functions, vectors, vector equations of lines and planes, complex numbers, a revision lesson on Chapters 1 to 6, differentiation and rational functions, integration techniques and applications, differential equations, kinematics, vector calculus, mixed calculus revision, linear combinations of random variables, the sample mean, confidence intervals and hypothesis tests, then whole-course revision, two timed practice exams (tech-free and CAS) and a final redo. It also has a Formulas page and a Past exams page linking to VCAA. Every answer is SymPy-checked at build time; CAS questions show TI-Nspire and ClassPad steps. Progress saves
  under its own key, `sm34-planner-v1`.

Topics can be done in any order. **Continue** opens the first lesson you haven't finished.
**Practice set** builds a random set from the topics you pick (optionally technology-free or CAS
only, skipping questions you've done). **Redo pile** steps through every question marked
*Got wrong / redo* that you haven't redone yet; the "Redo flagged questions" lessons show them too.

**Formulas** (Specialist) lists the rules the lessons use by topic, each linking to the lesson that teaches it
(`src/specialist/rules.py`).

The complex numbers lessons (Specialist chapter 18) have an interactive **Argand diagram**: type z and w to see z, w,
z + w, zw and the conjugate of z plotted, with modulus and argument listed as text.

The transformations lessons (Specialist chapter 20) have a **Matrix transformation** tool: enter a 2 × 2 matrix to see
the unit square and an F shape transformed, with the determinant explained as the area scale factor.

**Rate each lesson** 1 to 3 (shaky, okay, solid) under its questions. Shaky lessons show in a **Revisit** list at
the top of the lesson list, with lessons on an upcoming test first (tests are set per subject in `src/build.py`).

**Works offline.** After one visit with a connection, the site opens with none (a service worker, `sw.js`, keeps
the pages, KaTeX and fonts). When a newer version has downloaded, a note offers to reload.

**Graph of f and f′.** Methods lessons on differentiation (Parts 1-3 and 11) have an interactive tool: type f(x) from
x, numbers, e, π, + − × ÷ ^, sin, cos, tan, exp, ln and sqrt, and it shows f′(x), draws both graphs and lists the stationary
points with their nature. No library and no `eval`: a small parser in `src/shell.html` (`fx`) differentiates symbolically.

**Binomial and normal probabilities.** Methods Parts 7, 9 and 10 have a tool: pick Bi(n, p) or N(μ, σ²) and an interval,
see the shaded graph, the probability to 4 decimal places and the matching TI-Nspire and ClassPad commands.
`tests/page.test.mjs` checks its numbers against SymPy.

**Formulas (Methods).** 54 rules in 10 topics, each linked to the lesson that teaches it, plus a link to the VCAA
Mathematical Methods exams page for the official formula sheet. Source: `src/methods/rules.py`.

**Past exams (Methods).** Links to the VCAA past papers, examination reports and formula sheets (links only), and
for each part the question types to look for. Source: `src/methods/rules.py` (`EXAMS`).

**Progress by topic.** The Progress button on each subject shows, for every chapter or part, the share of questions done
(bars and a table with the numbers), the questions left to redo, and the average of your lesson ratings.

**Up next.** The home page shows the next unfinished lesson in each subject, with its minutes and how many questions
are done, so one screen says where to pick up.

**Phones and keyboards.** Every page fits a 375 px screen without sideways scrolling, even with text enlarged to 200%.
A formula too wide for the screen scrolls on its own and can be reached with Tab. Checked with axe-core at 375 px; `tests/page.test.mjs` keeps it that way.

**Notes:** every lesson has a notes box under its questions; **My notes** lists them all, most recently edited first.
Notes are saved with your progress and go into the Export file.

## Your progress stays on your device

Ticks are saved in your browser's `localStorage`, under the same keys the two old separate sites used
(`sm12-planner-v1` and `mm34-planner-v1`); ratings are saved there too, under `rate`. On the same web address (`m3gabraintin-c.github.io`) the
old ticks show up here without doing anything. **Export progress** downloads one file holding both
subjects; **Import progress** merges it into what's saved (ticks, flags and ratings from both are kept, so nothing is lost), and also
accepts files exported from the old sites. If your saved progress has something the file doesn't, a **Replace with the file
instead** button appears; only pressing it overwrites.

A new version of the site never touches saved progress: the keys don't change, and every build ships a restore point
(`RESTORE` in `src/common.js`) holding the lessons already completed. A browser that hasn't got them yet (a new phone, a
cleared browser) gets them merged in once; nothing it already has is removed. If the site is open in two tabs, or an old
version is still open in one, each tab picks up ticks saved in the other before it saves, so neither writes over the other.

Extra Specialist practice lives in `src/specialist/extra.py`. Each question there can carry `chk` answer checks, which
the Specialist build runs through SymPy; a wrong answer stops the build.

Each Specialist learn lesson ends with a **Quick self-check**: three short questions from `src/specialist/selfcheck.py`
with answers behind a button. They aren't ticked or counted; their `chk` answers run through SymPy in the build.

Every question has a permanent `id` (in `src/specialist/week*.py` and `src/methods/d0*.js`), and its
tick is saved against that id, not the lesson it sits in, so questions can move between lessons
without losing progress. A new question needs an id that has never been used (the builds refuse
duplicates), and a deleted question's id must not be reused.

## Building

```
src/
  build.py          wraps each subject's data in the shared page; writes the three .html files
  shell.html        subject page (layout and all page code)
  home.html         home page
  style.css         shared styles
  common.js         saved progress and the shared Export/Import
  specialist/       Specialist generator -> specialist/data.js
  methods/          Methods generator    -> methods/data.js
                    methods/testprep.py  -> methods/testprep.js (Part 11, appended after data.js; every answer SymPy-checked)
                    methods/drills.py    -> methods/drills.js (tech-free drills, appended after testprep.js; SymPy-checked)
```

```bash
cd src/specialist && python3 build.py && cd ../..   # only if Specialist content changed (needs: pip install sympy)
node src/methods/build.js                            # only if Methods content changed (needs wolframscript)
python3 src/methods/sympy_check.py                   # runs lessons 1-63's answer checks in SymPy (no Wolfram); writes chk_report.md
                                                     # questions without a check are listed in src/methods/unchecked.txt
python3 src/methods/testprep.py                      # only if Part 11 (Methods lessons 64+) changed (needs sympy)
python3 src/methods/drills.py                        # only if the tech-free drills (Methods lessons 69-78) changed (needs sympy)
python3 src/methods/rules.py                         # only if the Methods Formulas page changed
python3 src/build.py                                 # always: writes index.html, methods.html, specialist.html
```

Answer check: `cd src/specialist && python3 verify_answers.py` (needs `pip install sympy antlr4-python3-runtime==4.11`)
recomputes every Specialist answer it can read with SymPy, prints checked / matched / mismatched / skipped, and writes
`src/specialist/answer_report.md` listing each mismatch. It never edits a question.

Checks: `npm install --no-save katex@0.16.11` in the repo root, then `node src/specialist/check.mjs specialist.html`
(and `methods.html`) renders every formula and exits with an error if any fail.

CI (`.github/workflows/tests.yml`) runs `bash tests/check.sh` on every push and pull request: every SymPy answer check, the
tests in `tests/`, the KaTeX check, and a check that committed outputs match a fresh build.
`src/specialist/run_mma.py` reruns the Specialist Mathematica snippets (needs wolframscript).
`src/run_mathics.py` runs new snippets without Wolfram, using Mathics3 (`pip install Mathics3`).

## History

This repo replaces two older single-subject repos,
[specialist-maths-planner](https://github.com/m3gabraintin-c/specialist-maths-planner) and
[methods-maths-planner](https://github.com/m3gabraintin-c/methods-maths-planner). Their sources moved into
`src/specialist` and `src/methods`, and their full commit history is merged into this repo's history, so
`git log --follow` and `git log -- <old path>` still reach the first commits of each.
