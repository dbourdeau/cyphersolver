"""Adapter for docs/_replay.py: key.tsv applied to solve/tokens.txt, against reading_aligned.txt, run by run.

The rules are solve/measure.py's: key.tsv lines starting '# ' or '#S' are comments (the sign '#' itself is a key
entry); the frame marks 11, -o- and ny are left out; a value ending in '?' is the
key's working value and is used as given. A polyvalent sign ('g/a') takes its first value, the others are declared in
POLYPHONY. A number written /6/ has no letters to compare and counts as an open code, as does a sign or group with no
value. Frame marks are left out except g#, which the reading reads as ha wherever it stands. In the reading, word[?]
keeps its word, [group] and {sign} (no value) are holes, | (frame mark) is dropped, and any other [ ] marks the
reader's departure from the key.
The cipher runs on without word division, so words are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'solve/tokens.txt', 'reading': 'reading_aligned.txt'}
MARK = {'11', '-o-', 'ny'}


def _key():
    key = {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        if line.startswith(('# ', '#S')) or '\t' not in line:
            continue
        k, v = line.rstrip('\n').split('\t')[:2]
        key[k] = v.rstrip('?').replace('_', ' ')
    return key


def _runs(fn, comments=True):
    out, cur = {}, None
    for line in open(os.path.join(HERE, fn), encoding='utf8'):
        if line.startswith('#00'):
            cur = line[1:].strip(); out[cur] = ''; continue
        if cur is None or (comments and line.startswith('# ')):
            continue
        out[cur] += line.strip() + ' '
    return out


KEY = _key()
POLYPHONY = {k: v.split('/')[1:] for k, v in KEY.items() if '/' in v}


def mechanical():
    out = []
    for run, text in _runs(os.path.join('solve', 'tokens.txt'), comments=False).items():
        tk = text.split()
        word = []
        for i, t in enumerate(tk):
            if t in MARK:
                continue
            v = KEY.get(t)
            word.append((t, None if v is None else v.split('/')[0]))
        out.append((run, [word]))
    return out


def reading_runs():
    """-> {run: (text, [(line number in reading_aligned.txt, offset of the line in text)])}. The text is the file's
    lines joined by one space, rewritten without changing its length (so a position in it is a position in the file):
    [?] and | become spaces, {sign} and [group] (a cipher group with no value) become a hole #."""
    groups = {t for v in _runs(os.path.join('solve', 'tokens.txt'), comments=False).values() for t in v.split()}
    out, cur = {}, None
    for n, line in enumerate(open(os.path.join(HERE, 'reading_aligned.txt'), encoding='utf8')):
        line = line.rstrip('\n')
        if line.startswith('#00'):
            cur = line[1:].strip(); out[cur] = ['', []]; continue
        if cur is None or line.startswith('# '):
            continue
        t = line.replace('[?]', '   ').replace('|', ' ')
        t = re.sub(r'\{[^}]*\}', lambda m: ' #'.ljust(len(m.group())), t)
        t = re.sub(r'\[([^\]]*)\]', lambda m: ' #'.ljust(len(m.group())) if m.group(1) in groups else m.group(), t)
        out[cur][1].append((n, len(out[cur][0])))
        out[cur][0] += t + ' '
    return {k: tuple(v) for k, v in out.items()}


def reading():
    return {run: text for run, (text, _) in reading_runs().items()}
