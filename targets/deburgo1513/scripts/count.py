#!/usr/bin/env python3
"""Strict mechanical word counter across all read documents in deburgo1513.
Follows the strict hole rule: when no clear copy survives, EVERY bracketed/mended word
counts as a hole in the strict exact count (marked words are also reported separately).
"""
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FILES = [
    ("32-2-6 view 16 (2 Aug 1514)", os.path.join(HERE, "reading_32-2-6_view16.md")),
    ("24-4-32 pp. 01-05 (25 Jun 1511)", os.path.join(HERE, "reading_24-4-32.md")),
    ("26-4-9 view 4 Delta (5 Feb 1512)", os.path.join(HERE, "reading_26-4-9_delta.md")),
    ("42-1-9-4 fols. 455v-456r (18 Jan 1514)", os.path.join(HERE, "reading_42-1-9-4.md")),
    ("42-1-9-5 fols. 459r-v (s.d. 1514/1515)", os.path.join(HERE, "reading_42-1-9-5.md")),
]

def count_reading(path):
    stream = []
    for raw in open(path, encoding="utf-8"):
        m = re.match(r"^- \*\*([A-Za-z0-9_]+):\*\*\s*(.+)$", raw.strip())
        if not m:
            continue
        txt = m.group(2)
        # Exclude clear text in /.../
        txt = re.sub(r"/[^/]+/", "", txt).replace("`", "").strip()
        for t in txt.split():
            if not t or t in ("-", "="):
                continue
            # Handle hyphenated line wraps (- or =)
            if stream and (stream[-1].endswith("-") or stream[-1].endswith("=")):
                prev = stream[-1][:-1]
                cur = t[1:] if t.startswith(("-", "=")) else t
                stream[-1] = prev + cur
            else:
                stream.append(t[1:] if t.startswith(("-", "=")) else t)

    exact, marked, unread = [], [], []
    for w in stream:
        if "[..]" in w or w == "[..]":
            unread.append(w)
        elif "[" in w:
            marked.append(w)
        else:
            exact.append(w)
    return stream, exact, marked, unread

tot_w = tot_ex = tot_mk = tot_un = 0
for name, fp in FILES:
    st, ex, mk, un = count_reading(fp)
    n = len(st)
    tot_w += n; tot_ex += len(ex); tot_mk += len(mk); tot_un += len(un)
    holes_strict = len(mk) + len(un)
    print(f"=== {name} ===")
    print(f"  Total cipher words:       {n}")
    print(f"  Strict exact (0 marks):   {len(ex)}/{n} = {len(ex)/n:.4f} (strict holes: {holes_strict})")
    print(f"  Marked ([...] words):     {len(mk)}/{n} = {len(mk)/n:.4f}")
    print(f"  Unread holes ([..]):      {len(un)}/{n} = {len(un)/n:.4f}")
    print(f"  Exact + marked combined:  {len(ex)+len(mk)}/{n} = {(len(ex)+len(mk))/n:.4f}")

print("=== COMBINED READ PASSAGES (5 documents) ===")
print(f"  Total cipher words:       {tot_w}")
print(f"  Strict exact (0 marks):   {tot_ex}/{tot_w} = {tot_ex/tot_w:.4f} (strict holes: {tot_mk+tot_un})")
print(f"  Marked ([...] words):     {tot_mk}/{tot_w} = {tot_mk/tot_w:.4f}")
print(f"  Unread holes ([..]):      {tot_un}/{tot_w} = {tot_un/tot_w:.4f}")
print(f"  Exact + marked combined:  {tot_ex+tot_mk}/{tot_w} = {(tot_ex+tot_mk)/tot_w:.4f}")
