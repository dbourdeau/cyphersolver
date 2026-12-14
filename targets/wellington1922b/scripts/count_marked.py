"""Check the marked word division against the decryption and count words by the strict rule (added 28 Nov 2026,
after the frozen tests). A word with any changed, supplied, dropped or unknown letter ({x/y}), or an unattested or
doubtful word ([?x]), is a hole; a stretch that gives no words ([... extent unknown: x]) is one hole. A word split
between two groups ("LOP-" / "-EZ") is counted once. Number-letter groups (NL) and red runs (RED) are counted apart;
for the red runs the four training runs (L5.26-L5.29) and the 15 held-out runs are also shown apart.
Usage, from this folder: python3 -I scripts/count_marked.py ."""
import re, sys
from pathlib import Path
here = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
TRAIN = {'L5.26', 'L5.27', 'L5.28', 'L5.29'}
for doc in ('DCXXI.6.624.1', 'DCXXI.7.647.1', 'DCXXI.7.657.2'):
    dec = {}
    for l in open(here / f'decryption_{doc}.txt', encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        i, system, d = l.rstrip('\n').split('\t'); dec[i] = (system, d)
    tally = {}; bad = []; holes_list = {}
    for l in open(here / f'marked_{doc}.txt', encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        i, m = l.rstrip('\n').split('\t')
        system = dec[i][0]
        letters = re.sub(r'\[\.\.\. extent unknown: ([^\]]*)\]', r'\1', m)
        letters = re.sub(r'\{([^/]*)/[^}]*\}', r'\1', letters)
        letters = re.sub(r'\[\?([^\]]*)\]', r'\1', letters).replace(' ', '').replace('-', '')
        if letters != dec[i][1]: bad.append(i)
        keys = [system] + (['RED training' if i in TRAIN else 'RED held out'] if system == 'RED' else [])
        for t in re.findall(r'\[\.\.\. extent unknown: [^\]]*\]|\[[^\]]*\]|\S+', m):
            if t.startswith('-') and len(t) > 1:
                continue                       # second half of a split word, counted with its first half
            hole = t.startswith('[') or '{' in t
            for k in keys:
                c = tally.setdefault(k, [0, 0]); c[1 if hole else 0] += 1
                if hole: holes_list.setdefault(k, []).append(t)
    print(f'{doc}: groups {len(dec)}; marks checked against the decryption, mismatches: {bad or "none"}')
    for k in sorted(tally):
        clean, holes = tally[k]
        print(f'  {k}: word places {clean + holes}, clean {clean}, holes {holes}, share {clean / (clean + holes):.3f}')
        print(f'    holes: {" ".join(holes_list.get(k, []))}')
