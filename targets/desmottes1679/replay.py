"""Adapter for docs/_replay.py: key.tsv on the cipher groups, compared with words.txt. The fold [..] is a gap on the cipher
side; its words are in brackets in words.txt. In four places (BREAKS) a whole word stands before a word in the fold that begins
or ends with the same letters; the text is cut there, so that the comparison cannot slip."""
import importlib.util, pathlib
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('desmottes_decode', H / 'scripts' / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'words.txt'}
BREAKS = {'518v.11': (7, 2), '518v.18': (3, 1), '519v.21': (11, 4), '520v.22': (8, 3)}   # line: (groups, words) before the cut


def mechanical():
    out = [[]]
    for ref, row in D.lines():
        g = [(g, v) for g, v, q in row if g[0] != '|' and g not in (',', '.', '?')]
        n = BREAKS.get(ref, (len(g),))[0]
        out[-1] += g[:n]
        if ref in BREAKS: out.append(g[n:])
    return [(f'part {i}', [p]) for i, p in enumerate(out, 1)]


def reading():
    out = [[]]
    for l in (H / 'words.txt').read_text(encoding='utf-8').splitlines():
        if not l or l[0] == '#': continue
        ref, *w = l.split(); n = BREAKS.get(ref, (0, len(w)))[1]
        out[-1] += w[:n]
        if ref in BREAKS: out.append(w[n:])
    return {f'part {i}': ' '.join(p) for i, p in enumerate(out, 1)}
