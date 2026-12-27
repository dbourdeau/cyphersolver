"""Apply the table to every transcription, write texts/*.decryption.txt and counts.tsv, and check words.tsv.

python targets/diaz1886/second_pass_2026-12-25/count.py          write
python targets/diaz1886/second_pass_2026-12-25/count.py --check  compare only

A word of the reading counts when all its numbers have a value in ../KEY_FROZEN.tsv or a value of state "clerk" in
values.tsv and give the word letter by letter, or through forms.tsv (inflections). { } and everything else is a hole.
"""
import csv, re, sys, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent
CHECK = '--check' in sys.argv
rows = lambda p: list(csv.DictReader(p.read_text(encoding='utf-8').splitlines(), delimiter='\t'))
WRONG = {'6307', '1859'}  # wrong entries of the frozen table (NOTES.md)
KEY = {r['code']: r['plain'] for r in rows(H.parent / 'KEY_FROZEN.tsv') if r['code'] not in WRONG}
KEY.update({r['code']: re.sub(r' \(.*', '', r['word']) for r in rows(H / 'values.tsv') if r['state'] == 'clerk'})
FORMS = {(r['lookup'], ) + (r['word'],) for r in rows(H / 'forms.tsv')}
# garbled in 12.2279.1, right in the same telegram sent again the same day (12.2280.1)
RESENT = {('DLI.12.2279.1', '4056'): '6056', ('DLI.12.2279.1', '466'): '4666'}


def fold(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ñ', 'n~'))
    return re.sub('[^a-z~]', '', s)


def body(doc):
    lines = (H / f'transcriptions/{doc}.txt').read_text(encoding='utf-8').splitlines()
    return [l for l in lines if not l.startswith('#')]


def tokens(lines):
    """The numbers of a sheet in order; verb marks as 3cs, plural marks as gsgs."""
    t = ' '.join(re.sub(r'(?<=[a-zA-Z])-$', '-\x01', l) for l in lines)
    t = re.sub(r'\[p\. \d\]|\bp\. \d\b', '', t)
    t = re.sub(r"quin[- \x01]*tales|quinta[- \x01]*les|qqs|q'[ ]*q'", ' gsgs ', t)
    if 'centavo' in t:  # the letter of 1891: 2.913 = 2913, un centavo = 1cs, 85 cents = 85cs
        t = re.sub(r'(\d)[.,](\d{3})\b(?=[ .-])', r'\1\2', t)
    t = re.sub(r'85 cents?', '85cs', t.replace('un centavo', '1cs'))
    t = re.sub(r'(?<!\d)(\d{1,2})\.? ?cs?\b\.?', r'\1cs', t)
    return re.findall(r'\d+cs|gsgs|\d+_?', re.sub(r'\{\d+\}', '', t))


def reading_words(doc):
    t = (H / f'texts/{doc}.es.txt').read_text(encoding='utf-8').split('\n', 1)[1]
    t = re.sub(r'\([^)]*\)', ' ', ' '.join(re.findall('⟦([^⟦⟧]+)⟧', t)))
    return [fold(w) for w in re.findall(r'[^\W\d_]+', t.replace('E.U.', 'EU'))]


def main():
    words, out, total = {}, ['doc\tcipher_words\tread\tholes\tshare'], [0, 0]
    for r in rows(H / 'words.tsv'):
        words.setdefault(r['doc'], []).append(r)
    for doc, W in words.items():
        T = tokens(body(doc))
        assert [RESENT.get((doc, x), x) for x in T] == [c for r in W for c in r['codes'].split()], doc
        assert reading_words(doc) == [fold(x) for r in W for x in re.findall(r'[^\W\d_]+', r['word'])], doc
        n = holes = 0
        for r in W:
            size = 4 if r['codes'] == '7492' else 1  # one number for "recibida su carta fecha"
            n += size
            if r['hole'] == '1':
                holes += 1
                continue
            c = r['codes'].split()
            ops = [x for x in c if x == 'gsgs' or x.endswith('cs')]
            v = [KEY[x] for x in c if x not in ops]
            lit = fold(''.join(v)) == fold(r['word']) and not ops
            assert lit or (' + '.join(v) + ''.join(' ' + o for o in ops), r['word'].lower()) in FORMS, (doc, r)
        out.append(f'{doc}\t{n}\t{n - holes}\t{holes}\t{(n - holes) / n:.3f}')
        total[0] += n
        total[1] += n - holes
        dec = '\n'.join(re.sub(r'\d+_?', lambda m: f"{m[0]}={KEY[m[0]]}" if m[0] in KEY and len(m[0]) > 2 else m[0] + ('=?' if len(m[0].strip('_')) > 2 or '_' in m[0] else ''), re.sub(r'(?<=\d)[.,](?=\d{3}\b)', '', l) if 'DLI-1' in doc else l) for l in body(doc))
        put(H / f'texts/{doc}.decryption.txt', f'# {doc}: number=value from the table; =? no value. Nothing corrected. cs and quintales marks as written.\n' + dec + '\n')
    out.append(f'ALL\t{total[0]}\t{total[1]}\t{total[0] - total[1]}\t{total[1] / total[0]:.3f}')
    put(H / 'counts.tsv', '\n'.join(out) + '\n')
    print(out[-1])


def put(p, s):
    if CHECK:
        assert p.read_text(encoding='utf-8') == s, p.name
    else:
        p.write_text(s, encoding='utf-8', newline='\n')


main()
