#!/usr/bin/env python3
"""Build the site: index.html (home), specialist.html and methods.html.

Each subject's content comes from its own generator as a data file:
  src/specialist/data.js  <- cd src/specialist && python3 build.py   (works anywhere; Mathematica output cached)
  src/specialist34/data.js <- python3 src/specialist34/build.py      (Specialist 3&4; needs sympy)
  src/methods/data.js     <- node src/methods/build.js               (needs wolframscript)
  src/methods/testprep.js <- python3 src/methods/testprep.py         (Part 11, lessons 64-68; needs sympy)
  src/methods/drills.js   <- python3 src/methods/drills.py           (tech-free drills, lessons 69-78; needs sympy)
  src/methods/rules.js    <- python3 src/methods/rules.py            (the Formulas page)
This script only wraps those data files in the shared page (shell.html, style.css, common.js).
Usage: python3 src/build.py
"""
import json, os, re, subprocess
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
rd = lambda p: open(os.path.join(here, p), encoding='utf-8').read()
css, common, shell = rd('style.css'), rd('common.js'), rd('shell.html')

SUBJ = {
 'specialist': dict(title='Specialist Maths 1&2', h1='Specialist Maths Units 1&amp;2', unit='Ch', unitword='chapter',
   tests=[dict(name='Chapter 4 test', date='2027-02-01', ch=[4])],
   blurb='Algebra, number systems, sequences, trigonometry, vectors, complex numbers, matrices, proof, kinematics and more, chapter by chapter.',
   search='Self-study lessons for VCE Specialist Mathematics Units 1 and 2: concept summaries, worked examples and practice questions with hidden step-by-step solutions, done in any order, with questions you get wrong collected into a redo list.',
   notes=["Lessons follow the textbook's chapters. Revision chapters 5, 10, 13, 19 and 22 have no lessons of their own: the chapter reviews and the revision lessons cover them.",
          "Chapter 1 (Reviewing algebra) is one lesson because it revises Year 10 skills. Kinematics comes last and uses basic differentiation and antidifferentiation from Mathematical Methods."]),
 'methods': dict(title='Methods 3&4', h1='Methods Units 3&amp;4', unit='Part', unitword='part',
   tests=[dict(name='Orientation Test', date='2027-02-10', ch=[1, 2, 3, 11])],
   blurb='Probability, integration and differentiation, each starting from first principles, then mixed revision, two practice exams and a timed prep part for the differentiation Orientation Test.',
   search='Self-study lessons for VCE Mathematical Methods Units 3 and 4 (differentiation, integration, probability): concept summaries, worked examples and practice questions with hidden step-by-step solutions, done in any order.',
   notes=["Three topics: probability (Parts 6 to 10, starting from zero), integration (Parts 4 and 5) and differentiation (Parts 1 to 3). Integration uses differentiation, so if you've never differentiated, do Parts 1 to 3 before Parts 4 and 5.",
          "Part 11 is prep for the technology-free Orientation Test on differentiation: coordinate geometry, domain and range, the chain, product and quotient rules, exponential, log and circular derivatives, and applications, ending with a timed 50-minute practice test. Book practice: Cambridge exercises 9A to 9K, 10A and 10C.",
          "CAS code is written for Mathematica. The outputs shown come from running it in Mathematica or in Mathics, a free program that reads the same language, so the last digits or the form of an answer can differ slightly from your screen."]),
 'specialist34': dict(title='Specialist Maths 3&4', h1='Specialist Maths Units 3&amp;4', unit='Ch', unitword='chapter',
   tests=[],
   blurb='Proof, circular functions, vectors, lines and planes, complex numbers, calculus, differential equations, kinematics and statistical inference, chapter by chapter.',
   search='Self-study lessons for VCE Specialist Mathematics Units 3 and 4: concept summaries, worked examples and practice questions with hidden step-by-step solutions, done in any order, with questions you get wrong collected into a redo list.',
   notes=["Lessons follow the chapters of the Cambridge Specialist Mathematics VCE Units 3&4 textbook. Revision chapters 7, 14, 17 and 18 have no learn lessons: the chapter reviews and the revision lessons cover them. Lessons are being added chapter by chapter, so later chapters appear as they're written.",
          "Every answer is checked by computer algebra (SymPy) when the site is built. CAS questions show Mathematica code with its output, worked out in Mathics (a free program that reads the same language), so the last digits or the form of an answer can differ slightly from your screen."]),
}
COMMON_NOTES = ["Minutes: about 4 per routine part and 10 per worded or multi-step problem, plus time for the summary and examples.",
                "The \"Redo flagged questions\" lessons collect every question you've marked Got wrong / redo, from any lesson.",
                "Your ticks are saved in this browser only. Use Export progress now and then to keep a backup file."]

def nav(cur):
    items = [('index.html', 'Home', 'home'), ('methods.html', 'Methods 3&amp;4', 'methods'), ('specialist.html', 'Specialist 1&amp;2', 'specialist'), ('specialist34.html', 'Specialist 3&amp;4', 'specialist34')]
    return ''.join(f'<a href="{h}"' + (' aria-current="page"' if k == cur else '') + f'>{t}</a>' for h, t, k in items)

# the subject page's own label and minutes helpers, so the home page's "Up next" matches the lesson list
HELPERS = '\n'.join(re.findall(r'^const (?:TYPE|qmin|base|dayMin|topical|label)=.*$', shell, re.M))
assert HELPERS.count('\nconst ') == 5, 'shell.html helpers moved: update HELPERS in build.py'

def load_days(data, unit):
    """Question ids, lesson count and [lesson, label, minutes, first id, end id] per lesson, read by running the data file in node."""
    js = (data + f'\nconst UNIT={json.dumps(unit)};\n' + HELPERS +
          '\nlet at=0;const lessons=DATA.days.map(d=>{const e=[d.d,label(d),dayMin(d),at,at+d.qs.length];at+=d.qs.length;return e});'
          '\nconsole.log(JSON.stringify({n:DATA.days.length,ids:DATA.days.flatMap(d=>d.qs.map(q=>q.id)),lessons}));')
    return json.loads(subprocess.run(['node', '-'], input=js, capture_output=True, text=True, check=True).stdout)

info = {}
for k, v in SUBJ.items():
    data = rd(f'{k}/data.js').strip()
    assert data.startswith('const DATA=') and data.endswith(';'), k
    for extra in ('testprep.js', 'drills.js', 'rules.js'):  # extra lessons appended after the generated ones, in this order
        if os.path.exists(os.path.join(here, k, extra)):
            data += '\n' + rd(f'{k}/{extra}').strip()
    data = re.sub(r'(notes:|"notes":)\[.*?\](,\s*"?days"?:)', lambda m: m.group(1) + json.dumps(v['notes'] + COMMON_NOTES) + m.group(2), data, count=1, flags=re.S)
    meta = load_days(data, v['unit'])
    assert all(isinstance(i, str) and re.fullmatch(r'd\d+q\d+', i) for i in meta['ids']), k + ': every question needs a permanent id'
    assert len(meta['ids']) == len(set(meta['ids'])), k + ': duplicate question ids'
    info[k] = dict(name=v['title'].replace('&', '&amp;'), blurb=v['blurb'], lessons=meta['n'], ids=meta['ids'], days=meta['lessons'])
    page = shell
    for a, b in {'{{TITLE}}': v['title'].replace('&', '&amp;'), '{{H1}}': v['h1'], '{{SUBJ}}': k, '{{UNIT}}': v['unit'],
                 '{{UNITWORD}}': v['unitword'], '{{TESTS}}': json.dumps(v['tests']), '{{SEARCH}}': v['search'], '{{NAV}}': nav(k)}.items():
        page = page.replace(a, b)
    page = page.replace("const COURSE='Specialist Maths 1&amp;2'", "const COURSE='Specialist Maths 1&2'").replace("const COURSE='Specialist Maths 3&amp;4'", "const COURSE='Specialist Maths 3&4'").replace("const COURSE='Methods 3&amp;4'", "const COURSE='Methods 3&4'")
    assert '{{' not in page, k
    page = page.replace('/*CSS*/', css).replace('/*COMMON*/', common).replace('/*DATA*/', data)
    open(os.path.join(root, f'{k}.html'), 'w', encoding='utf-8').write(page)
    print(f'wrote {k}.html: {meta["n"]} lessons, {len(meta["ids"])} questions, {len(page)//1024} KB')

home = rd('home.html').replace('{{NAV}}', nav('home')).replace('/*CSS*/', css).replace('/*COMMON*/', common).replace('/*INFO*/', json.dumps(info))
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(home)
print(f'wrote index.html: {len(home)//1024} KB')
# service worker: its version is a hash of the built pages, so any change to them makes browsers fetch the update
import hashlib
ver = hashlib.sha256(''.join(open(os.path.join(root, f), encoding='utf-8').read() for f in ('index.html', 'methods.html', 'specialist.html', 'specialist34.html')).encode()).hexdigest()[:12]
open(os.path.join(root, 'sw.js'), 'w', encoding='utf-8').write(rd('sw.js').replace('/*VERSION*/', ver))
print('wrote sw.js: version', ver)
