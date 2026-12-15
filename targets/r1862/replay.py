"""Adapter for docs/_replay.py: decode.py's key applied to tx/groups.txt, against tx/R1862_reading.md, the letter as one run.

The decode rule is decode.py's: one group, one value from its KEY (../r1874/key2.json values with support >= 2 or
confidence >= .8, overridden by key_over.json, minus its _open list); '?' and '^' on a group are dropped; a group KEY
does not list is an open code. The clerk's one-digit slips (key_over.json _slips) are replayed as written, with the
value of the written group: the reading marks the meant value in [ ], so they compare as marked emendations. The line
P2 L22, which the reading leaves out as […], is a hole on both sides, except its last group (6270 'in'), which the
reading reads as the start of 'intero'. Clear text ([CLEAR: ...] in groups.txt, ⟨ ⟩ in
the reading) is left out on both sides: the reading expands its abbreviations. The reading runs in paragraphs that do
not follow the manuscript lines, so the letter is one run. In the reading [5349] etc. (a word-band code with no value)
and […] are holes; [?word] is a doubtful word division or reading, not an emendation, and is compared as plain
letters; any other [x] is a marked emendation. The groups are syllables with no word division, so words are counted
over the reading.
"""
import os, re, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'decode.py (../r1874/key2.json + key_over.json)', 'transcription': 'tx/groups.txt',
           'reading': 'tx/R1862_reading.md'}
UNREAD = ('P2 L22', 13)                    # the first 13 groups of P2 L22; its last, 6270 'in', begins 'intero'


def _key():
    spec = importlib.util.spec_from_file_location('r1862_decode', os.path.join(HERE, 'decode.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.KEY


def mechanical():
    key, word = _key(), []
    for l in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        m = re.match(r'(P\d L\d+[a-z]?):\s*(.*)', l)
        if not m:
            continue
        body = re.sub(r'\[CLEAR:[^\]]*\]', ' ', m.group(2))      # clear text: left out on both sides
        for i, g in enumerate(body.split()):
            g = re.sub(r'[?^]', '', g)
            word.append((g, None if (m.group(1) == UNREAD[0] and i < UNREAD[1]) else key.get(g)))
    return [('R1862', [word])]


def reading():
    t = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    t = t.split('## Reading', 1)[1]
    t = re.split(r'\n## ', t)[0]
    t = re.sub(r'⟨[^⟩]*⟩', ' ', t)                                # clear passages
    t = re.sub(r'\[\d+\]', '#', t)                                  # [5349], vo[51708]lari: open code, a hole
    t = re.sub(r'\[\?([^\]]*)\]', r'\1', t)                       # [?word]: doubtful, not an emendation
    t = t.replace('…', ' ')                                       # the closing ellipsis: end of the cipher
    t = re.sub(r'\[\s*\]', ' # ', t)
    return {'R1862': ' '.join(t.split())}
