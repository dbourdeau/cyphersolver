"""Key replay for docs/_replay.py: key.tsv applied to transcription.txt."""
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
        if len(f) > 2 and f[0] != 'sign':
            key[f[0]] = (f[1], f[2])
    units = []
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if re.match(r'[SR]\d\d ', l):
            for s in re.sub(r'\{([^}]*)\}', lambda m: '=' + re.sub(r'\s', '', m.group(1)), l[4:]).split():
                if s[0] == '=':                       # clear text, kept to anchor the alignment
                    units.append((None, s[1:]))
                    continue
                v, kind = key[s]
                if kind != 'null':
                    units.append((s, v))
    return [('r5440', [units])]


def reading():
    s = (HERE / 'reading.md').read_text(encoding='utf-8').split('## Reading')[1].split('## Notes')[0]
    s = re.sub(r' V\. Ill\. S\., a la quale continuamente[^}]*\}', '}', s)   # clear closing words, not in the 58 rows
    s = s.replace('{', '').replace('}', '')
    return {'r5440': ' '.join(s.split())}
