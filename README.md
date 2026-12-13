# VCE Specialist Maths 1&2 – 63-day planner

A self-study planner for VCE Specialist Mathematics Units 1 and 2: 63 days of
summaries, worked examples and questions with step-by-step solutions (Mathematica
code for every CAS-active question and worked example).

**Live site:** https://m3gabraintin-c.github.io/specialist-maths-planner/

The companion **Methods 3&4** planner is a separate site:
https://m3gabraintin-c.github.io/methods-maths-planner/ (the Methods button at the top of the page).

## Your progress stays on your device

Your start date and the "Done" / "Got wrong / redo" ticks are saved in your own
browser's `localStorage` (key `sm12-planner-v1`). Nothing is sent to a server, and
other visitors never see it. Use **Export** to download a backup file and **Import**
to load it on another device or browser.

Clearing your browser's site data, or using a private window, removes it.

Each question has a permanent `id` in `src/week*.py` (for example `id="d5q3"`), and
ticks are saved against that id, not against the day it sits on. Moving a question
to another day keeps its tick. The ids match where each question first appeared, so
progress saved before this change still lines up. When you add a new question, give
it an id that has never been used; `build.py` refuses duplicates. Don't reuse the id
of a deleted question, or its old tick would show up on the new one.

## Files

- `index.html` – the whole website (one file; KaTeX loads from cdn.jsdelivr.net).
- `src/` – the generator that builds `index.html`.

## Rebuilding (only if you change the content)

```bash
cd src
python3 build.py ../index.html        # writes the site
npm install katex@0.16.11 && node check.mjs ../index.html   # checks every formula
python3 run_mma.py                    # optional: reruns the Mathematica snippets (needs wolframscript)
```
