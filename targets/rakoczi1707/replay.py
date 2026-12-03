"""Adapter for docs/_replay.py: the R639 table applied to the fresh image transcription of R902 (tr/), against
R902_reading.md (p. 277 and p. 278 lines 1-9) and the continuous text of R902_p278_reading.md (p. 278 lines 10-18).

The decode rule is measure_tr.py's: the corrected R639 table of decode_tr.py (targets/rakoczi1704/decode_tr.py, plus
212 = Fa, 93 = st) with 89 = Et; an underlined number ('342_') keeps only its first syllable when decode_tr.TRUNC
lists it, and otherwise gives its full value, as in measure_tr.py; the table's nulls give nothing, and so do the
fillers measure_tr.py leaves out (a line-initial group of its LEAD set, a line-final 5xx/6xx group other than
561/562); a number not in the table is an open code. The transcription is taken as written: measure_tr.py's CORR
(context-forced one-figure corrections, listed under "Corrections" in R902_reading.md) is not applied, so each
correction is a difference that the reading marks in [ ]. Its UNREAD groups are holes in the reading ([85],
[224 264 ...]).

Runs: 'p277' (31 lines) and 'p278a' (lines 1-9), against the blockquotes of R902_reading.md; 'p278b' (lines 10-18),
against the first paragraph of "Continuous text" in R902_p278_reading.md (the lines 10-18 of R902_reading.md are
only a summary). Each is one run, because the reading's lines do not follow the cipher lines. In the readings a
number in [ ] is an unread group (a hole, one per number), '(?x)' is a word supplied by context (marked, as [x]),
'…' and '...' stand for groups not given (a hole), and [x] is a marked emendation. The groups are syllables, letters
and words with no word division, so words are counted over the reading.
"""
import os, re, importlib.util as iu

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'DOC_R639_D2752_2752.txt (via ../rakoczi1704/decode_tr.py, decode_tr.py, measure_tr.py)',
           'transcription': 'tr/R902_p277.txt, tr/R902_p278_l01-09.txt, tr/R902_p278_l10-18.txt',
           'reading': 'R902_reading.md, R902_p278_reading.md'}
RUNS = [('p277', 'R902_p277.txt'), ('p278a', 'R902_p278_l01-09.txt'), ('p278b', 'R902_p278_l10-18.txt')]


def _measure():
    sp = iu.spec_from_file_location('rakoczi1707_measure_tr', os.path.join(HERE, 'measure_tr.py'))
    m = iu.module_from_spec(sp); sp.loader.exec_module(m)
    return m


def mechanical():
    mt = _measure()
    key, trunc, lead = mt.key, mt.m.TRUNC, mt.LEAD
    out = []
    for label, f in RUNS:
        word = []
        for n, gs in mt.groups(f):
            for i, g in enumerate(gs):
                d = re.sub(r'\D', '', g)
                filler = (i == 0 and d in lead) or (i == len(gs) - 1 and len(d) == 3 and d[0] in '56'
                                                      and d not in ('561', '562'))
                if filler:
                    word.append((g, '')); continue
                v = trunc[d] if '_' in g and d in trunc else key.get(d)
                word.append((g, v))
        out.append((label, [word]))
    return out


def _clean(line):
    """One reading line: an unread group in [ ] is a hole (one # per number), '(?x)' a supplied word ([x]), '…' and
    '...' a hole of three."""
    line = re.sub(r'\[[\d /]+\]', lambda x: ' ' + '#' * len(re.findall(r'\d+', x.group())) + ' ', line)
    line = re.sub(r'\(\?([^)]*)\)', r'[\1]', line)
    return line.replace('…', ' ### ').replace('...', ' ### ').replace('*', ' ')


def reading():
    """-> {label: text}: the blockquote lines of R902_reading.md under '**p. 277**' and '**p. 278, lines 1-9**', and
    the first paragraph under '## Continuous text' of R902_p278_reading.md."""
    out = {}

    def add(label, line):
        out[label] = (out[label] + ' ' if label in out else '') + _clean(line)

    label = None
    for line in open(os.path.join(HERE, 'R902_reading.md'), encoding='utf8').read().split('\n'):
        line = line.rstrip('\r')
        if line.startswith('**p. 277**'):
            label = 'p277'; continue
        if line.startswith('**p. 278, lines 1-9**'):
            label = 'p278a'; continue
        if line.startswith('**') or line.startswith('## '):
            label = None; continue
        if label and line.startswith('>') and line[1:].strip():
            add(label, line[1:])
    on = False
    for line in open(os.path.join(HERE, 'R902_p278_reading.md'), encoding='utf8').read().split('\n'):
        line = line.rstrip('\r')
        if line.startswith('## Continuous text'):
            on = True; continue
        if on and not line.strip():
            if 'p278b' in out:
                break
            continue
        if on:
            add('p278b', line)
    return out
