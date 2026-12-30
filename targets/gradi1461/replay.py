"""Key replay for docs/_replay.py: the key tables applied to the sign lists of all six letters.

R5414 has its own sign labels (key_labels_r5414.tsv); the other five use key_albertoni97_gradi.tsv.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = ['r5391', 'r5568', 'r5574', 'r5459', 'r5460', 'r5414']
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key_albertoni97_gradi.tsv + key_labels_r5414.tsv', 'transcription': 'transcription_r*.txt', 'reading': 'reading_r*.md'}


def table(name):
    rows = [l.split('\t') for l in (HERE / name).read_text(encoding='utf-8').splitlines() if '\t' in l and not l.startswith('# ')]
    return {r[0]: r[1] for r in rows if r[0] not in ('sign', 'label')}


def mechanical():
    out = []
    for doc in DOCS:
        key = table('key_labels_r5414.tsv' if doc == 'r5414' else 'key_albertoni97_gradi.tsv')
        units = []
        for line in (HERE / f'transcription_{doc}.txt').read_text(encoding='utf-8').splitlines():
            if not re.match(r'\d\d ', line):
                continue
            line = line.replace('[hole]', 'HOLE')  # signs lost in the leaf
            toks = re.sub(r'\{[^}]*\}|\[[^\]]*\]', ' ', line[3:]).split()
            if doc == 'r5414' and line.startswith('12'):
                toks = toks[4:]  # h h d d, nulls
            for t in toks:
                t = t if t in key else t.rstrip('?')
                if t == '.' or key.get(t) == '-':
                    continue
                value = key.get(t)
                units.append((t, re.sub(r'[\[\] ]', '', value) if value else None))
        out.append((doc, [units]))
    return out


def reading():
    out = {}
    for doc in DOCS:
        s = (HERE / f'reading_{doc}.md').read_text(encoding='utf-8').split('## Reading')[1]
        s = re.sub(r'(\w)\{-\w+\}', r'[\1]', s)
        s = re.sub(r'\{-\w+\}', '', s)
        s = re.sub(r'\{\+(\w+)\}', r'[\1]', s)
        s = re.sub(r'\{[^}]*\}', ' ', s)
        s = re.sub(r'\[sign = ([^\]]*)\]', lambda m: m.group(1).replace(' ', ''), s)
        # the supplied [et] stands on the lost sign; without this mark the alignment takes the e of 'ordine' for it
        s = s.replace('ordine [et]', 'ordin[e] [et]')
        out[doc] = ' '.join(s.replace('?', '').split())
    return out
