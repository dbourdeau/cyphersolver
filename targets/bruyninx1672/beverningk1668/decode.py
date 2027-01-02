"""Apply key.tsv to transcription.txt. Writes decryption.txt and validation.tsv; --check compares them and the counts.
Nothing is corrected here: decryption.txt shows what the key gives, letter for letter."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
A = 'abcdefghiklmnopqrstuwxyz'
WANT = {'1668-04-13': (28, 28), '1668-04-14': (6, 6), '1668-04-17': (24, 22), '1668-04-24': (10, 8), '1668-04-27': (5, 3)}
SLIPS = {('1668-04-17', 'pretfxt'): 'pret[e]xt', ('1668-04-17', 'oe'): 'o[m]'}   # the key gives another word: not counted
BOOK = {r['number']: r['value'] for r in csv.DictReader((H / 'key.tsv').open(encoding='utf-8'), delimiter='\t') if r['number'].isdigit()}


def docs():
    """-> [(id, heading, [item, ...])], item = ('clear', text) or ('word', [(number, setting, value, doubtful), ...])."""
    out = []
    page = '\n'.join(l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    for block in ('\n' + page).split('\n== ')[1:]:
        head, body = block.split('\n', 1)
        items, s = [], None
        for part in re.findall(r'\[[^\]]*\]|[^\[\]]+', body.replace('\n', ' ')):
            if part[0] == '[':
                items.append(('clear', part[1:-1])); continue
            for w in part.split('|'):
                word = []
                for x in w.split():
                    if x.startswith('s='):
                        s = int(x[2:]); continue
                    q, n = x.endswith('?'), x.rstrip('?')
                    v = A[(s - 1 + (int(n) - 28) // 3) % 24] if 28 <= int(n) <= 99 else BOOK.get(n)
                    word.append((n, s, v, q))
                if word:
                    items.append(('word', word))
        out.append((head.split()[0], head, items))
    return out


def text(word):
    return ''.join(v if v else '[%s]' % n for n, _, v, _ in word)


def build():
    dec, val, tot = [], ['# model: nl-modern', '# source: transcription.txt. Token = place in the table after the setting is taken off (1-24), so the 23 settings fall together; word codes are left out.'], {}
    for d, head, items in docs():
        n = r = q = 0
        line = []
        for kind, x in items:
            if kind == 'clear':
                line.append(x); continue
            n += 1
            ok = all(v for _, _, v, _ in x) and (d, text(x)) not in SLIPS
            r += ok; q += ok and any(y[3] for y in x)
            line.append('⟦' + text(x) + '⟧')
            for num, s, v, _ in x:
                val.append('%d\t%s' % ((s - 1 + (int(num) - 28) // 3) % 24 + 1, v) if int(num) < 100 else num + '\t?')
        tot[d] = (n, r, q)
        dec += ['== ' + head, ' '.join(line), '']
    return '\n'.join(dec), '\n'.join(val) + '\n', tot


if __name__ == '__main__':
    dec, val, tot = build()
    if '--check' in sys.argv:
        assert (H / 'decryption.txt').read_text(encoding='utf-8') == dec and (H / 'validation.tsv').read_text(encoding='utf-8') == val
        assert {k: v[:2] for k, v in tot.items()} == WANT, tot
    else:
        (H / 'decryption.txt').write_text(dec, encoding='utf-8'); (H / 'validation.tsv').write_text(val, encoding='utf-8')
    for name, ks in (('letters without decipherment', ['1668-04-14', '1668-04-24', '1668-04-27']), ('all five', list(tot))):
        n, r, q = (sum(tot[k][i] for k in ks) for i in range(3))
        print('%s: %d of %d cipher words (%.1f%%); %d without words doubtful on the image' % (name, r, n, 100 * r / n, r - q))
    print(tot)
