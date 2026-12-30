"""Applies key.json to transcription.txt and compares with decryption.txt. python check.py [--write]"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
S = {'kind': None}
KEY = json.loads((H / 'key.json').read_text(encoding='utf-8'))
S = {'kind': KEY['kind'], 'key': KEY['key']}
STEPS = KEY.get('notices', {})
A25="abcdefghijklmnopqrstuvxyz"; A26="abcdefghijklmnopqrstuvwxyz"
def sub(m):
    m={str(k):v for k,v in m.items()}
    def f(s):
        return ''.join((m[c.lower()].upper() if c.isupper() else m[c.lower()]) if c.lower() in m else c for c in s)
    return f
def shift(k,al=A25): return sub({c:al[(i-k)%len(al)] for i,c in enumerate(al)})
def gron(key,al):
    def f(s):
        o=[];k=0
        for c in s:
            if c.lower() in al:
                r=al[(al.index(c.lower())+key[k%len(key)])%len(al)];o.append(r.upper() if c.isupper() else r);k+=1
            else:o.append(c)
        return ''.join(o)
    return f


def decode(s,ct,o):
    k=s['key'];kind=s['kind']
    parts=re.split(r'(\{[^}]*\})',ct)
    if kind=='map': f=sub(k)
    elif kind=='numbers':
        kk={str(a):b for a,b in k.items()}
        def f(t): 
            w=re.split(r'(\s+—\s+|\s*—\s*|, | {3,})',t)
            return ' '.join(''.join(kk.get(x,x) for x in re.findall(r'\d+|[A-Za-z]+',a)) for a in w)
    elif kind=='shifts': f=sub(dict(zip(o['cipher_alphabet'],A25))) if 'cipher_alphabet' in o else shift(o['shift'],A26 if o['alpha']=='26' else A25)
    elif kind=='rails':
        def f(t): a=''.join(c.lower() for c in t if c.isalpha());return a[0::2]+a[1::2][::-1]
    elif kind=='block':
        def f(t): return ''.join(t[r+c] for r in range(0,len(t)-len(t)%k['block'],k['block']) for c in k['order'])
    elif kind=='revshift':
        g=shift(k['shift'])
        def f(t): return re.sub(r'[A-Za-z]+',lambda m:g(m.group()[::-1].lower()),t)
    elif kind=='forward': f=lambda t:t
    if kind=='gron':
        g=gron(k['steps'],k['alphabet']);return g(ct)
    if kind=='two':
        a,b=ct.split('|');h=sub(k['heading'])
        return ''.join(p if p[:1]=='{' else h(p) for p in re.split(r'(\{[^}]*\})',a))+'| '+sub(k['body'])(b.strip())
    return ''.join(p if p[:1]=='{' else f(p) for p in parts)


def rows(name):
    return [l.split('\t') for l in (H / name).read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#']


def run():
    return [(a, decode(S, b, STEPS.get(a, {}))) for a, b in rows('transcription.txt')]


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    out = '# Straight output of key.json over transcription.txt, nothing corrected. {} = in clear.\n' + ''.join(f'{a}\t{b}\n' for a, b in run())
    f = H / 'decryption.txt'
    if '--write' in sys.argv:
        f.write_text(out, encoding='utf-8', newline='\n')
    print(out + 'decryption.txt', 'agrees' if f.read_text(encoding='utf-8') == out else 'DIFFERS')
