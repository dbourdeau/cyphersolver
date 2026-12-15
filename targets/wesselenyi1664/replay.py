"""Adapter for docs/_replay.py: key.py applied to transcription.txt, against the bold cipher runs of reading.md.

The decode rule is decode.py's: one number, one key.py value (reversed alphabet with vowel homophones). Codes 60 and 64
have no letter value (key.py writes them back as '[60]', '[64]'): they are open codes here, and [60], [64] in the
reading are holes. Line n of transcription.txt (one cipher run per line) is compared with the n-th **bold** run of
reading.md; the clear text between the runs is left out on both sides. The runs have no word division, so words are
counted over the reading. Struck words in ⟦ ⟧ lie in the clear text and are not replayed.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.py', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _key():
    ns = {}
    exec(open(os.path.join(HERE, 'key.py'), encoding='utf8').read(), ns)
    return {k: (None if v.startswith('[') else v) for k, v in ns['KEY'].items()}


def mechanical():
    key, out = _key(), []
    lines = [l.split() for l in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8')
             if l.strip() and not l.startswith('#')]
    for n, toks in enumerate(lines, 1):
        out.append(('run%02d' % n, [[(t, key.get(t)) for t in toks]]))
    return out


def reading():
    t = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    t = t.split('Heading (top centre)')[1].split('## Translation')[0]
    t = re.sub(r'\n>\s*', ' ', t)
    out = {}
    for n, m in enumerate(re.finditer(r'\*\*(.*?)\*\*', t), 1):
        out['run%02d' % n] = re.sub(r'\[\d+\]', ' # ', m.group(1))
    return out
