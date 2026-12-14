# VCE Maths study

One site for self-study in VCE Mathematical Methods Units 3&4 and Specialist Mathematics Units 1&2:
lessons with concept summaries, worked examples and practice questions with step-by-step solutions
(Mathematica code for every CAS-active question).

- `index.html`: home page, with progress for both subjects
- `methods.html`: Methods 3&4 (probability, integration, differentiation), 68 lessons, 782 questions (lessons 64 to 68 are Part 11, prep for the
  technology-free differentiation Orientation Test, ending with a timed 50-minute practice test)
- `specialist.html`: Specialist 1&2, 103 lessons, 1,043 questions (lessons 64 to 99 are extra exam-style practice, two sets per chapter; lessons 100 to 103 are test prep for the Chapter 4 test on Mon 1 Feb 2027)

Topics can be done in any order. **Continue** opens the first lesson you haven't finished.
**Practice set** builds a random set from the topics you pick (optionally technology-free or CAS
only, skipping questions you've done). **Redo pile** steps through every question marked
*Got wrong / redo* that you haven't redone yet; the "Redo flagged questions" lessons show them too.

## Your progress stays on your device

Ticks are saved in your browser's `localStorage`, under the same keys the two old separate sites used
(`sm12-planner-v1` and `mm34-planner-v1`). On the same web address (`m3gabraintin-c.github.io`) the
old ticks show up here without doing anything. **Export progress** downloads one file holding both
subjects; **Import progress** loads it, and also accepts files exported from the old sites.

Extra Specialist practice lives in `src/specialist/extra.py`. Each question there can carry `chk` answer checks, which
the Specialist build runs through SymPy; a wrong answer stops the build.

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
```

```bash
cd src/specialist && python3 build.py && cd ../..   # only if Specialist content changed (needs: pip install sympy)
node src/methods/build.js                            # only if Methods content changed (needs wolframscript)
python3 src/methods/testprep.py                      # only if Part 11 (Methods lessons 64+) changed (needs sympy)
python3 src/build.py                                 # always: writes index.html, methods.html, specialist.html
```

Answer check: `cd src/specialist && python3 verify_answers.py` (needs `pip install sympy antlr4-python3-runtime==4.11`)
recomputes every Specialist answer it can read with SymPy, prints checked / matched / mismatched / skipped, and writes
`src/specialist/answer_report.md` listing each mismatch. It never edits a question.

Checks: `npm install katex@0.16.11` somewhere, copy `src/specialist/check.mjs` next to it, then
`node check.mjs /path/to/specialist.html` (and `methods.html`) renders every formula.
`src/specialist/run_mma.py` reruns the Specialist Mathematica snippets (needs wolframscript).
