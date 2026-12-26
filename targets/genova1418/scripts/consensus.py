"""Write reading_9.md, reading_10.md, reading_14.md: reader A's words with the grade of the consensus (certain only if certain for A and for B and the same word)."""
import re,sys,pathlib; sys.path.insert(0,__file__.rsplit('/',1)[0])
from count import *
HEAD='''# AGS Estado 1418,%s: reading by sense, consensus of two readers
Words of reader A; no mark = certain for both readers; {x} probable; [x] restored; ‹x› not read; § = code word without value in the key; <...> = written in clear. Readers: reading/A, reading/B. Counts: COUNT.txt.
'''
def go(n,parts,clear=()):
    o=[HEAD%n]
    for p,img,held in parts:
        A=words(H/f'reading/A/{p}.txt'); B=words(H/f'reading/B/{p}.txt'); C=iter(cons(A,B)[0])
        o.append(f'## image {img} ({held})\n')
        for l in open(H/f'reading/A/{p}.txt',encoding='utf-8'):
            a,b=l.rstrip('\n').split('\t',1); s=[]
            for part in re.split(r'(<[^>]*>)',b):
                if part.startswith('<'): s.append(part); continue
                for w in W.findall(part):
                    n0=''.join(c for c in re.sub(r'[§{}\[\]‹›?.,;:/]','',w) if c.isalnum())
                    if not n0 and '‹' not in w: s.append(w); continue
                    g=next(C)[0]; s.append('{'+w+'}' if g=='P' and '{' not in w else w)
            o.append(a+' '+' '.join(s))
        assert next(C,None) is None
        o.append('')
    return o
def clear(f,img):
    return [f'## image {img} (written in clear, no cipher)\n']+[l.rstrip('\n').replace('\t',' ') for l in open(H/f'copies/pass1/{f}.txt',encoding='utf-8')]+['']
def w(n,o): q=H/f'reading_{n}.md'; assert not q.exists(); q.write_text('\n'.join(o),encoding='utf-8')
if __name__=='__main__':
    w(9,go(9,[('9-1',1,'exploration, not measured')]+[(f'9-{i}',i,'held out, measured') for i in (2,3,4,5)]))
    w(10,go(10,[('10-1',1,'exploration, not measured'),('10-2',2,'held out, measured')]))
    c=go(14,[('14-2',2,'held out, measured'),('14-3',3,'held out, measured')])
    w(14,c[:1]+clear('C01',1)+c[1:]+clear('C04',4))
