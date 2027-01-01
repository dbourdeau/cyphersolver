"""Applies key.tsv to transcription.txt; the output is decryption.txt. python decode.py [--write]

transcription.txt: {..} = in clear; <..> = struck out; | = our division into words; the rest are cipher signs."""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
rows = [l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#'][1:]
NUM, SIGN, WORD = {}, {}, {}
for r in rows:
    if r[2] == 'number':
        a, b = map(int, r[0].split('-'))
        for n in range(a, b + 1): NUM[str(n)] = r[1]
    elif r[2] == 'sign': SIGN[r[0]] = r[1]
    elif r[2] == 'word': WORD[r[0]] = r[1]
start = dict
endword = lambda S: None


def val(u, S):
    """31.32.o = two numbers and a sign for one letter; w38 = a number for a word; [+] = a party"""
    if u[0] in '[w': return WORD.get(u)
    got = [v for v in ((NUM if x.isdigit() and len(x) == 2 else SIGN).get(x) for x in u.split('.')) if v]
    top = sorted(((got.count(x), x) for x in set(got)), reverse=True)
    return top[0][1] if len(top) == 1 or top and top[0][0] > top[1][0] else None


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
