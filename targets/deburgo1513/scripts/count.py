#!/usr/bin/env python3
"""Strict mechanical word counter for HHStA RK Maximiliana 32-2-6, view 16.
Every bracketed/mended word and [..] unread span counts as a strict hole.
"""
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
READING = os.path.join(HERE, "reading_32-2-6_view16.md")


def count_reading(path):
    stream = []
    for raw in open(path, encoding="utf-8"):
        m = re.match(r"^- \*\*([A-Za-z0-9_]+):\*\*\s*(.+)$", raw.strip())
        if not m:
            continue
        txt = re.sub(r"/[^/]+/", "", m.group(2)).replace("`", "").strip()
        for t in txt.split():
            if not t or t in ("-", "="):
                continue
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


st, ex, mk, un = count_reading(READING)
n = len(st)
holes_strict = len(mk) + len(un)
print("=== 32-2-6 view 16 (2 Aug 1514) ===")
print(f"  Total cipher words:       {n}")
print(f"  Strict exact (0 marks):   {len(ex)}/{n} = {len(ex)/n:.4f} (strict holes: {holes_strict})")
print(f"  Marked ([...] words):     {len(mk)}/{n} = {len(mk)/n:.4f}")
print(f"  Unread holes ([..]):      {len(un)}/{n} = {len(un)/n:.4f}")
print(f"  Exact + marked combined:  {len(ex)+len(mk)}/{n} = {(len(ex)+len(mk))/n:.4f}")
