"""Two letters stand for one: the first gives the row, the second the column. Writes decryption.txt."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def lines(name):
    return [l for l in (HERE / name).read_text(encoding='utf8').splitlines() if l and not l.startswith('#')]


def key():
    t = [l.split('\t') for l in lines('key.tsv')]
    return {r + c: v for row in t[1:] for r in row[0] for c, v in zip(t[0][1:], row[1:]) if v != '.'}


def mechanical():
    k, out = key(), []
    for l in lines('transcription.txt'):
        doc, body = l.split('\t')
        words = []
        for run in re.sub(r'\{[^}]*\}', '|', body).split('|'):
            s = re.sub('[^a-z]', '', run.lower())
            if s:
                words.append([(s[i:i + 2], k.get(s[i:i + 2])) for i in range(0, len(s), 2)])
        out.append((doc, words))
    return out


def reading():
    out = {}
    for l in lines('reading.md'):
        if '\t' in l:
            doc, body = l.split('\t')
            out[doc] = re.sub(r'\{[^}]*\}', ' ', body)
    return out


if __name__ == '__main__':
    o = ['# Straight output of key.tsv over transcription.txt, one piece of cipher to a word. ? = the key has no value for the pair.']
    for doc, words in mechanical():
        o.append(doc + '\t' + ' '.join(''.join(v or '?' for _, v in w) for w in words))
    (HERE / 'decryption.txt').write_text('\n'.join(o) + '\n', encoding='utf8', newline='\n')
    print('\n'.join(o))
