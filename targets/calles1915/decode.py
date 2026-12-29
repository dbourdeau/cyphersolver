"""Apply key.tsv to transcription.txt, write the decryptions and readings, and count. Python standard library only.

    python decode.py           writes decryption_<date>.txt (the unedited output of the key) and reading_<date>.md
                               (the cipher words of words.tsv set into the clear text of the sheet)
    python decode.py --check   makes them again, compares, checks words.tsv against the key and the transcription,
                               checks key.tsv against derive_key.py, and prints the counts

A number without a value is shown as "?". { } = in clear on the page, not counted. In a reading, [ ] marks letters that
depart from the key, given by the clear copy of the time (mended), or a word not read ([?] or a word that is a hole)."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
DOCS = {'97 p. 178': '1915-01-30', '97-2 p. 49': '1915-03-17'}
TITLE = {'97 p. 178': 'P. Elías Calles, Douglas, Arizona, to V. Carranza, Veracruz, 30 January 1915',
         '97-2 p. 49': 'P. Elías Calles, Douglas, Arizona, to V. Carranza, Veracruz, 17 March 1915'}
SHELF = {'97 p. 178': 'AHSEDENA XI/481.5/97, vol. 1, PDF p. 178', '97-2 p. 49': 'AHSEDENA XI/481.5/97, vol. 2, PDF p. 49'}
CLEAR = {'97 p. 178': 'p. 177', '97-2 p. 49': 'vol. 2, p. 48'}
# The clear words of the sheets in the readings: the telegraph service lines left out, the rest in ordinary case.
NICE = {'228 DOUGLAS AZ 80/45 MEX GOVT DDX SR V CARRANZA PRIMER JEFE DEL E C VERACRUZ LLEGARON': 'Sr. V. Carranza, Primer Jefe del E. C., Veracruz. Llegaron',
        'CIENTO': 'ciento', 'MANDO': 'mando',
        'YA TOMO MEDIDAS CONDUCENTES RESPETUOSAMENTE EL GRAL P ELIAS CALLES 7.53 P FS.': 'ya tomo medidas conducentes. Respetuosamente, el Gral. P. Elías Calles.',
        '322 DOUGLAS AZ 404-204 GDH AND HR IAW SR V CARRANZA PRIMER JEFE VERACRUZ.': 'Sr. V. Carranza, Primer Jefe, Veracruz.',
        'ESTOY': 'Estoy', 'RESPET EL GENERAL P ELIAS CALLES 10 PG.': 'Respet[uosamente], el General P. Elías Calles.'}


def text(name): return (H / name).read_text(encoding='utf-8')


def rows(name): return list(csv.DictReader([l for l in text(name).splitlines() if l[:1] != '#'], delimiter='\t'))


def key(): return {r['cipher']: r['plain'] for r in rows('key.tsv')}


def source(): return {r['cipher']: r['basis'] for r in rows('key.tsv')}


def body(doc):
    parts = re.split(r'^@(.+)$', text('transcription.txt'), flags=re.M)[1:]
    return '\n'.join(l for l in dict(zip(parts[0::2], parts[1::2]))[doc].strip('\n').split('\n') if l[:1] != '#')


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
            txt.append('{' + NICE.get(p, p) + '}'); continue
        n = len(p.split())
        while n > 0:
            n -= len(W[i]['cipher'].split())
            if W[i]['status'] == 'part': txt[-1] += W[i]['reading']   # the end of a word begun in clear
            else: txt.append(W[i]['reading'])
            i += 1
        assert n == 0, (doc, p)
    return ('# ' + TITLE[doc] + '. ' + SHELF[doc] + '.\n'
            '# { } = in clear on the sheet. Plain words = cipher words as the key gives them. [ ] = letters that depart from the key and\n'
            '# are given by the clear copy of the time (' + CLEAR[doc] + '). The clear words are put in ordinary case and the telegraph\n'
            '# service lines are left out (both are in transcription.txt as on the sheet).' + (' "ocho" + clear CIENTO + "s" is one word, ochocientos.' if doc == '97 p. 178' else '') + '\n\n'
            + ' '.join(txt) + '\n')


def counts(doc):
    K, S, W = key(), source(), [w for w in words(doc) if w['status'] != 'part']
    read = [w for w in W if w['status'] in ('read', 'mended')]
    straight = [w for w in W if w['status'] == 'read']
    old = straight
    doubt = [w for w in read if 'doubtful sign' in w['note']]
    return len(W), len(read), len(straight), len(old), len(doubt)


if __name__ == '__main__':
    import subprocess
    check = '--check' in sys.argv
    if check:
        assert subprocess.run([sys.executable, str(H / 'derive_key.py'), '--check']).returncode == 0, 'key.tsv'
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
            if w['status'] in ('read', 'part'):
                assert o == fold(r) and '[' not in r, (w, o)
            elif w['status'] == 'mended':
                assert o != fold(r) and '[' in r, (w, o)
            else:
                assert w['status'] == 'hole' and '[' in r, w
        c = counts(doc); tot = [a + b for a, b in zip(tot, c)]
        print(f'{doc} ({end}): {len(units(doc))} numbers, {c[0]} cipher words; read {c[1]} ({c[2]} straight from the key, '
              f'{c[1] - c[2]} mended from the clear copy of the time); '
              f'holes {c[0] - c[1]}; from the image alone {c[1] - c[4]}')
    if check:
        print(f'all: {tot[0]} cipher words, read {tot[1]} ({100 * tot[1] / tot[0]:.1f}%), straight from the key {tot[2]}')
