"""rebuild_jan1717.py: replay the 20 Dec 2026 work on Loc. 00695/05 files 0081 and 0083-0094 (standard library only).

Run from targets/kirchmann1717/:  python3 -I scripts/rebuild_jan1717.py
1. merges reader A and blind reader B (transcriptions/raw_2026-12-20/A, B) by the same rule as verify.py merge():
   agree -> value; one reader doubtful {a|b} and the other's sure value among the options -> that value; otherwise
   {union}; compares with transcriptions/raw_2026-12-20/merged/;
2. applies the image settlements (transcriptions/SETTLE_2026-12-20.tsv) and compares with transcriptions/<page>_settled.tsv;
3. applies keys/R5075_key.tsv unchanged with its cancel rule and compares with decode/<page>.txt.
Conventions of the raw readings: <...> clear words; xN a number struck through with one line; ~N a number crossed out
with heavy strokes by the clerk (a deletion: dropped in the decode); {a|b} undecided; '|| gloss:' an interlinear gloss.
The word count is a separate step: python3 -I scripts/count_reading.py keys/R5075_key.tsv transcriptions
reading/jan1717_runs.tsv glosses/gloss_jan1717.tsv reading/CHECKS_jan1717.tsv
"""
import csv, difflib, re, sys
from pathlib import Path

H = Path(__file__).resolve().parent.parent
RAW = H / 'transcriptions' / 'raw_2026-12-20'
PAGES = '0081L 0081R 0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L 0088R 0089L 0089R 0091R 0092L 0092R 0094L 0094R'.split()


def items(path):
    out = []
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('#'):
            continue
        for m in re.finditer(r'<[^>]*>|\{[^}]*\}|\S+', line.split('||')[0]):
            t = m.group(0)
            if t.startswith('<'):
                out.append(('clear', t[1:-1]))
            elif t != '|' and not t.startswith('('):
                out.append(('tok', t))
    return out


def opts(t):
    return set(t[1:-1].split('|')) if t.startswith('{') else {t}


def merge_page(p):
    A = items(RAW / 'A' / (p + '.txt')); B = items(RAW / 'B' / (p + '.txt'))
    a = [x[1] for x in A if x[0] == 'tok']; b = [x[1] for x in B if x[0] == 'tok']; out = list(a)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if op in ('equal', 'insert'):
            continue
        for k in range(i1, i2):
            m = j1 + (k - i1); bb = b[m] if (op == 'replace' and m < j2) else None; x = a[k]
            if bb is None:
                out[k] = '{%s|?}' % x.strip('{}'); continue
            if x.startswith('{') and not bb.startswith('{') and bb in opts(x):
                out[k] = bb; continue
            if bb.startswith('{') and not x.startswith('{') and x in opts(bb):
                out[k] = x; continue
            u = opts(x) | opts(bb)
            out[k] = '{' + '|'.join(sorted(u)) + '}' if len(u) > 1 else x
    runs, cur, anchor, ti = [], [], '', 0
    for x in A:
        if x[0] == 'clear':
            if cur:
                runs.append((anchor, cur)); cur = []
            anchor = x[1]
        else:
            cur.append(out[ti]); ti += 1
    if cur:
        runs.append((anchor, cur))
    return runs


def load_key(p):
    plain, struck = {}, {}
    for line in open(p, encoding='utf-8'):
        if line.startswith('#') or line.startswith('number'):
            continue
        n, form, val = line.rstrip('\n').split('\t')[:3]
        (struck if form == 'struck' else plain)[int(n)] = val
    return plain, struck


def dec(toks, plain, struck):
    out = []
    for t in toks:
        if t.startswith('~'):
            continue
        if t.startswith('{'):
            out.append('?'); continue
        s = t.startswith('x'); n = int(t[1:] if s else t)
        if s:
            if out:
                out.pop()
            out.append(struck.get(n, '?'))
        else:
            out.append(plain.get(n, '?'))
    return out


def main():
    plain, struck = load_key(H / 'keys' / 'R5075_key.tsv')
    S = {}
    for r in csv.DictReader(open(H / 'transcriptions' / 'SETTLE_2026-12-20.tsv', encoding='utf-8'), delimiter='\t'):
        S[(r['page'], int(r['tok']))] = (r['merged'], r['settled'])
    bad = 0
    for p in PAGES:
        runs = merge_page(p)
        mrows = list(csv.DictReader(open(RAW / 'merged' / (p + '_merged.tsv'), encoding='utf-8'), delimiter='\t'))
        ok_m = [' '.join(t) for _, t in runs] == [r['numbers'] for r in mrows]
        k = 0; settled = []
        for _, toks in runs:
            new = []
            for t in toks:
                if (p, k) in S:
                    assert S[(p, k)][0] == t, (p, k)
                    t = S[(p, k)][1]
                new.append(t); k += 1
            settled.append(new)
        srows = list(csv.DictReader(open(H / 'transcriptions' / (p + '_settled.tsv'), encoding='utf-8'), delimiter='\t'))
        ok_s = [' '.join(t) for t in settled] == [r['numbers'] for r in srows]
        lines = []
        for r, toks in zip(srows, settled):
            o = dec(toks, plain, struck)
            s = ''.join(x if len(x) <= 2 and not x.startswith('[') else ' ' + x + ' ' for x in o)
            lines.append('%s\t%s\t%s' % (r['run_no'], r['anchor_words'], re.sub(' +', ' ', s).strip()))
        ok_d = '\n'.join(lines) + '\n' == (H / 'decode' / (p + '.txt')).read_text(encoding='utf-8')
        n = sum(len(t) for t in settled); nd = sum(1 for t in settled for x in t if x.startswith('{'))
        print('%s groups %d, open after settlement %d: merge %s, settled %s, decode %s'
              % (p, n, nd, 'same' if ok_m else 'DIFFERS', 'same' if ok_s else 'DIFFERS', 'same' if ok_d else 'DIFFERS'))
        bad += (not ok_m) + (not ok_s) + (not ok_d)
    print('all as recorded' if not bad else '%d differences' % bad)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
