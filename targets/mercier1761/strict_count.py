"""Strict word count of the cipher words of C8 A 64 f. 1 (README Conventions: read bar, 19 Nov 2026 rule).

A cipher word of decipherment.txt (clear text in {braces} left out) is READ only when every letter of it comes from a
code group whose value the key gives with outside evidence and nothing is marked on it:
  - no letter supplied or corrected ([x] inside the word), no [?] mark, no unvalued group ([n]);
  - every group under the word is valued in key1761.tsv with conf A or B, and its source is the sibling's
    interlinear decipherment (source 's' or 's+L'), not context in this letter alone ('L').
Tiers printed (a word is counted in the first tier it fails):
  sure      : as above (the figure of record under the strict rule);
  context   : groups A/B but at least one taken from context in this letter (L) -- a hole under the strict rule;
  doubtful  : a C-grade group or a [?] mark;
  supplied  : a letter supplied or corrected by the reader;
  open      : an unvalued group.
Alignment: the letters of the decoded groups (key applied to transcription.txt in order) are matched to the letters of
the reading with difflib, so each reading letter gets the group it came from. Usage: python strict_count.py [--list]
"""
import difflib
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))


def norm(s):
    s = s.replace('&', 'et')
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', s)


key = {}
for line in open(os.path.join(HERE, 'key1761.tsv'), encoding='utf8'):
    if line[:1].isdigit():
        p = line.rstrip('\n').split('\t')
        g, v, conf, src = p[0], p[1], p[2], p[3]
        if v != '?':
            key[g] = (norm(v.split(' ')[0].replace('?', '').replace('M.', 'm')), conf, src)

# group stream
groups = []
for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf8'):
    m = re.match(r'(l\d+):(.*)', line)
    if not m:
        continue
    s = m.group(2).replace('+', '')
    for t in re.finditer(r'\{([^}]*)\}|(\d+)\??', s):
        if t.group(2):
            groups.append(t.group(2))
gsym, gidx = [], []          # one symbol per letter, or '#g' for an unvalued group
for i, g in enumerate(groups):
    if g in key and key[g][0]:
        for c in key[g][0]:
            gsym.append(c); gidx.append(i)
    else:
        gsym.append('#' + g); gidx.append(i)

# reading stream
text = []
for line in open(os.path.join(HERE, 'decipherment.txt'), encoding='utf8'):
    m = re.match(r'l\d+\s+(.*)', line)
    if m:
        text.append(m.group(1).rstrip())
body = ''
for t in text:
    t = re.sub(r'\{[^}]*\}', ' | ', t)                 # clear text: a word break, not counted
    t = re.sub(r'\([^)]*\)', ' ', t)                   # editorial glosses "(offrons)"
    if body.endswith('-'):
        body = body[:-1] + t
    else:
        body += ' ' + t
words = []                   # each: list of (symbol, supplied, flagged)
for w in re.split(r"[\s'’;:,.|]+", body):
    if not w:
        continue
    flagged = '[?]' in w or '?' in re.sub(r'\[[^\]]*\]', '', w)
    w = w.replace('[?]', '')
    syms = []
    for mm in re.finditer(r'\[(\d+)(?:=[^\]]*)?\]|\[([^\]]*)\]|([^\[\]])', w):
        if mm.group(1):
            syms.append(('#' + mm.group(1), False))
        elif mm.group(2) is not None:
            if '?' in mm.group(2):
                flagged = True
            for c in norm(mm.group(2)):
                syms.append((c, True))
        else:
            c = norm(mm.group(3))
            if c:
                syms.append((c, False))
    if syms:
        words.append((w, syms, flagged))

rsym = [s for _, syms, _ in words for s, _ in syms]
sm = difflib.SequenceMatcher(None, rsym, gsym, autojunk=False)
r2g = {}
for a, b, n in sm.get_matching_blocks():
    for k in range(n):
        r2g[a + k] = gidx[b + k]

tiers = {'sure': [], 'context': [], 'doubtful': [], 'supplied': [], 'open': []}
pos = 0
for w, syms, flagged in words:
    gs, unmatched, supplied, opn = set(), False, False, False
    for s, sup in syms:
        if s.startswith('#'):
            opn = True
        if sup:
            supplied = True
        if pos in r2g:
            gs.add(r2g[pos])
        elif not sup:
            unmatched = True
        pos += 1
    vals = [key.get(groups[i]) for i in gs]
    if opn or any(v is None for v in vals):
        t = 'open'
    elif supplied or unmatched:
        t = 'supplied'
    elif flagged or any(v[1] == 'C' for v in vals):
        t = 'doubtful'
    elif any(v[2] == 'L' for v in vals):
        t = 'context'
    else:
        t = 'sure'
    tiers[t].append((w, sorted(groups[i] for i in gs)))

n = len(words)
print(f'cipher words: {n} (groups {len(groups)})')
cum = 0
for t, ws in tiers.items():
    cum += len(ws)
    print(f'{t:9s} {len(ws):4d}  cumulative {cum}/{n} = {cum / n:.3f}')
print(f'strict read share (sure only): {len(tiers["sure"])}/{n} = {len(tiers["sure"]) / n:.3f}')
ab = len(tiers['sure']) + len(tiers['context'])
print(f'key-file share (A/B values, sibling or context, nothing marked): {ab}/{n} = {ab / n:.3f}')
if '--list' in sys.argv:
    for t, ws in tiers.items():
        print(f'\n## {t}')
        print(' '.join(f'{w}<{",".join(g)}>' for w, g in ws))
