**Live site: https://claude.ai/artifact/SJQKeWBiHsGoosuXhddu5V**

# VCE Maths summer planner

Two 63-day self-study planners on one site, switched with the Methods / Specialist buttons at the top of each page.

- `index.html`: Specialist Mathematics Units 1&2
- `methods.html`: Mathematical Methods Units 3&4 (Differentiation, Integration, Probability from first principles), 725 questions with worked solutions

Both pages are single self-contained HTML files. Open either in a browser; KaTeX and fonts load from CDNs. Progress is saved in the browser's localStorage, separately for each page.

## Rebuilding methods.html

`methods.html` is generated from the content in `src/`:

- `src/meta.js`: parts, sections and notes
- `src/d01.js` to `src/d09.js`: the days, one week per file
- `src/head.html`, `src/tail.html`: page shell and renderer

```bash
node src/build.js
```

The build runs every Mathematica block and every answer check (`chk`) through `wolframscript`, so it needs the Wolfram Engine. Use `node src/build.js --no-wl` to skip that step (the Mathematica blocks then show no output lines).
