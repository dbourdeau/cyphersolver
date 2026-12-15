"""Adapter for docs/_replay.py: key.md applied to transcription.txt, against the bold passages of reading.md.

The decode rule is decode.py's: one sign label, one value from the "Sign labels" table of key.md; `null` gives
nothing; `utinam` (the table's '?') is an open code; a label written 'x?' (shape uncertain) is still looked up. The
word signs and codes give their words (stat = lo Duca de Milano, pec = Cosimo). Clear text ({...}) is left out on both
sides: transcription.txt copies only part of it. The three cipher passages are three runs, labelled by the first page
line of each (f148r.26, f148r.50, f148v.6), because the reading is prose and does not keep the page's lines. In
reading.md the cipher is the **bold** text of the Italian block of each section (the English block is left out);
[utinam] is the open code word, [?] after a word marks one sign of uncertain shape (not an emendation), [x] is a
marked emendation. The cipher runs on without word division, so words are counted over the reading.

Note on what this check can show: transcription.txt names each sign by its key value (a1, a2 ... = a), so the replay
tests the reading against the transcription's labels, not the labels against the page.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.md', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
RUNS = ['f148r.26', 'f148r.50', 'f148v.6']          # first page line of each cipher passage
SECTIONS = {'## f. 148r lines 22-30': 'f148r.26', '## f. 148r lines 48-51': 'f148r.50',
            '## f. 148v lines 4-7': 'f148v.6'}


def _key():
    key, on = {}, False
    for line in open(os.path.join(HERE, 'key.md'), encoding='utf8'):
        if line.startswith('## Sign labels'):
            on = True; continue
        if on and line.startswith('|') and not line.startswith('|---') and not line.startswith('| label'):
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            key[c[0]] = None if c[1] == '?' else '' if c[1].startswith('(') else c[1]
    return key


def _run(ref):
    f, n = ref.split('.')
    best = None
    for r in RUNS:
        rf, rn = r.split('.')
        if rf == f and int(rn) <= int(n):
            best = r
    return best


def mechanical():
    key, out = _key(), {r: [] for r in RUNS}
    for raw in open(os.path.join(HERE, 'transcription.txt'), encoding='utf8'):
        raw = raw.rstrip('\r\n')
        if not raw.strip() or raw.startswith('#'):
            continue
        ref, body = raw.split('\t', 1)
        for tok in re.sub(r'\{[^}]*\}', ' ', body).split():
            lab = tok.rstrip('?')
            if key[lab] == '':
                continue
            out[_run(ref)].append((lab, key[lab]))
    return [(r, [out[r]]) for r in RUNS]


def reading():
    out, label, done = {}, None, False
    for line in open(os.path.join(HERE, 'reading.md'), encoding='utf8'):
        line = line.rstrip('\r\n')
        if line.startswith('## '):
            label, done = SECTIONS.get(line.strip()), False
            continue
        if line.startswith('English'):
            done = True
        if label and not done and line.startswith('>'):
            out[label] = out.get(label, '') + ' ' + line[1:].strip()
    for label, text in out.items():
        bold = ' '.join(re.findall(r'\*\*(.+?)\*\*', text))
        bold = bold.replace('[utinam]', ' # ').replace('[?]', '')
        out[label] = bold
    return out
