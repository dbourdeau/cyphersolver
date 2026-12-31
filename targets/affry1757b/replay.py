"""Key replay for docs/_replay.py: key.tsv applied to transcription.txt, passage by passage."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    key = {}
    for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        f = l.split('\t')
        if f[0].isdigit():
            key[f[0]] = (f[1], f[2])
    out = []
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('## '):
            out.append((l.split()[1], [[]]))
        elif re.match(r'\d\d  ', l):
            for t in re.findall(r'\d+', re.sub(r'\[\[.*?\]\]', ' ', l[4:])):
                v, s = key[t]
                if s != 'stop':
                    out[-1][1][0].append((t, None if s == 'open' else v))
    return out


def reading():
    out = {}
    for part in re.split(r'\n## ', (HERE / 'reading.md').read_text(encoding='utf-8'))[1:]:
        n = part.split('.')[0]
        if n.isdigit():
            out[n] = ' '.join(part.split('\n', 1)[1].replace("\u00b0", '').replace("'", " ").split())
            out[n] = re.sub('\u2039\u203a(.)', r'[\1]', out[n])                   # the numbers write more here
            out[n] = out[n].replace('\u2039', '[').replace('\u203a', ']')          # letters the reader completes
    return out
