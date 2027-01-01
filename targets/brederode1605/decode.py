"""Applies key.tsv to transcription.txt; the output is decryption.txt. python decode.py [--write]

transcription.txt: {..} = in clear; <..> = struck out; | = our division into words; the rest are cipher signs."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
rows = [l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#'][1:]
LET = {}
for r in rows:
    if r[2] == 'letter':
        a, b = map(int, r[0].split('-'))
        for n in range(a, b + 1): LET[n] = r[1]
NAME = {int(r[0]): r[1] if r[2] == 'name' else None for r in rows if r[2] in ('name', 'context', 'open')}
start = lambda: {'back': 0}          # the switch holds to the end of the letter
endword = lambda S: None


def val(u, S):
    n = int(u)
    if n in (577, 578): S['back'] = 24 if n == 577 else 0; return ''
    if n in NAME: return None if NAME[n] is None else '(' + NAME[n] + ')'
    return LET.get(n - S['back'])


def docs():
    out = {}
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('@'): d = out.setdefault(l[1:].split(' ')[0], [])
        elif l and l[0] != '#': d.append(l)
    return {k: '\n'.join(v) for k, v in out.items()}


def parts(text):
    """[('clear', text) | ('word', [signs]) | ('nl', '')] in order"""
    out, w = [], []
    def end():
        if w: out.append(('word', list(w))); w.clear()
    for x in re.findall(r'\{[^}]*\}|<[^>]*>|\||\n|[^\s|{}<>]+', text):
        if x[0] == '{': end(); out.append(('clear', x[1:-1]))
        elif x == '|': end()
        elif x == '\n': out.append(('nl', '')) if not w else None
        elif x[0] != '<': w.append(x)
    end()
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
    o = ['# Output of key.tsv over transcription.txt, nothing corrected. {..} = in clear; <sign> = no sure value in the key.']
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
    f = H / 'decryption.txt'
    if '--write' in sys.argv: f.write_text(text(), encoding='utf-8', newline='\n')
    print(text() + '\ndecryption.txt', 'agrees' if f.read_text(encoding='utf-8') == text() else 'DIFFERS')
