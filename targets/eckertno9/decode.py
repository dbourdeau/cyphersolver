"""Decode the telegrams with the key and count what is read.

    python decode.py            writes work/ledger_*.txt, work/decoded_*.txt and work/counts.tsv
    python decode.py --check    makes them again in memory and compares (exit 1 if a file differs)

work/transcription.txt holds the ledger words with marks (see its first lines); work/key.tsv the code words. Standard library only.
After the decode.py of eckertsent1864."""
import csv, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
p = lambda *a: os.path.join(H, *a)
KEY = {r['word'].lower(): r['meaning'] for r in csv.DictReader(open(p('work', 'key.tsv'), encoding='utf-8'), delimiter='\t')}
TOK = re.compile(r'\[([^\]=]+)=([^\]]+)\]|\{([^}|]+)(?:\|([^}]+))?\}(\w*)|([=~!])(\S+)|(\S+)')
COLS = 'words clear code spelled open_code after'.split()


def telegrams():
    out = []
    for l in open(p('work', 'transcription.txt'), encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('#') or not l.strip(): continue
        if l.startswith('@'):
            out.append(dict(zip(('id', 'ledger', 'page', 'item', 'date', 'group', 'head'), [x.strip() for x in l[1:].split('|')]), lines=[]))
        else: out[-1]['lines'].append(l)
    return out


def decode(t):
    n = dict.fromkeys(COLS, 0); plain, coded = [], []
    for m in TOK.finditer(' '.join(t['lines'])):
        a, b, w, form, suf, mark, x, clear = m.groups()
        if a: k = len(a.split()); n['words'] += k; n['spelled'] += k; plain.append(b); coded.append(a)
        elif w: n['words'] += 1; n['code'] += 1; plain.append('[' + KEY[w.lower()] + ']' + ('+' + suf if suf else '')); coded.append((form or w) + suf)
        elif mark == '~': n['after'] += 1; plain.append('(' + x + ')'); coded.append(x)
        elif mark == '!': n['words'] += 1; n['open_code'] += 1; plain.append('<' + x + '?>'); coded.append(x)
        else: n['words'] += 1; n['clear'] += 1; plain.append(x or clear); coded.append(x or clear)
    return n, ' '.join(plain), ' '.join(coded)


def build():
    out, rows, tot = {}, [], {}
    line = lambda name, n: '\t'.join(name + [str(n[c]) for c in COLS] + [str(n['code'] + n['open_code']), f"{n['code'] / (n['code'] + n['open_code']):.3f}"])
    for t in telegrams():
        n, plain, coded = decode(t); g = t['group']
        h = f"\n#T {t['id']} | mssEC {t['ledger']} p. {t['page']} | item {t['item']} | {t['date']} | {t['head']}\n"
        out.setdefault(p('work', f'ledger_{g}.txt'), ['# The words of the ledger, idle words included.\n']).append(h + coded + '\n')
        out.setdefault(p('work', f'decoded_{g}.txt'), ['# [MEANING] = code word with the meaning of the book; +s, +ed, +ing = ending the clerk added; <word?> = open; (word) = idle word. All other words stand in clear.\n']).append(h + plain + '\n')
        rows.append(line([t['id'], g], n))
        for k in (g, 'all'):
            d = tot.setdefault(k, dict.fromkeys(COLS, 0))
            for c in COLS: d[c] += n[c]
    rows += [line([k, ''], tot[k]) for k in ('noclear', 'copy', 'all')]
    out[p('work', 'counts.tsv')] = ['telegram\tgroup\t' + '\t'.join(COLS) + '\tcode_words\tshare_read\n', '\n'.join(rows) + '\n']
    return {f: ''.join(v) for f, v in out.items()}


if __name__ == '__main__':
    bad = 0
    for f, s in build().items():
        if '--check' in sys.argv:
            same = open(f, encoding='utf-8').read() == s; bad += not same
            print('same' if same else 'DIFFERS', os.path.relpath(f, H))
        else: open(f, 'w', encoding='utf-8', newline='\n').write(s)
    if '--check' not in sys.argv: print(open(p('work', 'counts.tsv')).read())
    sys.exit(1 if bad else 0)
