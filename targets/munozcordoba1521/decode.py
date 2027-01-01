"""Applies key_ortega.tsv to transcription_ortega.txt; the output is decryption_ortega.txt. python decode.py [--write]

transcription_ortega.txt: {..} = in clear; <..> = struck out; words are parted by spaces, one character is one sign; #..# = a number;
^ = the next letters are raised; = at a line end: the word goes on; (?) = a sign that cannot be read."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
rows = [l.split('\t') for l in (H / 'key_ortega.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#'][1:]
KEY = {r[0]: r[1] if r[2] not in ('context', 'open') else None for r in rows}   # context, open: no sure value, not used
KEY.update({r[0]: '' for r in rows if r[2] == 'null'})
start = dict
endword = lambda S: None


def val(u, S):
    return KEY.get(u)


def docs():
    out = {}
    for l in (H / 'transcription_ortega.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('@'): d = out.setdefault(l[1:].split(' ')[0], [])
        elif l and l[0] != '#': d.append(l)
    return {k: '\n'.join(v) for k, v in out.items()}


def parts(text):
    """[('clear', text) | ('word', [signs]) | ('nl', '')] in order"""
    out, join = [], False
    for x in re.findall(r'\{[^}]*\}|<[^>]*>|\n|(?:\(\?\)|[^\s{}<>])+', text):
        if x[0] == '{': out.append(('clear', x[1:-1]))
        elif x == '\n': out.append(('nl', ''))
        elif x[0] != '<':
            more, y = x.endswith('='), x.replace('^', '').rstrip('=')
            u = ['n' + c for c in y.strip('#')] if y[0] == '#' else re.findall(r'\(\?\)|[^,.]', y)
            if join: next(b for a, b in reversed(out) if a == 'word').extend(u)
            else: out.append(('word', u))
            join = more
    return out


def run():
    """{document: [('clear', text) or ('word', [(sign, value or None), ...]) or ('nl', '')]}"""
    out = {}
    for k, t in docs().items():
        S = start(); out[k] = []
        for a, b in parts(t):
            v = [(u, val(u, S)) for u in b] if a == 'word' else b
            if a == 'word':
                endword(S); v = [x for x in v if x[1] != '']
                if not v: continue
            out[k].append((a, v))
    return out


def text():
    o = ['# Output of key_ortega.tsv over transcription_ortega.txt, nothing corrected. {..} = in clear; <sign> = no sure value in the key.']
    for k, P in run().items():
        o.append('\n@' + k); line = ''
        for a, b in P:
            if a == 'nl': line += '\n'
            elif a == 'clear': line += ' {' + b + '} '
            else: line += ' ' + ''.join(v if v is not None else f'<{u}>' for u, v in b) + ' '
        o.append('\n'.join(' '.join(x.split()) for x in line.split('\n') if x.strip()))
    return '\n'.join(o) + '\n'


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    f = H / 'decryption_ortega.txt'
    if '--write' in sys.argv: f.write_text(text(), encoding='utf-8', newline='\n')
    print(text() + '\ndecryption.txt', 'agrees' if f.read_text(encoding='utf-8') == text() else 'DIFFERS')
