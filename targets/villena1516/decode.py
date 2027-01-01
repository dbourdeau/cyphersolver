"""decode.py : applies key.json to transcription.txt, line by line, and writes decryption.txt. Nothing is edited.

value          a sure value of the key          value?      a probable value          <cover>     no value yet
+n +s +r +ia   an ending or syllable, joined to the word before it          *word*      in clear on the page          CAPITALS    graphic signs
(?)            the word on the page is hard to read          [... 5]     paper lost, about so many words"""
import json, re, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
K = json.load(open(os.path.join(HERE, 'key.json'), encoding='utf-8'))['covers']
BY = {s: c for c, e in K.items() for s in [*e.get('spellings', []), c]}
N = collections.Counter(); OTHER = collections.Counter()                         # tokens counted while decoding

def value(w):
    dim = '(?)' if len(w) > 1 and w.endswith('?') else ''; u = w[:-1] if dim else w
    c = BY.get(u) or BY.get(re.sub(r'[\[\]]', '', u))
    N[c or u] += 1
    if c is None: return '<' + u + '>'
    e = K[c]
    if e['grade'] == 'null': return ''
    if e['grade'] == 'open': return '<' + u + '>' + dim
    return e['plain'].replace(' ', '_') + ('?' if e['grade'] == 'probable' else '') + dim

def line(toks, nxt):
    out = []
    for i, t in enumerate(toks):
        if t.startswith('{struck') or t == '{blot}' or t == '‡': continue
        if t.startswith('{lost'): v = '[... ' + t[6:-1] + ']'
        elif t.startswith('{'): v = t[1:-1].split(' ', 1)[1]; OTHER['runs'] += 1; OTHER['signs'] += len(v)
        elif t.startswith('*') or t == '.': v = t; OTHER['clear'] += t != '.'
        elif t.startswith('='): continue                                       # second half of a word broken at the line end
        elif t.endswith('='): v = value(t[:-1].rstrip('?') + next((x[1:] for x in nxt if x.startswith('=')), '') + '?' * t.endswith('?='))
        else: v = value(t)
        if not v: continue
        if v[0] == '-' and out: out[-1] += '+' + v[1:]
        else: out.append(v)
    return ' '.join(out)

def main():
    L = []
    for l in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        m = re.match(r'(\d[LR]?\.\d+)  (.*)', l.rstrip('\n'))
        if m: L.append((m.group(1), re.findall(r'\{[^}]*\}|\S+', m.group(2))))
    out = ['# Output of decode.py: the key applied to the transcription, not edited. ' + __doc__.split('\n\n')[1].replace('\n', '\n# ')]
    for i, (at, toks) in enumerate(L):
        out.append(f'{at}  ' + line(toks, L[i + 1][1] if i + 1 < len(L) else []))
        if i + 1 < len(L) and L[i + 1][0].split('.')[0] != at.split('.')[0]: out.append('')
    open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n'); print(len(L), 'lines written to decryption.txt;', sum(N.values()), 'cover words,', len(N), 'different;', OTHER['runs'], 'runs with', OTHER['signs'], 'graphic signs;', OTHER['clear'], 'words in clear')

if __name__ == '__main__': main()
