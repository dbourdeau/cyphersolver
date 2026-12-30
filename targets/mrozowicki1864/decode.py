"""The stanza as a key: a number is the place of a letter. Writes decryption.txt."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def lines(name):
    return [l for l in (HERE / name).read_text(encoding='utf8').splitlines() if l and not l.startswith('#')]


KEY = {l.split('\t')[0]: re.sub(r'\s', '', l.split('\t')[1]).lower() for l in lines('key.tsv')[1:]}
ALL = ''.join(KEY.values())


def string(s):
    """One cipher string -> [(number, letter or None)]."""
    roman, line, out = '(' in s, 'I', []
    for r, n, other in re.findall(r'\((IV|I+)\)|(\d+)|([a-z])', s):
        if r:
            line = r
        elif other:
            out.append((other, None))
        else:
            t = KEY[line] if roman else ALL
            out.append((f'{line}:{n}' if roman else n, t[int(n) - 1] if int(n) <= len(t) else None))
    return out


def mechanical():
    out = []
    for l in lines('transcription.txt'):
        doc, body = l.split('\t')
        out.append((doc, [string(p) for p in re.sub(r'\{[^}]*\}', '|', body).split('|') if re.search(r'\d', p)]))
    return out


def reading():
    return {l.split('\t')[0]: re.sub(r'\{[^}]*\}', ' ', l.split('\t')[1]) for l in lines('reading.md') if '\t' in l}


if __name__ == '__main__':
    o = ['# Straight output of key.tsv over transcription.txt, one string to a word. ? = no letter of the key.']
    for doc, words in mechanical():
        o.append(doc + '\t' + ' '.join(''.join(v or '?' for _, v in w) for w in words))
    (HERE / 'decryption.txt').write_text('\n'.join(o) + '\n', encoding='utf8', newline='\n')
    print('\n'.join(o))
