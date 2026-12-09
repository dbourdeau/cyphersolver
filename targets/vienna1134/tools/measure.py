"""One measure of read share for every charm page (vienna1134).
Reads line files `cNNN LNN | transliteration | reading | ...` and classifies each token of the READING column:
  unread  : '[..]', '...', or a token with no letter outside brackets/braces/'?'
  lm      : carries {LM} (model-ranked, image-checked)
  part    : letters present but with '[', '{', '?' or '(?)' (a letter filled in, a guess)
  read    : letters only (abbreviation expansions in round brackets count as read)
read share = read / all; 'read+part' is also given. Usage: python tools/measure.py file[:pages[:Lfrom-Lto]] ...
"""
import re, sys, collections
def classify(tok):
    if 'LM}' in tok: return 'lm'
    t = tok.strip('.,;:!"\'“”‘’·')
    if not t or t in ('[..]', '...', '…') or '[..]' in t: return 'unread'
    bare = re.sub(r'\[[^\]]*\]|\{[^}]*\}|\(\?\)|\?', '', t)
    bare = re.sub(r'[()]', '', bare)
    if not re.search(r'[A-Za-zÀ-ÿ]', bare): return 'unread'
    if re.search(r'[\[\]{}?]', t): return 'part'
    return 'read'
stats = collections.defaultdict(collections.Counter)
for arg in sys.argv[1:]:
    parts = arg.split(':')
    fn = parts[0]; pages = set(parts[1].split(',')) if len(parts) > 1 and parts[1] else None
    lo, hi = (map(int, parts[2].split('-'))) if len(parts) > 2 else (0, 999)
    for line in open(fn, encoding='utf-8'):
        m = re.match(r'(c\d{3}) L(\d+)\s*\|', line)
        if not m: continue
        pg, ln = m.group(1), int(m.group(2))
        if pages and pg not in pages: continue
        if not lo <= ln <= hi: continue
        cols = [c.strip() for c in line.split('|')]
        if len(cols) < 3: continue
        rd = re.sub(r'\.\.\.|…', ' ... ', cols[2])
        for tok in rd.split():
            stats[pg][classify(tok)] += 1
        stats[pg]['lines'] += 0
for pg in sorted(stats):
    c = stats[pg]; n = sum(v for k, v in c.items() if k != 'lines')
    print(f"{pg}: tokens {n}  read {c['read']} ({100*c['read']//max(n,1)}%)  part {c['part']}  lm {c['lm']}  unread {c['unread']}  read+part+lm {100*(c['read']+c['part']+c['lm'])//max(n,1)}%")
