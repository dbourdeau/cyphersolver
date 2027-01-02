"""Apply key.tsv to transcription.txt. Writes decryption.txt (what the key gives, nothing corrected) and counts words.tsv; --check compares.
words.tsv, basis: F fixed by a clear text of the time in another telegram, or a printed value; W written over the groups of this telegram at the time;
E the stem is fixed, the ending comes from the sentence; I from the alphabet and the sentence; D the same with the text of the decree;
N name from outside the code; S the key gives other letters; O open. Only F and W are counted."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
POINT = {'full stop': '.', 'comma': ',', 'semicolon': ';'}
WANT = {'1883-02-12': (26, 18, 15), '1883-02-01': (63, 31, 31), '1883-07-14': (47, 26, 23)}
KEY = {r['number']: r for r in csv.DictReader((H / 'key.tsv').open(encoding='utf-8'), delimiter='\t')}


def docs():
    """-> [(id, heading, [item])], item = ('clear', text), ('point', number) or ('word', [(number, value, doubtful)])."""
    out = []
    page = '\n'.join(l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    for block in ('\n' + page).split('\n== ')[1:]:
        head, body = block.split('\n', 1)
        items = []
        for part in re.findall(r'\[[^\]]*\]|[^\[\]]+', body.replace('\n', ' ')):
            if part[0] == '[':
                items.append(('clear', part[1:-1])); continue
            for w in part.split('|'):
                g = [(x.rstrip('?'), KEY.get(x.rstrip('?'), {}).get('value'), x.endswith('?')) for x in re.sub(r'\d{4}=', '', w).split()]   # 1415=1215: the number after = is used
                if g and g[0][1] in POINT:
                    items.append(('point', POINT[g[0][1]]))
                elif g:
                    items.append(('word', g))
        out.append((head.split()[0], head, items))
    return out


def text(w):
    return ''.join(v if v else '[%s]' % n for n, v, _ in w)


def build():
    dec, tot = [], {}
    rows = list(csv.DictReader((H / 'words.tsv').open(encoding='utf-8'), delimiter='\t'))
    for d, head, items in docs():
        ws = [x for k, x in items if k == 'word']; rs = [r for r in rows if r['doc'] == d]
        assert [' '.join(n for n, _, _ in w) for w in ws] == [r['groups'] for r in rs], d
        for w, r in zip(ws, rs):   # a word counted as fixed has only fixed groups
            assert r['basis'] not in 'FWE' or all(KEY[n]['status'] == 'fixed' for n, _, _ in w), r
        ok = [r['basis'] in 'FW' for r in rs]
        sure = [o and not any(q for _, _, q in w) for o, w in zip(ok, ws)]
        tot[d] = (len(rs), sum(ok), sum(sure))
        tot[d + ' more'] = {b: sum(r['basis'] == b for r in rs) for b in 'FWEIDNSO'}
        dec += ['== ' + head, ' '.join(x if k != 'word' else '⟦' + text(x) + '⟧' for k, x in items), '']
    return '\n'.join(dec), tot


if __name__ == '__main__':
    dec, tot = build()
    if '--check' in sys.argv:
        assert (H / 'decryption.txt').read_text(encoding='utf-8') == dec
        assert {k: v for k, v in tot.items() if k in WANT} == WANT, tot
    else:
        (H / 'decryption.txt').write_text(dec, encoding='utf-8')
    for d, v in tot.items():
        print(d, v)
    n, f, s = (sum(tot[d][i] for d in WANT) for i in range(3))
    print('all three: %d of %d cipher words fixed (%.1f%%); %d from the image alone (%.1f%%)' % (f, n, 100 * f / n, s, 100 * s / n))
