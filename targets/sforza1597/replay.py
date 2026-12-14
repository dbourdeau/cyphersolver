"""Key replay for R5464 (cart. 1597 no. 164), for docs/_replay.py, and a direct run.

`python replay.py` applies r5464_key_v3.tsv to ctts/r5464_best/tokens_s37split.txt (tokens.txt with the 13 small s37 marks relabelled s37x by size; nothing else changed) and writes
r5464_decryption.txt, one line per detected line, nulls shown as '.'. The four mixed clusters (s07, s29, s37, s55)
decode to their main value; the reading brackets every place where context gives another (declared in POLYPHONY)."""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {'s07': ['t'], 's29': ['p', 's', ''], 's37': ['b', 'n'], 's55': ['e']}
SOURCES = {'key': 'r5464_key_v3.tsv', 'transcription': 'ctts/r5464_best/tokens_s37split.txt', 'reading': 'r5464_reading.md'}
LABEL = 'R5464'


def _key():
    k = {}
    for line in (HERE / 'r5464_key_v3.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        p = line.split('\t')
        k[p[0]] = '' if p[2] == '(null)' else p[2]
    return k


def _lines():
    return [l.split() for l in (HERE / 'ctts' / 'r5464_best' / 'tokens_s37split.txt').read_text(encoding='utf-8').splitlines() if l.strip()]


def mechanical():
    k = _key()
    return [(LABEL, [[(t, k[t]) for t in line if k[t] != ''] for line in _lines()])]


def reading():
    text = (HERE / 'r5464_reading.md').read_text(encoding='utf-8')
    body = text[text.index('## Reading'):text.index('## Translation')]
    lines = [re.sub(r'^\d\d ', '', l) for l in body.splitlines() if re.match(r'\d\d ', l)]
    s = '\n'.join(lines)
    s = re.sub(r'-\n-', '', s).replace('\n', ' ')
    s = re.sub(r'\[\.\.\. (\d+)\]', lambda m: ' '.join(['[...]'] * int(m.group(1))), s)
    return {LABEL: s}


if __name__ == '__main__':
    k = _key()
    out = [f"{i:02d} " + ''.join(k[t] or '.' for t in line) for i, line in enumerate(_lines(), 1)]
    (HERE / 'r5464_decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('lines', len(out), 'signs', sum(len(l) for l in _lines()))
