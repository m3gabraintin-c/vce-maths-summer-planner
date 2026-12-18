#!/usr/bin/env bash
# Everything a change should pass before it's committed. Run from anywhere: bash tests/check.sh
# Needs: python3 with sympy and antlr4-python3-runtime==4.11, node 20+.
# Optional: Playwright (page tests skip without it), npm install --no-save katex@0.16.11 (formula check skips without it).
# Rebuilds every output the cloud can rebuild, runs the answer checks and tests, then fails if a rebuild
# changed a committed file (meaning someone edited a source and forgot to rebuild, or edited an output by hand).
set -euo pipefail
cd "$(dirname "$0")/.."
step() { printf '\n== %s\n' "$1"; }

step "Specialist build (SymPy chk on every extra question)"
(cd src/specialist && python3 build.py | tail -2)
step "Specialist 3&4 build (SymPy chk on every question)"
python3 src/specialist34/build.py | tail -1
step "Methods Part 11 build (SymPy chk)"
python3 src/methods/testprep.py | tail -1
step "Methods tech-free drills build (SymPy chk)"
python3 src/methods/drills.py | tail -1
python3 src/methods/rules.py
step "Methods lessons 1-63 answer checks (their Mathematica chk, run in SymPy)"
python3 src/methods/sympy_check.py
step "Site build"
python3 src/build.py
step "Specialist answer verifier"
(cd src/specialist && python3 verify_answers.py | tail -1)
step "Tests"
node --test --test-reporter=spec 'tests/*.test.mjs'
step "KaTeX renders every formula"
if [ -d node_modules/katex ]; then
  for f in specialist.html methods.html specialist34.html; do
    out=$(node src/specialist/check.mjs "$f"); echo "$f: ${out##*$'\n'}"
    grep -q ' errors 0 ' <<<"$out" || { echo "$out" | head -20 >&2; exit 1; }
  done
else echo "skipped: run npm install --no-save katex@0.16.11 to include it"; fi
step "Committed outputs are up to date"
if ! git diff --exit-code --stat -- index.html methods.html specialist.html specialist34.html src/specialist/data.js src/specialist34/data.js src/methods/testprep.js src/methods/drills.js src/methods/rules.js src/specialist/answer_report.md src/methods/chk_report.md sw.js; then
  echo "Rebuilt files differ from what's committed: commit the rebuilt files with your source change." >&2; exit 1
fi
echo "All checks passed."
