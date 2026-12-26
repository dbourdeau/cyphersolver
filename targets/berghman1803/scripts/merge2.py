"""merge2.py A B OUT : merge two transcriptions (A keeps word division, clear text and ^gloss lines; B gives alternatives).
Signs differing -> [ab]; differing length -> (a|b); A's own [..] doubts kept; option --gq: every g/q -> [gq]."""
import re,sys,difflib
a_f,b_f,out=sys.argv[1:4]; GQ='--gq' in sys.argv
def toks(t):
    t=t.replace('æ','x').replace('Æ','X')
    body=[l.split('#')[0] for l in t.split('\n') if not l.lstrip().startswith(('^','#'))]
    return [w.replace('ÿ','y').replace('ij','y') for w in re.findall(r'\{([^}]*)\}','\n'.join(body))]
A=open(a_f).read(); wa=toks(A); wb=toks(open(b_f).read())
def plain(w): return re.sub(r'\[([^\]]+)\]',lambda m:m.group(1)[0],re.sub(r'\(([^|)]*)\|[^)]*\)',r'\1',w))
pa=[plain(w).lower() for w in wa]; wbl=[w.lower() for w in wb]
sm=difflib.SequenceMatcher(None,pa,wbl,autojunk=False); new=list(wa)
def mergew(x,y):
    px=plain(x); cap=x[:1].isupper(); x=x[:1].lower()+x[1:] if cap else x; y=y.lower(); px=px.lower()
    if px==y: return (x[:1].upper()+x[1:]) if cap else x
    if len(px)==len(y) and '(' not in x:
        L=re.findall(r'\[[^\]]+\]|.',x); r= ''.join(l if (l[0]=='[' and c in l) or l==c else ('['+(l.strip('[]') if l[0]=='[' else l)+c+']') for l,c in zip(L,y))
        return (r[:1].upper()+r[1:]) if cap and r[0]!='[' else r
    return f'({(px[:1].upper()+px[1:]) if cap else px}|{(y[:1].upper()+y[1:]) if cap else y})'
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='replace':
        if i2-i1==j2-j1:
            for k in range(i2-i1): new[i1+k]=mergew(wa[i1+k],wb[j1+k])
        elif ''.join(pa[i1:i2])==''.join(wb[j1:j2]): pass
        elif len(''.join(pa[i1:i2]))==len(''.join(wb[j1:j2])):
            s=''.join(wb[j1:j2]); pos=0
            for k in range(i1,i2): new[k]=mergew(wa[k],s[pos:pos+len(pa[k])]); pos+=len(pa[k])
        else: print('unmerged',wa[i1:i2],wb[j1:j2])
if GQ: new=[re.sub(r'\[[^\]]*\]|[gq]',lambda m: m.group(0) if m.group(0)[0]=='[' and not set(m.group(0))&set('gq') else '[gq]' if len(m.group(0))==1 else '['+''.join(dict.fromkeys(m.group(0).strip('[]')+'gq'))+']',w) for w in new]
it=iter(new)
outl=[]
for l in A.replace('æ','x').replace('Æ','X').split('\n'):
    if l.lstrip().startswith(('^','#')): outl.append(l); continue
    b,h,c=l.partition('#'); outl.append(re.sub(r'\{[^}]*\}',lambda m:'{'+next(it)+'}',b)+h+c)
res='\n'.join(outl)
open(out,'w').write(f'# merged {a_f} + {b_f} by code/merge2.py{" --gq" if GQ else ""}\n'+res); print(out,len(new))
