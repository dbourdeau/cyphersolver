"""Recount the 006-008 table of reading.md: python3 scripts/count_reading.py reading.md

Reads the reading paragraphs between "## Letter of 16 April 1801" and "Conjectures"; drops «...» clear words, bold
view headings and parenthetical remarks; classes each remaining token as sure, probable {..}, restored [..] or
unresolved ‹..› (bare number, code group, or code group with letters attached).
"""
import re, sys

text = open(sys.argv[1], encoding='utf-8').read()
part = text.split('## Letter of 16 April 1801', 1)[1].split('Conjectures', 1)[0]
lines = [l for l in part.splitlines() if l.strip() and not l.startswith('**')]
body = ' '.join(lines)
body = re.sub(r'«[^»]*»', ' ', body)
body = re.sub(r'\([^)]*\)', ' ', body)
c = dict(sure=0, probable=0, restored=0, unresolved=0, bare=0, group=0, attached=0)
for tok in body.split():
    if tok.startswith('{'):
        c['probable'] += 1
    elif tok.startswith('‹'):
        c['unresolved'] += 1
        inner, rest = tok[1:].split('›', 1)
        c['attached' if rest else ('group' if ',' in inner else 'bare')] += 1
    elif '[' in tok:
        c['restored'] += 1
    else:
        c['sure'] += 1
total = c['sure'] + c['probable'] + c['restored'] + c['unresolved']
print(c, 'total', total)
print(f"sure {c['sure']}/{total} = {c['sure']/total:.3f}; with a reading {total - c['unresolved']}/{total} = {(total - c['unresolved'])/total:.3f}")
