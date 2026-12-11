**Live site: https://m3gabraintin-c.github.io/methods-maths-planner/**

# VCE Mathematical Methods 3&4 – 63-day planner

A self-study planner for VCE Mathematical Methods Units 3 and 4, covering Differentiation, Integration and Probability (starting from first principles). 63 days of summaries, worked examples and 725 questions with step-by-step solutions, including Mathematica code for CAS-active questions.

The companion Specialist Maths 1&2 planner is at https://m3gabraintin-c.github.io/specialist-maths-planner/ (the Specialist button at the top of the page).

## Your progress stays on your device

Your start date and the "Done" / "Got wrong / redo" ticks are saved in your own browser's `localStorage` (key `mm34-planner-v1`). Nothing is sent to a server. Use **Export** to download a backup and **Import** to load it on another device.

## Files

- `index.html` – the whole website (one file; KaTeX loads from cdn.jsdelivr.net).
- `src/meta.js` – parts, sections and notes.
- `src/d01.js` to `src/d09.js` – the days, one week per file.
- `src/head.html`, `src/tail.html` – page shell and renderer.
- `src/build.js` – builds `index.html`.

## Rebuilding (only if you change the content)

```bash
node src/build.js          # runs every Mathematica block and answer check (needs wolframscript)
node src/build.js --no-wl  # skips Wolfram; Mathematica blocks then show no output lines
```
