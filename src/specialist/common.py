# Shared helpers for week files 4+.
import html
from week1 import A
from week3 import TT, V, imp, KM, PRE

def P(t): return "<p>" + t + "</p>"

def M(rows):
    """TeX bmatrix from a list of rows of strings/numbers."""
    return r"\begin{bmatrix}" + r"\\".join("&".join(str(x) for x in r) for r in rows) + r"\end{bmatrix}"

def G(pos, edges, w=None, size=170):
    """Small graph drawing. pos: name -> (x, y) in a 0..100 box. edges: list of (u, v) or (u, v, label)."""
    out = [f'<svg viewBox="-14 -14 128 128" width="{size}" height="{size}" role="img" aria-label="graph" style="display:block;margin:8px 0;max-width:100%">']
    for e in edges:
        (x1, y1), (x2, y2) = pos[e[0]], pos[e[1]]
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="1.6"/>')
        if len(e) > 2:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            out.append(f'<rect x="{mx-7}" y="{my-7}" width="14" height="13" rx="3" fill="var(--paper)"/><text x="{mx}" y="{my+3.5}" font-size="10" text-anchor="middle" fill="currentColor">{e[2]}</text>')
    for n, (x, y) in pos.items():
        out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="var(--paper)" stroke="currentColor" stroke-width="1.6"/><text x="{x}" y="{y+3.5}" font-size="10" text-anchor="middle" fill="currentColor">{n}</text>')
    out.append("</svg>")
    return "".join(out)

def SVG(body, vb="0 0 200 140", w=240):
    return f'<svg viewBox="{vb}" width="{w}" role="img" aria-label="diagram" style="display:block;margin:8px 0;max-width:100%" fill="none" stroke="currentColor" stroke-width="1.5" font-size="11">{body}</svg>'

import math
def PLOT(fns, xr, yr, polar=False, asym=(), w=260, h=200, pts=600):
    """Inline SVG plot. fns: callables y=f(x) (or r=f(theta) if polar, with xr the theta range).
    xr/yr are the visible x and y ranges. asym: list of ('x', value) or ('y', value) dashed lines."""
    X0, X1 = yr if polar else xr  # polar plots use a square window
    Y0, Y1 = yr
    sx = lambda x: (x - X0) / (X1 - X0) * w
    sy = lambda y: h - (y - Y0) / (Y1 - Y0) * h
    out = [f'<svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="graph" style="display:block;margin:8px 0;max-width:100%;border:1px solid var(--line);border-radius:6px">']
    if X0 < 0 < X1: out.append(f'<line x1="{sx(0):.1f}" y1="0" x2="{sx(0):.1f}" y2="{h}" stroke="currentColor" stroke-width="0.8" opacity=".6"/>')
    if Y0 < 0 < Y1: out.append(f'<line x1="0" y1="{sy(0):.1f}" x2="{w}" y2="{sy(0):.1f}" stroke="currentColor" stroke-width="0.8" opacity=".6"/>')
    for k, v in asym:
        if k == 'x': out.append(f'<line x1="{sx(v):.1f}" y1="0" x2="{sx(v):.1f}" y2="{h}" stroke="var(--red)" stroke-dasharray="4 3" stroke-width="1"/>')
        else: out.append(f'<line x1="0" y1="{sy(v):.1f}" x2="{w}" y2="{sy(v):.1f}" stroke="var(--red)" stroke-dasharray="4 3" stroke-width="1"/>')
    for f in fns:
        segs, cur = [], []
        a, b = xr
        prev = None
        for i in range(pts + 1):
            t = a + (b - a) * i / pts
            try:
                v = f(t)
                x, y = (v * math.cos(t), v * math.sin(t)) if polar else (t, v)
                ok = math.isfinite(y) and Y0 - (Y1 - Y0) * 2 < y < Y1 + (Y1 - Y0) * 2
            except (ValueError, ZeroDivisionError):
                ok = False
            if ok and prev is not None and abs(y - prev) > (Y1 - Y0) * 0.8 and not polar: ok = False; cur and segs.append(cur); cur = []
            if ok:
                cur.append(f'{sx(x):.1f},{sy(min(max(y, Y0 - (Y1-Y0)), Y1 + (Y1-Y0))):.1f}'); prev = y
            else:
                if cur: segs.append(cur)
                cur, prev = [], None
        if cur: segs.append(cur)
        for sgm in segs:
            if len(sgm) > 1: out.append(f'<polyline points="{" ".join(sgm)}" fill="none" stroke="var(--blue)" stroke-width="2"/>')
    out.append('</svg>')
    return ''.join(out)
