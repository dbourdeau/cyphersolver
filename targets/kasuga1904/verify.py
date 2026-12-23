"""Rebuild the keys and readings from the messages and run the three checks quoted in NOTES.md.
python3 verify.py [--write]     no option: compare with the files; --write: rewrite them
Book 1: messages.txt -> key.tsv, reading_ja.md. Book 2: messages2.txt -> key2.tsv, reading2_ja.md.
"""
import collections, pathlib, random, sys
H = pathlib.Path(__file__).resolve().parent
IROHA = 'イロハニホヘトチリヌルヲワカヨタレソツネナラムウヰノオクヤマケフコエテアサキユメミシヱヒモセス'

def rank(k):
    # wo and o stand together in this book, under wo
    return IROHA.index('ヲ' if k == 'オ' else k)

def load(name):
    out = []
    for l in (H / name).read_text(encoding='utf-8').splitlines():
        if not l.strip() or l[0] == '#': continue
        if l[0] == '@':
            f = [x.strip() for x in l[1:].split('|')]
            out.append(dict(id=f[0], page=f[1], date=f[2], route=f[3], words=f[4], clear=f[5], w=[])); continue
        f = [x.strip() for x in l.split('|')]
        assert len(f) == 5, l
        out[-1]['w'].append(f)
    return out

def norm(c): return c.split('>')[-1].lower()
# spellings of one entry: telegraph variants seen in these papers
VAR = {'enotria': 'enotoria', 'entoria': 'enotoria',
       # seen after the test, one letter off an entry with the same meaning; the spelling of the frozen key is kept
       'ancalat': 'ancalae', 'doriche': 'doliche', 'hantaffe': 'hautaffe', 'menura': 'memura', 'pelador': 'peladon',
       'rytme': 'rythme', 'sanaal': 'sansal', 'accento': 'accents'}
FROZEN = {l.split('\t')[0] for l in (H / 'test-frozen/key_frozen.tsv').read_text(encoding='utf-8').splitlines()[1:]}
def base(m):
    import re
    return re.sub(r'\([^)]*\)$', '', m)

def book(msgs, kfile, rfile, first):
    print(f'\n######## {msgs}')
    M = load(msgs)
    print('== 1. words on the form against words copied (address and signature included)')
    bad = 0
    for m in M:
        if m['words'] == '-': continue
        n = len(m['w']) + 2 + sum(x[0] == '10/25' for x in m['w'])   # GE25: 10/25 must have been counted as two words
        ok = n in [int(x) for x in m['words'].split('/')]   # 45/44: words charged / words sent, as on the form
        bad += not ok
        print(f"{m['id']:6} form {m['words']:>7}  copied {n:>3}  {'ok' if ok else 'DIFFERENT'}")
    print('telegrams that differ:', bad)
    key = collections.OrderedDict()
    for m in M:
        for c, suf, mean, cl, k in m['w']:
            if cl in 'PU': continue
            c = norm(c); c = VAR.get(c, c)
            key.setdefault(c, []).append((base(mean), cl, k, m['id'], suf))
    rows = ['code\tmeaning\tclass\tfirst_kana\tmessages' + ('\tadded' if first else '')]
    for c in sorted(key):
        o = key[c]
        cl = 'G' if any(x[1] == 'G' for x in o) else 'A' if any(x[1] == 'A' for x in o) else 'G?' if any(x[1] == 'G?' for x in o) else 'A?'
        ms = list(collections.OrderedDict.fromkeys(x[0] for x in o))
        rows.append('\t'.join([c, ' / '.join(ms), cl, o[0][2] or '-', ' '.join(collections.OrderedDict.fromkeys(x[3] for x in o))] + ([('frozen' if c in FROZEN else 'after the test')] if first else [])))
    txt = '\n'.join(rows) + '\n'
    if '--write' in sys.argv: (H / kfile).write_text(txt, encoding='utf-8')
    else: print(kfile, 'up to date:', (H / kfile).read_text(encoding='utf-8') == txt)
    out = ['# The messages, code word by code word', '',
           f'Made by verify.py from {msgs}: each code word is replaced by its meaning, in the order of the telegram. '
           '`[?]` marks a meaning that is doubtful. The clear texts of 1904 stand in the same volumes (pages in the messages file); this is not a copy of them.', '']
    for m in M:
        out += [f"## {m['id']}: {m['date']}, {m['route']} ({m['page']})", '',
                ' '.join(x[2] + (' [?]' if x[3].endswith('?') else '') for x in m['w']), '']
    red = '\n'.join(out)
    if '--write' in sys.argv: (H / rfile).write_text(red, encoding='utf-8')
    else: print(rfile, 'up to date:', (H / rfile).read_text(encoding='utf-8') == red)
    n = sum(len(m['w']) for m in M); cw = sum(1 for m in M for x in m['w'] if x[3] not in 'PU')
    if first: print('entries added after the test:', sum(1 for c in key if c not in FROZEN), '; entries of the frozen key gone:', sorted(FROZEN - set(key)))
    print(f'{len(M)} messages, {n} words copied, {cw} code words, {len(key)} different entries;',
          dict(collections.Counter(r.split('\t')[2] for r in rows[1:])))
    print('== 2. entries found in two messages or more')
    multi = {c: o for c, o in key.items() if len({x[3] for x in o}) > 1}
    print(len(multi), 'entries;', 'with more than one wording:')
    for c, o in multi.items():
        ms = list(collections.OrderedDict.fromkeys(x[0] for x in o))
        if len(ms) > 1: print('  ', c, ' / '.join(ms))
    print('== 3. alphabetical order of the code words against iroha order of the meanings')
    rnd = random.Random(1904)
    for name, ok in (('glossed in 1904 (G)', ('G',)), ('aligned by us only (A)', ('A',)), ('both', ('G', 'A'))):
        L = [rank(r.split('\t')[3]) for r in rows[1:] if r.split('\t')[2] in ok and r.split('\t')[3] in IROHA]
        def conc(L):
            c = d = 0
            for i in range(len(L)):
                for j in range(i + 1, len(L)):
                    if L[i] < L[j]: c += 1
                    elif L[i] > L[j]: d += 1
            return c / (c + d), d
        r, d = conc(L); best = 0
        for _ in range(200):
            q = L[:]; rnd.shuffle(q); best = max(best, conc(q)[0])
        print(f'{name}: {len(L)} entries, pairs in order {r:.4f} ({d} pairs out of order); best of 200 shuffles {best:.4f}')
    if first:
        for name, new in (('entries of the frozen key alone', False), ('entries added after the test alone', True)):
            L = [rank(r.split('\t')[3]) for r in rows[1:] if r.split('\t')[2] in 'GA' and r.split('\t')[3] in IROHA and (r.split('\t')[0] not in FROZEN) == new]
            r, d = conc(L); best = 0
            for _ in range(200):
                q = L[:]; rnd.shuffle(q); best = max(best, conc(q)[0])
            print(f'{name}: {len(L)} entries, pairs in order {r:.4f} ({d} out of order); best of 200 shuffles {best:.4f}')
    if not first: return
    # stricter: words read ji under shi, the usual place, instead of under chi, where this book seems to put them
    ji = {'borlasie', 'bijgewit', 'bijou', 'brannte', 'bruellen'}
    L = [rank('シ' if r.split('\t')[0] in ji else r.split('\t')[3]) for r in rows[1:] if r.split('\t')[2] == 'G' and r.split('\t')[3] in IROHA]
    r, d = conc(L); best = 0
    for _ in range(200):
        q = L[:]; rnd.shuffle(q); best = max(best, conc(q)[0])
    print(f'glossed in 1904 (G), ji under shi: {len(L)} entries, pairs in order {r:.4f} ({d} out of order); best of 200 shuffles {best:.4f}')
    print('entries out of place:')
    seq = [(r.split('\t')[0], r.split('\t')[1], rank(r.split('\t')[3])) for r in rows[1:] if r.split('\t')[3] in IROHA and r.split('\t')[3] != '-']
    for i in range(1, len(seq) - 1):
        a, b, c = seq[i - 1][2], seq[i][2], seq[i + 1][2]
        if a <= c and not a <= b <= c: print('  ', seq[i][0], seq[i][1])

if __name__ == '__main__':
    book('messages.txt', 'key.tsv', 'reading_ja.md', True)
    book('messages2.txt', 'key2.tsv', 'reading2_ja.md', False)
