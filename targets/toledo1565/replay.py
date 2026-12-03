"""Adapter for docs/_replay.py: the 1565 Toledo key applied to transcription.txt (no. 247) and transcription_249.txt
(no. 249), against reading.md and read_249.md.

The decode rule is decode.py's: a figure run is what its pattern finds on a line (two or more digits, or the no. 249
signs θ = ll and μ = r); the clear dates (1565, and the day 16 of no. 249) are skipped; a run is read two digits at a
time with the key (figures 12-43, KEY in decode.py = key.json). A figure the transcription brackets ([29]) or marks
struck ([38 struck]) is still a run for decode.py and is kept; the lone digit of 13[3]36 is not a run. A pair with no
key value would be an open code (there is none). Clear text is left out on both sides: the readings give the cipher
in *italics*, so only the italic text is compared, with the notes [ms. *...*] (the manuscript's form) removed. A few
clear words of the manuscript sit inside an italic span of the reading (no. 247 *a iuntar*, written "a Juntar" in
clear; no. 249 *con la*, *la*, *del*, *de*, *más*, *le*): CLEAR_IN_ITALICS lists each, and they are left out of the
reading's side as clear text. No. 247 is read page by page: PARES images p1-p4 are ff.
1r-2v and p5 is the end of f. 2v. The cipher writes no word division, so words are counted over the reading.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json (decode.py KEY, SIGNS)', 'transcription': 'transcription.txt, transcription_249.txt',
           'reading': 'reading.md, read_249.md'}
# (label, italic span as printed, the same span without the manuscript's clear words)
CLEAR_IN_ITALICS = [
    ('f. 2v', 'uienen a iuntar con la armada', 'uienen con la armada'),
    ('no. 249', 'las galeras con la gente a la Goleta', 'las galeras gente a Goleta'),
    ('no. 249', 'respuesta del Maestre', 'respuesta Maestre'),
    ('no. 249', 'forma de ponelle más gente por', 'forma ponelle gente por'),
    ('no. 249', 'pide más de la', 'pide de la'),
    ('no. 249', 'agora le puedo', 'agora puedo'),
]
PAGES = {'p1': 'f. 1r', 'p2': 'f. 1v', 'p3': 'f. 2r', 'p4': 'f. 2v', 'p5': 'f. 2v'}


def _decode():
    """decode.py's KEY, SIGNS, pattern and clear_date, without running its main loop."""
    src = open(os.path.join(HERE, 'decode.py'), encoding='utf8').read().split('\ndef sub(m, line)')[0]
    ns = {}
    exec(compile(src, 'decode.py', 'exec'), ns)
    return ns


D = _decode()


def _runs(fn, label_of):
    out, cur = [], None
    for line in open(os.path.join(HERE, fn), encoding='utf8'):
        line = line.rstrip('\r\n')
        if line.startswith('#'):
            continue
        if line.startswith('=='):
            lab = label_of(line[2:].strip())
            if not out or out[-1][0] != lab:
                out.append((lab, [[]]))
            continue
        for m in D['pat'].finditer(line):
            if D['clear_date'](line, m):
                continue
            for t in m.group(0).split():
                if t in D['SIGNS']:
                    out[-1][1][0].append((t, D['SIGNS'][t]))
                    continue
                for i in range(0, len(t) - 1, 2):
                    g = int(t[i:i + 2])
                    out[-1][1][0].append((t[i:i + 2], D['KEY'].get(g)))
                if len(t) % 2:
                    out[-1][1][0].append((t[-1], None))
    return out


def mechanical():
    return _runs('transcription.txt', lambda p: PAGES[p]) + _runs('transcription_249.txt', lambda p: 'no. 249')


def _italics(text):
    text = re.sub(r'\[ms\. \*[^*]*\*\]', ' ', text)
    return ' '.join(re.sub(r'\s+', ' ', s) for s in re.findall(r'\*([^*]+)\*', text))


def reading():
    text = open(os.path.join(HERE, 'reading.md'), encoding='utf8').read()
    out = {}
    for sec in re.split(r'\n## ', text)[1:]:
        head, _, body = sec.partition('\n')
        if head.startswith('f. '):
            out[head.strip()] = _italics(body)
    t249 = re.sub(r'\n>', '\n', open(os.path.join(HERE, 'read_249.md'), encoding='utf8').read())  # blockquote
    out['no. 249'] = _italics(t249.split('\n## Decipherment in context', 1)[1].split('\n## English summary', 1)[0]
                              .split('Deciphered words in italics', 1)[1].split('\nSpelling as written', 1)[0])
    for label, a, c in CLEAR_IN_ITALICS:
        assert out[label].count(a) == 1, a
        out[label] = out[label].replace(a, c)
    return out
