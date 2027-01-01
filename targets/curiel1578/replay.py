"""Adapter for docs/_replay.py: key.tsv on transcription.txt, compared with the Spanish of reading.md. Reads data files only."""
import importlib.util, pathlib, re
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('curiel_decode', H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
START = {2: 'b16', 3: 'b23', 4: 'c3', 5: 'c14', 7: 'r8', 8: 'm1'}


def covered(line, start=False):
    """Number of letters that the reading supplies at the end (or the start) of this line, where no sign is seen."""
    m = re.match(r'(\([^)]*\))', WORDS[line]) if start else re.search(r'((?:\([^)]*\)[*\-\s]*)+)$', WORDS[line])
    return len(re.sub(r'[^a-z]', '', m[1].lower())) if m else 0


WORDS = dict(D.rows('words.txt'))


def mechanical():
    out, k = {p: [] for p in range(1, 9)}, 1
    order = {v: p for p, v in START.items()}
    for n, r in D.rows('transcription.txt'):
        k = 6 if n == 'r1' else order.get(n, k)
        if covered(n, True): out[k].append([('[..]', '#' * covered(n, True))])
        for i, t in enumerate(D.tokens(r)):
            if (n, i) == ('b24', 1): out[k].append([('(que)', '###')])      # "por-que (que)do": the clerk wrote que once
            if re.fullmatch(r'\[\d+A\]|\[\.\.\]', t) or D.value(t) == '': continue     # numbers in clear, signs in the binding, punctuation, cancelled signs
            out[k].append([(t, D.value(t))])
        if covered(n): out[k].append([('[..]', '#' * covered(n))])
    return [(f'passage {p}', w) for p, w in out.items()]


def reading():
    t = (H / 'reading.md').read_text(encoding='utf-8').split('<!-- texto -->')[1].split('<!-- /texto -->')[0].replace(' (1)', '')
    out = {}
    for n, s in re.findall(r'\*\[Passage (\d).*?\]\*(.*?)(?=\*\[Passage|\Z)', t, re.S):
        s = re.sub(r'\S*\[\w+\]\S*', lambda m: '[' + re.sub(r'[\[\]]', '', m[0]) + ']', s)   # a word with a bracket is a hole: mark all of it
        out[f'passage {n}'] = re.sub(r'\b\d+\b', '', re.sub(r'\*.*?\*', '', s, flags=re.S))
    return out
