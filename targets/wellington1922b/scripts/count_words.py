"""Post hoc (after the frozen measurement): strict word count per group. Usage:
  python3 -I scripts/count_words.py scripts GROUPS KEY SLIPS PREFIX SLIPIMAGE_PREFIX [red]
For each group, its decode (key_v1, or for red runs the 4-3-2 rule) is aligned (difflib) with the letter's slip text;
the slip words lying wholly inside the aligned span are that group's word places. A word is clean only if every one
of its letters is matched by a decoded letter; any unknown, wrong or missing letter makes it a hole. Nothing is
supplied. Slip words outside any group (clear words the slip repeats) are not counted."""
import sys, difflib, re
sys.path.insert(0, sys.argv[1])
from signs import load, signs, norm_plain
_, _, gp, kp, sp, prefix, simg = sys.argv[:7]; red = len(sys.argv) > 7
key = {}
for l in open(kp, encoding='utf-8'):
    if not l.startswith('#'): p = l.rstrip('\n').split('\t'); key[p[0]] = p[1]
AL = 'ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'
text = ''
for r in load(sp):
    if r[0].startswith(simg):
        line = re.sub(r'\[[^\]]*struck[^\]]*\]', ' ', r[2]).strip()
        line = re.sub(r'\.{3}', ' ', line)
        text = text[:-1] if text.endswith('-') else text + ' '   # a word broken at a line end is one word
        text += line.rstrip()
words = [w for w in (norm_plain(x) for x in re.split(r'[\s]+|(?<=\S)-(?=\s)|^-|\s-', text)) if w]
S = ''.join(words); starts = []; pos = 0
for w in words: starts.append(pos); pos += len(w)
tot_places = tot_clean = 0; used = set()
for r in load(gp):
    if not r[0].startswith(prefix + '.'): continue
    isred = 'red' in r[5].lower() and prefix != 'L4'
    if isred != red: continue
    s = signs(r[4])
    if red:
        s = [c for c in s if c in AL]; d = ''.join(AL[(AL.index(c) - (4, 3, 2)[i % 3]) % 27] for i, c in enumerate(s))
    else:
        d = ''.join(key.get(x, '?') for x in s)
    sm = difflib.SequenceMatcher(None, d, S, autojunk=False)
    # best window: the cluster of matching blocks inside a slip stretch no longer than len(d)+5 with most matches
    allb = [b for b in sm.get_matching_blocks() if b.size]
    best = (0, 0, 0)
    for i, b0 in enumerate(allb):
        cl = [b for b in allb[i:] if b.b + b.size <= b0.b + len(d) + 5]
        m = sum(b.size for b in cl)
        if m > best[0]: best = (m, b0.b, max(b.b + b.size for b in cl))
    if best[0] < 3: print(f'{r[0]}\t{d}\tno slip match'); continue
    _, lo, hi = best
    matched = set(j for b in allb for j in range(b.b, b.b + b.size) if lo <= j < hi)
    places = [i for i, st in enumerate(starts) if st >= lo and st + len(words[i]) <= hi and i not in used]
    clean = [i for i in places if all(j in matched for j in range(starts[i], starts[i] + len(words[i])))]
    used |= set(places); tot_places += len(places); tot_clean += len(clean)
    holes = [words[i] for i in places if i not in clean]
    print(f'{r[0]}\t{d}\t{len(clean)}/{len(places)}\tholes: {" ".join(holes)}')
print(f'TOTAL {prefix}{" red" if red else ""}: {tot_clean} clean words of {tot_places} word places')
