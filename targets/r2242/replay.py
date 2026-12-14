"""Adapter for docs/_replay.py: apply.py's key (R1892's 6x6 digit-pair square K and the R2242 word-sign table SIGNS)
applied to transcription_p1.txt, transcription_p3.txt and transcription_p4.txt, against texts/p1_reading.md and
texts/p3_p4_reading.md.

The decode rule is apply.py's tokens(): a pair of digits is looked up in K ('?' after a pair is dropped); a word sign
is looked up in SIGNS, all grades (H, M and I) as apply.py uses them by default; a sign SIGNS does not list, a pair
read '?' and an ink blot have no value; a note in ( ) gives nothing. Page 1 is one run and pages 3 and 4 one run
(p. 3 ends 'ra-', p. 4 begins '-tificatie', and the reading's paragraphs do not follow the cipher lines). In the
readings `[…]` is a hole and `[?word]` (an I-grade sign value) counts as a mark. The digit words run on without word
division, so words are counted over the reading. The interlinear line of p. 4 ('sitteren van grasveld'), which the
reading writes after 'gesonden' as 'de Sitter en van Grasveld', is compared as a run of its own. A pair written
against a note ('43(bottom 3 underlined)') is split from it; apply.py's pattern would take the two as one note. Three
pairs that the reading leaves out as […] after 'die' (24 65 32, 'fen', p. 3 line 7) are a hole on both sides.
"""
import os, re, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'apply.py (K, SIGNS)', 'transcription': 'transcription_p1.txt, transcription_p3.txt, transcription_p4.txt',
           'reading': 'texts/p1_reading.md, texts/p3_p4_reading.md'}
INTERLINEAR = '[de] Sitter en van Grasveld'   # p. 4's interlinear line, which the reading puts after 'gesonden'
UNREAD = [('transcription_p3.txt', ['31', '55', '65', '24', '65', '32', '32', '43'], 3, 6)]   # die[fen]na: the reading's 'die […] natuurlyk'
RUNS = {'p1': (['transcription_p1.txt'], 'texts/p1_reading.md'),
        'p3-p4': (['transcription_p3.txt', 'transcription_p4.txt'], 'texts/p3_p4_reading.md')}


def _apply():
    spec = importlib.util.spec_from_file_location('r2242_apply', os.path.join(HERE, 'apply.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def mechanical():
    a, out, inter = _apply(), [], []
    for label, (files, _) in RUNS.items():
        word = []
        for f in files:
            for line in open(os.path.join(HERE, f), encoding='utf8'):
                line = re.sub(r'(\b[1-6?]{2}\??)\(', r'\1 (', line)        # '43(bottom 3 underlined)': a pair, then a note
                units = [(lab, v) for kind, lab, v in a.tokens(line) if kind != 'note']
                for uf, seq, i, j in UNREAD:
                    labs = [u for u, _ in units]
                    for k in range(len(labs) - len(seq) + 1):
                        if uf == f and labs[k:k + len(seq)] == seq:
                            units[k + i:k + j] = [(u, None) for u, _ in units[k + i:k + j]]
                (inter if line.startswith('(interlinear') else word).extend(units)
        out.append((label, [word]))
    out.append(('p4-interlinear', [inter]))
    return out


def reading():
    out = {}
    for label, (_, f) in RUNS.items():
        t = open(os.path.join(HERE, f), encoding='utf8').read()
        t = t.split('## Reading', 1)[1]
        t = re.split(r'\n## ', t)[0]
        t = ' '.join(t.split())
        if label == 'p3-p4':
            t = t.replace(INTERLINEAR, ' ')
            out['p4-interlinear'] = INTERLINEAR
        out[label] = ' '.join(t.split())
    return out
