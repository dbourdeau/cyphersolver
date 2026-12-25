"""Compare the two readers of the recipe cipher sign by sign, folio side by folio side.
python compare_readers.py [reader2 file]   (reader 1 = recipe_signs.txt)
Reader 2 writes TR for D3 on some leaves and SC/BB for SH: TR=D3 and SC=SH are merged (names of one shape)."""
import re,sys,difflib,collections
V=dict(SQ='a',RI='b',T2='z',TR='d',D3='d',PF='e',FE='f',CV='g',LO='h',CO='i',FL='k',CU='l',OM='m',PO='n',TB='o',AT='p',PB='p',QQ='q',H8='r',BA='s',DT='s',O2='t',HK='u',RC='w',BB='ch',SH='sch',SC='sch')
def words(s):
    out=[]
    s=re.sub(r'\[[^]]*\]|\{[^}]*\}|\([^)]*\)','',s)
    for w in s.split('/'):
        c=[t.rstrip('~?') for t in w.split()]; c=[{'TR':'D3','SC':'SH'}.get(t,t) for t in c if t in V or t in('TR','SC') or t]
        c=[t for t in c if t in V]
        if c: out.append(c)
    return out
def load1(p):
    d=collections.OrderedDict(); n=0
    for l in open(p,encoding='utf8'):
        if l[0]=='#' or '|' not in l: continue
        ref,s=l.split('|')[:2]; ref=ref.strip()
        d.setdefault(ref.split('.')[0],[]).append((ref,words(s)))
    return d
def load2(p):
    d=collections.OrderedDict()
    for l in open(p,encoding='utf8'):
        if l[0]=='#' or '\t' not in l: continue
        a=l.rstrip('\n').split('\t')
        if a[0] in ('7r.1','7r.2','7r.3','7r.4'): continue   # the box, second alphabet
        ws=words(a[1])
        d.setdefault(a[0].split('.')[0],[]).append((a[0],ws))
    return d
dec=lambda c:''.join(V[t] for t in c)
if __name__=='__main__':
    A,B=load1('recipe_signs.txt'),load2(sys.argv[1] if len(sys.argv)>1 else 'recipe_signs_reader2.txt')
    tot=same=0
    for f in A:
        a=[t for _,ws in A[f] for w in ws for t in w]
        if f not in B: print(f,'signs',len(a),'reader 2: none'); continue
        b=[t for _,ws in B[f] for w in ws for t in w]
        m=difflib.SequenceMatcher(None,a,b,autojunk=False); s=sum(x.size for x in m.get_matching_blocks())
        tot+=max(len(a),len(b)); same+=s
        print(f,len(a),len(b),'same',s)
        for op,i,j,k,l in m.get_opcodes():
            if op!='equal': print('   ',dec(a[max(0,i-4):i]),'[',dec(a[i:j]),'|',dec(b[k:l]),']',dec(a[j:j+4]))
    print('compared',tot,'agree',same,'%.1f%%'%(100*same/max(tot,1)))
    allw=[w for f in A for _,ws in A[f] for w in ws]; print('reader 1 words',len(allw),'signs',sum(map(len,allw)))
