"""Decode the twenty-four telegrams with the key and count what is read.

    python decode.py            writes work/ledger_book*.txt, work/decoded_book*.txt and work/counts.tsv
    python decode.py --check    makes them again in memory and compares (exit 1 if a file differs)

work/transcription.txt holds the ledger words with marks (see its first lines); work/key.tsv the code words.
Words are counted as the ledger writes them. A word after the signature that is no part of the message is not counted.
Python standard library only."""
import csv, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
p = lambda *a: os.path.join(H, *a)
KEY = {}
for r in csv.DictReader(open(p('work', 'key.tsv'), encoding='utf-8'), delimiter='\t'):
    KEY[r['book'], r['word'].lower()] = r['meaning']
TOK = re.compile(r'\[([^\]=]+)=([^\]]+)\]|(\w*)\{([^}|]+)(?:\|([^}]+))?\}(\w*)|([=?~!])(\S+)|(\S+)')


def telegrams():
    out = []
    for l in open(p('work', 'transcription.txt'), encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('#') or not l.strip():
            continue
        if l.startswith('@'):
            f = [x.strip() for x in l[1:].split('|')]
            out.append(dict(zip(('id', 'page', 'image', 'date', 'book', 'head'), f), lines=[]))
        else:
            out[-1]['lines'].append(l)
    return out


def decode(t):
    n = dict(words=0, clear=0, code=0, spelled=0, clear_in_book=0, open_code=0, open_clear=0, after=0)
    plain, coded = [], []
    for m in TOK.finditer(' '.join(t['lines'])):
        a, b, pre, w, form, suf, mark, x, clear = m.groups()
        if a:                                   # spelled by sound or cut in two (may hold a code word)
            k = len(a.split()); n['words'] += k
            c = re.findall(r'\{([^}]+)\}', a)
            for q in c:
                KEY[t['book'], q.lower()]       # must be in the key
            n['code'] += len(c); n['spelled'] += k - len(c)
            plain.append(b); coded.append(re.sub(r'[{}]', '', a))
        elif w:
            v = KEY[t['book'], w.lower()]
            n['words'] += 1; n['code'] += 1
            plain.append(f"{pre}[{v}]{'+' + suf if suf else ''}" if not form else f"[{v}]" + ('+ing' if form.endswith('ing') else '+s' if form.endswith('ies') else ''))
            coded.append((pre + (form or w.split('#')[0]) + suf))
        elif mark == '~':
            n['after'] += 1; plain.append('(' + x + ')'); coded.append(x)
        else:
            n['words'] += 1; coded.append(x or clear)
            if mark in ('?', '!'):
                n['open_code' if mark == '!' else 'open_clear'] += 1; plain.append('<' + x + '?>')
            else:
                n['clear_in_book' if mark == '=' else 'clear'] += 1; plain.append(x or clear)
    return n, ' '.join(plain), ' '.join(coded)


HEAD = ('# [MEANING] = code word, with the meaning written in the code book; +ed, +ing, +s = ending the clerk added;\n'
        '# <word?> = open; (word) = word after the signature, no part of the message. All other words stand in clear.\n')


def build():
    T = telegrams(); out = {}; rows = []; tot = {}
    cols = 'words clear code spelled clear_in_book open_code open_clear after'.split()

    def line(name, n):
        rd = n['words'] - n['open_code'] - n['open_clear']; cw = n['code'] + n['open_code']
        return '\t'.join(name + [str(n[k]) for k in cols] + [str(rd), f"{rd / n['words']:.3f}", str(cw), f"{n['code'] / cw:.3f}" if cw else '',
                                                              f"{(n['code'] + n['spelled']) / n['words']:.3f}"])
    for t in T:
        n, plain, coded = decode(t); b = t['book']
        if b != 'clear':
            h = f"\n#T {t['id']} | p. {t['page']} | item {t['image']} | {t['date']} | Book No. {b} | {t['head']}\n"
            out.setdefault(p('work', f'ledger_book{b}.txt'), ['# The words of the ledger, operator words after the signature included.\n']).append(h + coded + '\n')
            out.setdefault(p('work', f'decoded_book{b}.txt'), [HEAD]).append(h + plain + '\n')
        rows.append(line([t['id'], t['page'], t['image'], t['date'], b], n))
        for g in ('all', 'Book ' + b if b != 'clear' else 'in clear'):
            d = tot.setdefault(g, dict.fromkeys(cols, 0))
            for k in cols: d[k] += n[k]
    rows += [line([g, '', '', '', ''], tot[g]) for g in sorted(tot, key=lambda g: (g == 'all', g))]
    out[p('work', 'counts.tsv')] = ['telegram\tpage\timage\tdate\tbook\t' + '\t'.join(cols) + '\tread\tshare_read\tcode_words\tcode_words_read\tshare_hidden\n', '\n'.join(rows) + '\n']
    return {f: ''.join(v) for f, v in out.items()}


if __name__ == '__main__':
    bad = 0
    for f, s in build().items():
        if '--check' in sys.argv:
            same = open(f, encoding='utf-8').read() == s; bad += not same
            print('same' if same else 'DIFFERS', os.path.relpath(f, H))
        else:
            open(f, 'w', encoding='utf-8').write(s)
    if '--check' not in sys.argv:
        print(open(p('work', 'counts.tsv')).read())
    sys.exit(1 if bad else 0)
