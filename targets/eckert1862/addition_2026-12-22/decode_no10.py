"""decode_no10.py: applies key_book10_rebuilt.tsv to transcription/no10_no_print.txt (66 telegrams of Cipher No. 10 with no printed or online text found).

    python targets/eckert1862/addition_2026-12-22/decode_no10.py          write decoded/no10_no_print.txt and decoded/U3.txt
    python targets/eckert1862/addition_2026-12-22/decode_no10.py --check  compare with the files on disk and count the test file

A code word is a word of the printed list (printed_lines.txt), alone or with s, es, d, ed, ing. Plain words that look like
code words are listed one by one in plain_words.tsv. Everything after the signature and its hour word is padding.
One word of No. 9 in a No. 10 telegram (no_print_words.tsv, class no9) takes the value Plum printed.
The five No. 9 telegrams of transcription/no9_no_print.txt are decoded with Plum's No. 9 alone.
Output: word[value]; word[?] = a code word without a value; word(hour)."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: list(csv.DictReader(open(H / f, encoding='utf-8'), delimiter='\t'))
KEY = {r['word']: r for r in rows('key_book10_rebuilt.tsv')}
HOUR = {r['word'].lower(): r['hour'] for r in rows('hours_book10.tsv')}
PRINTED = {w.lower() for l in open(H / 'printed_lines.txt', encoding='utf-8') if not l.startswith('#') for p in l.split() for w in p.split('/')} | set(KEY)
FORMS = {'able': 'abel', 'abbott': 'abbot', 'rabbitt': 'rabbit', 'palerma': 'palermo'}
PLAIN = {}
for r in rows('plain_words.tsv'):
    PLAIN.setdefault(r['telegram'], set()).add(r['word'])
NO9 = {r['word'].lower(): r['meaning'] for r in rows('key_book9_plum_words.tsv')}
NO9_IN = {}  # a word of No. 9 in a No. 10 telegram
for r in rows('no_print_words.tsv'):
    if r['class'] == 'no9':
        NO9_IN.setdefault(r['telegram'], set()).add(r['word'])


def base(w):
    for x in [w, FORMS.get(w, '')] + [w[:-len(e)] for e in ('s', 'es', 'd', 'ed', 'ing') if w.endswith(e)]:
        if x in PRINTED:
            return x
    return ''


def nine():
    t = (H / 'transcription/no9_no_print.txt').read_text(encoding='utf-8'); t = t[t.index('## '):]
    plain = {('16-8438-2', 'Sandy'), ('16-8438-2', 'Panama')}; out = []
    for block in re.split(r'^(?=## )', t, flags=re.M)[1:]:
        name = block.split()[1]
        def sub(m):
            k = m.group(0).lower(); k = k if k in NO9 else k[:-1]
            return f'{m.group(0)}[{NO9[k]}]' if k in NO9 and (name, m.group(0)) not in plain else m.group(0)
        head, _, body = block.partition('\n'); out.append(head + '\n' + re.sub(r'[A-Za-z]+', sub, body))
    return ''.join(out)


def telegrams():
    for b in re.split(r'^## ', (H / 'transcription/no10_no_print.txt').read_text(encoding='utf-8'), flags=re.M)[1:]:
        head, _, text = b.partition('\n')
        yield head.strip(), text.rstrip('\n')


def decode(name, text):
    n = dict(two=0, one=0, pair=0, no9=0, open=0)
    def sub(m):
        w = m.group(0); k = re.sub(r"['’]s?$", '', w.lower()); b = base(k)
        if k in PLAIN.get(name, ()) or not b and k not in HOUR:
            return w
        if k in NO9_IN.get(name, ()):
            n['no9'] += 1; return f'{w}[No. 9: {NO9[k]}]'
        if b in KEY:
            c = KEY[b]['class']; n['two' if c.startswith('two') else 'one' if c.startswith('one') else 'pair'] += 1
            return f"{w}[{KEY[b]['meaning']}]"
        if k in HOUR:
            return f'{w}({HOUR[k]})'
        if k in OPEN:
            n['open'] += 1; return f'{w}[?]'
        return w
    return re.sub(r"[A-Za-z][A-Za-z'’]*", sub, text), n


OPEN = {r['word'] for r in rows('no_print_words.tsv') if r['class'] in ('open', 'ours')}
if __name__ == '__main__':
    out = {}; bad = 0
    want = {r['telegram']: r for r in rows('no_print_readings.tsv')}
    for name, text in telegrams():
        d, n = decode(name, text); out[name] = d; r = want[name]
        w = dict(two=int(r['table_two_or_more']), one=int(r['table_one_telegram']), pair=int(r['table_pair_only']), no9=int(r['by_no9_book']), open=int(r['open']) + int(r['by_us']))
        if n != w:
            bad += 1; print('differs', name, n, w)
    note = '# unedited output of decode_no10.py: word[value], word[?] = code word without a value, word(hour)\n\n'
    files = {'decoded/no10_no_print.txt': note + '\n\n'.join(f'## {k}\n{v}' for k, v in out.items()) + '\n', 'decoded/U3.txt': note + out['19-8899-2'] + '\n', 'decoded/no9_no_print.txt': note + nine()}
    if '--check' in sys.argv:
        for f, t in files.items():
            print(f, 'same' if (H / f).read_text(encoding='utf-8') == t else 'DIFFERENT')
        T = rows('test_held_out.tsv'); c = {k: sum(r['result'] == k for r in T) for k in ('RIGHT', 'WRONG', 'UNPLACED', 'OPEN')}
        print('test:', len({r['telegram'] for r in T}), 'telegrams,', len(T), 'code words, given', len(T) - c['OPEN'], ', right', c['RIGHT'], 'of', c['RIGHT'] + c['WRONG'], 'that can be placed,', c['UNPLACED'], 'not placed')
    else:
        for f, t in files.items():
            (H / f).write_text(t, encoding='utf-8')
    print(len(out), 'telegrams;', bad, 'differ from no_print_readings.tsv')
