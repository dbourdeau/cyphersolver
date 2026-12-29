"""Apply ../key.tsv (the key of the parent folder) to transcription.txt, write the decryptions and readings, and count. Python standard library only.

    python decode.py           writes decryption_<date>.txt (the unedited output of the key) and reading_<date>.md
                               (the cipher words of words.tsv set into the clear text of the sheet)
    python decode.py --check   makes them again, compares, checks words.tsv against the key and the transcription,
                               checks clear_values.tsv against ../key.tsv, and prints the counts

A number without a value is shown as "?". { } = in clear on the page, not counted. In a reading, [ ] marks letters that
depart from the key, given by the clear copy of the time (mended), or a word not read ([?] or a word that is a hole)."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
DOCS = {'10844 p. 52': '1871-12-28', '10844 pp. 48-49': '1872-01-14', '10844 p. 46': '1872-01-15'}
TITLE = {'10844 p. 52': 'Corona to the Minister of War, Guadalajara, 28 December 1871',
         '10844 pp. 48-49': 'Corona and Vallarta to the Minister of War, Guadalajara, 14 January 1872',
         '10844 p. 46': 'Corona and Vallarta to the Minister of War, Guadalajara, 15 January 1872'}


def text(name): return (H / name).read_text(encoding='utf-8')


def rows(name): return list(csv.DictReader([l for l in text(name).splitlines() if l[:1] != '#'], delimiter='\t'))


def key(): return {r['code']: r['plain'] for r in rows('../key.tsv')}


def source():
    """corona1871 = a value of the letter table made without these telegrams; clear copy = listed in clear_values.tsv."""
    new = {r['cipher'] for r in rows('clear_values.tsv')}
    return {u: 'clear copy' if u in new else 'corona1871' for u in key()}


def body(doc):
    parts = re.split(r'^@(.+)$', text('transcription.txt'), flags=re.M)[1:]
    return dict(zip(parts[0::2], parts[1::2]))[doc].strip('\n')


def segments(doc):
    """[(is_clear, text)] in page order; line ends become spaces, a hyphen at a line end inside clear text joins."""
    s = re.sub(r'-\}\n\{', '', body(doc)).replace('\n', ' ')
    s = re.sub(r'\}\s*\{', ' ', s)
    return [(p[:1] == '{', p[1:-1] if p[:1] == '{' else p) for p in re.split(r'(\{[^}]*\})', s) if p.strip()]


def units(doc): return [u for c, p in segments(doc) if not c for u in p.split()]


def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')


def out(nums, K): return ''.join(fold(K.get(u, '?')) or '?' for u in nums.split())


def decryption(doc):
    K = key()
    return ('# Output of the key, not corrected. { } = in clear on the page. Codes for whole words come out as the word.\n'
            + ' '.join('{' + p + '}' if c else ''.join(fold(K.get(u, '?')) or '?' for u in p.split()) for c, p in segments(doc)) + '\n')


def words(doc): return [w for w in rows('words.tsv') if w['document'] == doc]


def reading(doc):
    W, i, txt = words(doc), 0, []
    for c, p in segments(doc):
        if c:
            txt.append('{' + p + '}'); continue
        n = len(p.split())
        while n > 0:
            n -= len(W[i]['cipher'].split()); txt.append(W[i]['reading']); i += 1
        assert n == 0, (doc, p)
    return ('# ' + TITLE[doc] + '. AHSEDENA XI/481.4/' + doc[:5] + ', PDF ' + doc[6:] + '.\n'
            '# { } = in clear on the sheet. Plain words = cipher words as the key gives them. [ ] = letters that depart from the key and\n'
            '# are given by the clear copy of the time, or [..] = not read. Spelling as enciphered (escurciones, fuersa, Sabedra).\n\n'
            + ' '.join(txt) + '\n')


def counts(doc):
    K, S, W = key(), source(), words(doc)
    read = [w for w in W if w['status'] in ('read', 'mended')]
    straight = [w for w in W if w['status'] == 'read']
    old = [w for w in straight if all(S.get(u) == 'corona1871' for u in w['cipher'].split())]
    doubt = [w for w in read if 'doubtful sign' in w['note']]
    return len(W), len(read), len(straight), len(old), len(doubt)


if __name__ == '__main__':
    check = '--check' in sys.argv
    if check:
        assert all(key().get(r['cipher']) == r['plain'] for r in rows('clear_values.tsv')), 'clear_values.tsv differs from ../key.tsv'
    K = key()
    tot = [0] * 5
    for doc, end in DOCS.items():
        if not check:
            open(H / f'decryption_{end}.txt', 'w', encoding='utf-8', newline='\n').write(decryption(doc))
            open(H / f'reading_{end}.md', 'w', encoding='utf-8', newline='\n').write(reading(doc))
            continue
        assert text(f'decryption_{end}.txt') == decryption(doc), 'decryption differs: ' + end
        assert text(f'reading_{end}.md') == reading(doc), 'reading differs: ' + end
        W = words(doc)
        assert [u for w in W for u in w['cipher'].split()] == units(doc), 'words.tsv does not cover the transcription: ' + doc
        for w in W:
            o, r = out(w['cipher'], K), w['reading']
            if w['status'] == 'read':
                assert o == fold(r) and '[' not in r, (w, o)
            elif w['status'] == 'mended':
                assert o != fold(r) and '[' in r, (w, o)
            else:
                assert w['status'] == 'hole' and '[' in r, w
        c = counts(doc); tot = [a + b for a, b in zip(tot, c)]
        print(f'{doc} ({end}): {len(units(doc))} numbers, {c[0]} cipher words; read {c[1]} ({c[2]} straight from the key, '
              f'{c[3]} of them with values of corona1871 only; {c[1] - c[2]} mended from the clear copy of the time); '
              f'holes {c[0] - c[1]}; from the image alone {c[1] - c[4]}')
    if check:
        print(f'all: {tot[0]} cipher words, read {tot[1]} ({100 * tot[1] / tot[0]:.1f}%), straight from the key {tot[2]}, '
              f'with corona1871 values only {tot[3]}, from the image alone {tot[1] - tot[4]} ({100 * (tot[1] - tot[4]) / tot[0]:.1f}%)')
