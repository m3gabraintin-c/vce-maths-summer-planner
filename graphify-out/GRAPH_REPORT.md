# Graph Report - vce-maths-summer-planner  (2026-12-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 302 nodes · 552 edges · 27 communities (10 shown, 17 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 5 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1a45a728`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- verify_answers.py
- specialist/build.py
- helpers.mjs
- common.py
- build.js
- sympy_check.py
- ch01_03.py
- steps
- common.js
- package.json
- sw.js

## God Nodes (most connected - your core abstractions)
1. `check_arith()` - 11 edges
2. `check_solve()` - 11 edges
3. `call()` - 11 edges
4. `check_mma()` - 9 edges
5. `main()` - 9 edges
6. `tex()` - 9 edges
7. `pageData()` - 9 edges
8. `M()` - 9 edges
9. `A()` - 9 edges
10. `CAS()` - 9 edges

## Surprising Connections (you probably didn't know these)
- `D` --calls--> `pageData()`  [EXTRACTED]
  tests/data.test.mjs → tests/helpers.mjs
- `tests()` --calls--> `read()`  [EXTRACTED]
  tests/lessons.test.mjs → tests/helpers.mjs
- `check_chk()` --calls--> `chk_ok()`  [EXTRACTED]
  src/specialist/verify_answers.py → src/specialist/answer_check.py
- `ARGAND()` --calls--> `SVG()`  [EXTRACTED]
  src/specialist/week7.py → src/specialist/common.py

## Import Cycles
- None detected.

## Communities (27 total, 17 thin omitted)

### Community 0 - "verify_answers.py"
Cohesion: 0.12
Nodes (27): check(), chk_ok(), boxed(), braces(), check_arith(), check_chk(), check_mc(), check_mma() (+19 more)

### Community 1 - "specialist/build.py"
Cohesion: 0.06
Nodes (7): load_days(), A(), js(), safe(), js(), raw(), safe()

### Community 2 - "helpers.mjs"
Cohesion: 0.11
Nodes (20): D, KINDS, TYPES, fakeStorage(), loadCommon(), pageData(), read(), RESTORE_AT (+12 more)

### Community 3 - "common.py"
Cohesion: 0.13
Nodes (11): G(), M(), P(), PLOT(), SVG(), A(), KM(), PRE() (+3 more)

### Community 4 - "build.js"
Cohesion: 0.07
Nodes (22): blocks, chks, counts, cp, ctx, DATA, dumpAt, errs (+14 more)

### Community 5 - "sympy_check.py"
Cohesion: 0.12
Nodes (15): abs_integral(), call(), decimals(), Dist, domain(), ev(), main(), opt() (+7 more)

### Community 6 - "ch01_03.py"
Cohesion: 0.25
Nodes (6): A(), CAS(), P(), V(), Phi(), zq()

### Community 7 - "steps"
Cohesion: 0.12
Nodes (16): jobs, tests, name, on, pull_request, push, name, run (+8 more)

### Community 8 - "common.js"
Cohesion: 0.47
Nodes (8): applyRestore(), clean(), loadSubj(), remapMethods(), RESTORE, saveSubj(), SUBJECTS, wireBackup()

### Community 9 - "package.json"
Cohesion: 0.33
Nodes (5): description, private, scripts, check, test

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Should `verify_answers.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12156448202959831 - nodes in this community are weakly interconnected._
- **Should `specialist/build.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06201550387596899 - nodes in this community are weakly interconnected._
- **Should `helpers.mjs` be split into smaller, more focused modules?**
  _Cohesion score 0.10520487264673312 - nodes in this community are weakly interconnected._
- **Should `common.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12605042016806722 - nodes in this community are weakly interconnected._
- **Should `build.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06666666666666667 - nodes in this community are weakly interconnected._
- **Should `sympy_check.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12413793103448276 - nodes in this community are weakly interconnected._
- **Should `steps` be split into smaller, more focused modules?**
  _Cohesion score 0.11764705882352941 - nodes in this community are weakly interconnected._