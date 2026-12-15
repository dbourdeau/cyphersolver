"""Apply the corrections layer of 1 Dec 2026 (corrections_2026-12-01.tsv) to WAINUT's transcription in memory, re-decode
with the frozen key, check the reading marks as check_marks.py does, and count as the NOTES headline does
(clear words + cipher words read clean or with signs dropped only).  Read-only on trans_final/, reading/, key_final.txt.
decision by Daniel Bourdeau, 1 Dec 2026.

usage (from targets/barlow1807):
  python scripts/corrections_2026-12-01.py            counts before and after, and the affected words
  python scripts/corrections_2026-12-01.py --plain    counts without the layer (must give the 3 Nov 2026 figures)
"""
import re, sys
sys.path.insert(0, 'scripts')
from parse import words

key = dict(l.split('=') for l in open('key_final.txt').read().split())
norm = lambda s: s.lower().replace('v', 'u').replace('j', 'i')
PAGES = ['%02d' % i for i in range(1, 20)]


def load_corr():
    out = []
    for l in open('corrections_2026-12-01.tsv', encoding='utf8'):
        if l.startswith('#') or l.startswith('page\t') or not l.strip():
            continue
        c = l.rstrip('\n').split('\t')
        out.append(dict(page=c[0], word=int(c[1]), pos=int(c[2]), old=c[3], new=c[4].split(','), reading=c[6]))
    return out


def decode(v):
    if all(len(t) > 3 for t in v):
        return '[' + ','.join(v) + ']', 0
    return ''.join(key.get(t, '?') if len(t) <= 3 else '' for t in v), sum(1 for t in v if len(t) > 3)


def run(corr):
    T = dict(clear=0, cipher=0, read=0, doubt=0, clean=0, drops_only=0, changed=0, codes=0)
    fail = 0
    shown = []
    for p in PAGES:
        items = words(open(f'trans_final/p{p}.txt', encoding='utf8').read())
        cw = [list(v) for k, v in items if k == 'C']
        rd = open(f'reading/r{p}.txt', encoding='utf8').read().split()
        before = [decode(v)[0] for v in cw]
        # apply this page's corrections, last position first so earlier indices stay valid
        for c in sorted([c for c in corr if c['page'] == p], key=lambda c: (c['word'], c['pos']), reverse=True):
            v = cw[c['word']]
            if c['old']:
                assert v[c['pos']] == c['old'], (p, c, v)
                v[c['pos']:c['pos'] + 1] = c['new']
            else:
                v[c['pos']:c['pos']] = c['new']
            if c['reading'] != '=':
                rd[c['word']] = c['reading']
            shown.append((p, c['word'], ','.join(cw[c['word']]), before[c['word']], decode(v)[0], rd[c['word']]))
        T['clear'] += sum(1 for k, v in items if k == 'P')
        assert len(cw) == len(rd), (p, len(cw), len(rd))
        for v, r in zip(cw, rd):
            d, inner = decode(v)
            T['codes'] += inner
            if re.fullmatch(r'\[\d{4}(,\d{4})*\]', r):
                T['codes'] += 1
                continue
            T['cipher'] += 1
            if r.startswith('[?'):
                T['doubt'] += 1
                continue
            ch = len(re.findall(r'\{[a-z?]+>[a-z]+\}', r)); dr = len(re.findall(r'\{[a-z?]+>\}', r))
            base = re.sub(r'\{([a-z?]*)>[a-z]*\}', r'\1', r); base = re.sub(r'\[[a-z]+\]', '', base).replace('_', '')
            if norm(base) != norm(d):
                print('UNMARKED DEPARTURE', p, d, r); fail = 1
                continue
            T['read'] += 1
            if ch: T['changed'] += 1
            elif dr: T['drops_only'] += 1
            else: T['clean'] += 1
    return T, shown, fail


def report(name, T):
    tot = T['clear'] + T['cipher']; head = T['clear'] + T['clean'] + T['drops_only']
    print(f"{name}: words {tot} (clear {T['clear']}, cipher {T['cipher']}); cipher words clean {T['clean']}, signs dropped only "
          f"{T['drops_only']}, a letter changed {T['changed']}, doubtful {T['doubt']}; headline (no letter changed) {head}/{tot} = "
          f"{100 * head / tot:.1f}%; read as sense incl. changed letters {T['clear'] + T['read']}/{tot} = {100 * (T['clear'] + T['read']) / tot:.1f}%")


T0, _, f0 = run([])
report('before (WAINUT, 3 Nov 2026)', T0)
if '--plain' in sys.argv:
    sys.exit(f0)
T1, shown, f1 = run(load_corr())
report('after (corrections_2026-12-01.tsv)', T1)
print('affected words (page, word, corrected signs, decode before, decode after, reading):')
for s in shown:
    print('  p%s w%d  %s  %s -> %s  %s' % s)
sys.exit(f0 or f1)
