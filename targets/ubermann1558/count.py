"""Count the enciphered words in transcription.txt. python count.py [-v]
CAPITALS = sign cipher, ‹CAPITALS› = grid cipher; [notes in brackets] and struck words are not counted."""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def count():
    doc, out = None, {}
    for block in re.split(r'(?m)^(?=## )', (HERE / 'transcription.txt').read_text(encoding='utf8')):
        m = re.match(r'## (Cod\. Pal\. germ\. (\d+)) (.*)', block)
        if not m:
            continue
        doc, page = m[2], m[3]
        t = block.split('\n', 1)[1].replace('[?]', '§').replace('‹', '').replace('›', '')
        while re.search(r'\[[^\[\]]*\]', t):
            t = re.sub(r'\[[^\[\]]*\]', ' ', t)
        t = re.sub(r'=\s*\n\s*', '', t).replace('Rx', ' ')
        t = re.sub(r'\([^)]*\)', '', t)
        for w in re.findall(r'[^\s.,+]+', t):
            if re.search(r'[A-ZÄÖÜ]', w[1:] if len(w) > 1 else '') or re.fullmatch(r'[A-Z]', w):
                out.setdefault(doc, []).append((page, w))
    return out


if __name__ == '__main__':
    c = count()
    for d, w in c.items():
        ini = [x for x in w if len(x[1]) == 1]          # initials and N N are not words
        w = [x for x in w if len(x[1]) > 1]
        c[d] = w
        bad = [x for x in w if '§' in x[1]]
        print(f'Cod. Pal. germ. {d}: {len(w)} enciphered words, {len(bad)} unsure {[x[1] for x in bad]}; {len(ini)} single letters left out; pages {len({x[0] for x in w})}')
        if '-v' in sys.argv:
            print(' '.join(x[1] for x in w))
    print('all', sum(map(len, c.values())), 'words')
    print('letters', {d: sum(len(re.sub('[^A-Za-z]', '', x[1])) for x in w) for d, w in c.items()})
