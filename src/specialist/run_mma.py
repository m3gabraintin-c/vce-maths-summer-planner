# Runs every snippet in mma.py with wolframscript and writes mma_out.json:
# {key: code with each output appended as a (* = ... *) comment}. No Wolfram? Use src/run_mathics.py specialist.
import json, subprocess, re
from mma import MMA, MMA_X, MMA_EX
MMA = {**MMA, **MMA_X, **MMA_EX}

prog = []
for key, code in MMA.items():
    prog.append('ClearAll["Global`*"];')
    for i, line in enumerate(code.strip().split('\n')):
        line = line.strip()
        if not line or line.startswith('(*') or line.endswith(';'):
            if line.endswith(';'): prog.append(line)
            continue
        prog.append(f'WriteString["stdout", "@@{key}@@{i}@@", ToString[({line}), InputForm], "\\n"];')
open('/tmp/claude-501/mma_all.wl', 'w').write('\n'.join(prog))
res = subprocess.run(['wolframscript', '-file', '/tmp/claude-501/mma_all.wl'], capture_output=True, text=True, timeout=600)
outs = {}
for ln in res.stdout.splitlines():
    m = re.match(r'@@(\w+)@@(\d+)@@(.*)', ln)
    if m: outs[(m[1], int(m[2]))] = m[3]
assert not res.stderr.strip(), res.stderr
out = {}
for key, code in MMA.items():
    lines = []
    for i, line in enumerate(code.strip().split('\n')):
        lines.append(line)
        s = line.strip()
        if s and not s.startswith('(*') and not s.endswith(';'):
            o = outs[(key, i)]  # KeyError means the line failed to produce output
            assert '$Failed' not in o and 'Indeterminate' not in o and '`' not in o, (key, line, o)
            lines.append('(* = ' + o + ' *)')
    out[key] = '\n'.join(lines)
json.dump(out, open('mma_out.json', 'w'), indent=1)
for k, v in out.items(): print('=====', k); print(v)
