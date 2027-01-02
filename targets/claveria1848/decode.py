"""Apply key A of key.tsv to transcription.txt and write decryption.txt; --check compares. Nothing is corrected."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
KEY = {r['number']: r['value'] for r in csv.DictReader((H / 'key.tsv').open(encoding='utf-8'), delimiter='\t') if r['key'] == 'A' and r['value'] != 'se'}
WRITTEN = {('order2', 'imediato')}   # the margin has "inmediato": not counted


def docs():
    page = '\n'.join(l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    for block in ('\n' + page).split('\n== ')[1:]:
        head, body = block.split('\n', 1); items = []
        for part in re.findall(r'\[[^\]]*\]|[^\[\]]+', body.replace('\n', ' ')):
            if part[0] == '[':
                items.append(('clear', part[1:-1])); continue
            for w in part.split('|'):
                g = [(x.rstrip('?'), KEY.get(x.rstrip('?')), x.endswith('?')) for x in w.split()]
                if g:
                    items.append(('word', g))
        yield head.split()[0], head, items


text = lambda w: ''.join(v or '[%s]' % n for n, v, _ in w)
if __name__ == '__main__':
    out, n, ok, sure = [], 0, 0, 0
    for d, head, items in docs():
        out += ['== ' + head, ' '.join(x if k == 'clear' else '⟦' + text(x) + '⟧' for k, x in items), '']
        for k, x in items:
            if k == 'word':
                good = all(v for _, v, _ in x) and (d, text(x)) not in WRITTEN
                n += 1; ok += good; sure += good and not any(q for _, _, q in x)
    if '--check' in sys.argv:
        assert (H / 'decryption.txt').read_text(encoding='utf-8') == '\n'.join(out) and (n, ok, sure) == (29, 28, 23)
    else:
        (H / 'decryption.txt').write_text('\n'.join(out), encoding='utf-8')
    print('%d of %d cipher words (%.1f%%); %d without a doubtful figure' % (ok, n, 100 * ok / n, sure))
