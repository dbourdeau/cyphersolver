"""leoli1495: key.tsv on transcription.txt, compared with the reading in reading.md (docs/_replay.py)."""
import os, re, csv, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
_spec = importlib.util.spec_from_file_location('leoli1495_count', os.path.join(HERE, 'count.py'))
C = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(C)

def mechanical():
    K = C.key(); out = {}
    for lab, raw in C.words():
        if raw[0].startswith('<'):
            w = [(raw[0], None)]
        else:
            w = [(s, None if s.endswith('?') else K.get(s)) for s in C.tokenize(raw)]
        out.setdefault('L' + lab, []).append(w)
    return list(out.items())

def reading():
    """The line-by-line Italian of reading.md: only the cipher words (in «» or as [..]) are kept, in order."""
    txt = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read().split('## Italian, line by line', 1)[1].split('\n## ', 1)[0]
    out = {}
    for ln in txt.splitlines():
        m = re.match(r'^(L\d\d)\. (.*)$', ln)
        if not m: continue
        ws = re.findall(r'«([^»]*)»|(\[\.\.\])', m.group(2))
        parts = [a if a else '[..]' for a, b in ws]
        if parts: out[m.group(1)] = ' '.join(p.replace(' ', '') if not p.startswith('[') or p == '[..]' else p for p in parts)
    return out
