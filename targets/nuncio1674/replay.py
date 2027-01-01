"""Key replay (docs/_replay.py): key.tsv over the cipher groups of transcription.txt, compared with the bold words of
reading.md. Words are divided; each group is a word. The q-sign n alone is que, inside a word q. {braces} in
transcription.txt are words the writer left in clear; they only anchor the alignment."""
import re, csv, pathlib

H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
KEY = {}
for r in csv.DictReader(open(H / 'key.tsv', encoding='utf-8'), delimiter='\t'):
    KEY[r['sign']] = r['plain'].split()[0]
# other values key.tsv gives a sign (e.g. p/y/j/q e; b u/v; n que/q)
POLYPHONY = {s: v.split('/')[1:] for s, v in KEY.items() if '/' in v}
VAL = {s: v.split('/')[0] for s, v in KEY.items()}
PAGES = {'image 3': 'f1r', 'image 4': 'f1v', 'image 5': 'f2r'}


def mechanical():
    out, cur, words = [], None, []
    for line in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'## (image \d)', line)
        if m:
            if cur: out.append((cur, words))
            cur, words = PAGES[m.group(1)], []
            continue
        if not line or line.startswith('#') or '\t' not in line:
            continue
        text = line.split('\t', 1)[1]
        for tok in re.findall(r'\{[^}]*\}|\S+', text):
            if tok.startswith('{'):
                continue        # clear in the document; reading.md does not bold it
            elif tok == 'n':
                words.append([('n', 'que')])
            else:
                words.append([(c, 'q' if c == 'n' else VAL.get(c)) for c in tok])
    out.append((cur, words))
    return out


def reading():
    t = (H / 'reading.md').read_text(encoding='utf-8')
    res = {}
    for part in re.split(r'\n## ', t)[1:]:
        m = re.match(r'Image (\d)', part)
        if m:
            res[PAGES['image ' + m.group(1)]] = ' '.join(re.findall(r'[*][*](.*?)[*][*]', part, re.S))
    return res
