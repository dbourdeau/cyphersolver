"""Apply the key to the seventeen telegrams, count the words, and test the key.

python3 decode.py    reads transcriptions/, key/, reading/words.tsv; writes decode/ and decryption/, and prints the counts and the two tests of the key.

decryption/*.txt is the unedited output of the key: for each group the dictionary entry it stands on, with the form asked
for by the fifth digit or by the form sign that follows. The sentences are in reading/.
"""
import collections, pathlib, re, unicodedata
H = pathlib.Path(__file__).parent
DOCS = [f'b173-103-{n}' for n in (10, 11, 12, 34, 38, 39, 40, 41, 46, 47, 48, 49)] + ['b173-104-06', 'b173-104-18', 'b173-104-24', 'b173-105-60', 'b173-106-03']
# numbers sent in clear
CLEAR = {('b173-104-06', '9304'), ('b173-103-49', '5768'), ('b173-103-49', '14428')} | {(d, '1925') for d in DOCS}
CASE = {'5': 'nom. sg.', '6': 'gen. sg.', '7': 'dat. sg.', '8': 'acc. sg.', '4': 'nom. pl.', '3': 'gen. pl.', '1': 'acc. pl.', '2': 'dat. pl.', '9': 'fem.', '0': 'neut.'}


def table(p):
    rows = [l.split('\t') for l in p.read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
    return [dict(zip(rows[0], r + [''] * (len(rows[0]) - len(r)))) for r in rows[1:]]


IDX = {r['row']: int(r['index']) for r in table(H / 'key/row_order.tsv')}
ENT = {r['base']: r for r in table(H / 'key/entries.tsv')}
FORM = {r['group']: r['meaning'] for r in table(H / 'key/forms.tsv')}
# order of the page labels through the book (KEY.md)
RUN = [str(x) for x in [*range(39, 29, -1), *range(59, 48, -1)]] + [f'{x:02d}' for x in range(9, -1, -1)] + \
      [str(x) for x in [*range(19, 10, -1), *range(70, 60, -1), *range(99, 76, -1), *range(29, 20, -1), *range(48, 39, -1), 10, 20, 60]]


def page(label):
    if not label.isdigit(): return None
    n = int(label)
    if 30 <= n <= 39: return 40 - n
    if 49 <= n <= 59: return 70 - n
    if 0 <= n <= 9: return 31 - n
    if 17 <= n <= 19: return 51 - n
    if n in (15, 16): return '35-36'  # which is which changes from telegram to telegram


def plain(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ')


def decode(doc):
    out, text = [], []
    for t in table(H / f'transcriptions/{doc}.tsv'):
        g = t['token']
        if not re.fullmatch(r'[\d?]{3,6}', g) or (doc, g) in CLEAR:
            text.append(g); continue
        base, tail = (g, '') if len(g) == 3 else (g[:4], g[4:])
        form = ', '.join(CASE.get(c, 'hidden') for c in tail)
        if base in FORM and base not in ENT: word, val = '', FORM[base]
        elif base in ENT: word, val = ENT[base]['entry'], ''
        else: word, val = '', ''
        text.append('{' + (word or (val and '= ' + val) or f'[{g}]') + (f' ({form})' if form else '') + '}')
        lab, row = (base[:2], base[2:]) if len(base) == 4 else ('', '')
        p = page(lab) if lab else None
        out.append([t['page'], t['line'], t['token_index'], g, base, tail, lab, row, str(IDX.get(row, '')), str(p or ''), word, val, t['gloss'], t['gloss_conf']])
    head = 'page line token_index group base form_digit label row row_index page_1937 entry form_sign clerk_word gloss_conf'.replace(' ', '\t')
    (H / f'decode/{doc}.tsv').write_text(head + '\n' + '\n'.join('\t'.join(r) for r in out) + '\n', encoding='utf-8')
    (H / f'decryption/{doc}.txt').write_text(f'# {doc}: unedited output of the key (decode.py). {{dictionary entry (form)}}; [group] = not in the key; the rest is in clear.\n' + ' '.join(text) + '\n', encoding='utf-8')
    return len(out)


def counts():
    n = collections.defaultdict(collections.Counter)
    for w in table(H / 'reading/words.tsv'):
        if w['source'] != 'full stop': n[w['doc']][w['source']] += 1
    tot = collections.Counter()
    for d in DOCS:
        c, holes = n[d], n[d]['probable'] + n[d]['unread']; k = sum(c.values()); tot.update(c)
        print(f'{d}: {k - holes} of {k} cipher words ({1 - holes / k:.3f}); ' + ', '.join(f'{a} {b}' for a, b in sorted(c.items())))
    k = sum(tot.values()); holes = tot['probable'] + tot['unread']
    print(f'all seventeen: {k - holes} of {k} ({(k - holes) / k:.3f}); ' + ', '.join(f'{a} {b}' for a, b in sorted(tot.items())))


def tests():
    pages = collections.defaultdict(list)
    for b, e in ENT.items():
        if not e['offset']: continue
        raw = IDX[b[2:]] - IDX[e['row_1937']]
        q = int(e['page_1937']) + round((int(e['offset']) - raw) / 100)  # page of the 1925 key
        pages[q].append((IDX[b[2:]], int(e['offset'])))
    d = [abs(a[1] - b[1]) for v in pages.values() for a, b in zip(sorted(v), sorted(v)[1:])]
    n = sum(map(len, pages.values()))
    print(f'test 1, pages 1-36: {n} entries on {len(pages)} pages, offsets {min(o for v in pages.values() for _, o in v)} to {max(o for v in pages.values() for _, o in v)}; '
          f'of {len(d)} pairs of neighbours on a page {sum(x <= 2 for x in d)} differ by at most 2')
    # after p. 35 the book is not seen: does the alphabet agree with the order of the groups?
    rest = sorted((RUN.index('15' if b[:2] == '16' else b[:2]), IDX[b[2:]], (plain(e['entry'])[0], '(syllable)' not in e['entry'], re.sub(r'\W.*', '', plain(e['entry']))), b, e['entry'])
                  for b, e in ENT.items() if not e['page_1937'] and len(b) == 4 and b[:2] in RUN)
    bad = [(x[3], x[4], y[3], y[4]) for x, y in zip(rest, rest[1:]) if x[2] > y[2]]
    print(f'test 2, after p. 35: {len(rest)} entries, {len(rest) - 1} steps, {len(bad)} out of alphabetical order: ' + '; '.join(' '.join(b) for b in bad))


if __name__ == '__main__':
    print('groups:', ', '.join(f'{d} {decode(d)}' for d in DOCS)); counts(); tests()
