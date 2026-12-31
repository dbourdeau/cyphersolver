"""Radamés: vowels two places, consonants three places, ll one sign. Writes decryption.txt."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def lines(name):
    return [l for l in (HERE / name).read_text(encoding='utf8').splitlines() if l and not l.startswith('#')]


def key():
    return dict(l.split('\t')[:2] for l in lines('key.tsv')[1:])


def mechanical():
    k, out = key(), []
    for l in lines('transcription.txt'):
        doc, body = l.split('\t')
        words = re.findall(r'[a-zñ□]+', re.sub(r'\{[^}]*\}', ' ', body).lower())
        out.append((doc, [[(t, k.get(t, "□")) for t in re.findall('ll|.', w)] for w in words]))
    return out


def reading():
    return {l.split('\t')[0]: re.sub(r'\{[^}]*\}', ' ', l.split('\t')[1]) for l in lines('reading.md') if '\t' in l}


if __name__ == '__main__':
    o = ['# Straight output of key.tsv over transcription.txt, cipher words only, nothing corrected.']
    for doc, words in mechanical():
        o.append(doc + '\t' + ' '.join(''.join(v for _, v in w) for w in words))
    (HERE / 'decryption.txt').write_text('\n'.join(o) + '\n', encoding='utf8', newline='\n')
    print('\n'.join(o))
