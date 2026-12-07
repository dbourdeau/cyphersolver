#!/usr/bin/env python3
"""Count words of count_s584_text.txt by mark: plain = sure, {x} probable, [x] restored, ‹x› unresolved (one word each)."""
import re, pathlib
p = pathlib.Path(__file__).with_name('count_s584_text.txt')
parts, cur = {}, None
for l in p.open(encoding='utf-8'):
    if l.startswith('#'): cur = l[2:].strip(); parts[cur] = ''; continue
    parts[cur] += l
for k, t in parts.items():
    c = dict(sure=0, probable=0, restored=0, unresolved=0)
    for x in re.findall(r"‹[^›]*›|\{[^}]*\}|\[[^\]]*\]|[^\W\d_]+", t):
        c[{'‹': 'unresolved', '{': 'probable', '[': 'restored'}.get(x[0], 'sure')] += 1
    n = sum(c.values()); print(k, c, n, f"sure {c['sure']}/{n} = {c['sure']/n:.3f}")
