"""Joint transcription: copy 1 lines; a number the two copies give differently is written a|b; decoded text under it."""
import sys,os,re,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from compare import load; from finalkey import table
T=table(); V={g:re.sub(r' \(.*?\)|\[\?\]','',T[g][0]) for g in T if T[g][1] in 'AB'}
DOC={'24jan':['013L','013R','014L'],'25jan':['014R','015L'],'26jan':['022R','023L','023R','024L','024R','025L','025R','026L','026R','027L','027R','028L']}
TOK=re.compile(r'<struck[^>]*>|\{[^}]*\}|[\d?]*\d[\d?]*~?|\?+~?')
a={**load('copies/k1.txt'),**load('copies/k3.txt')}; b={**load('copies/k2.txt'),**load('copies/k4.txt')}
def seq(d,h):
    return [(k,t) for k in sorted(d) if k[0]==h for t in TOK.findall(re.sub(r'\[[^\]]*\]','',re.sub(r'\{([^}]*)\}',lambda m:'{'+m[1].replace('[','(').replace(']',')')+'}',d[k]['C'])))]
isn=lambda t:not t.startswith(('{','<'))
out=sys.argv[1]; tot=same=0
for doc,hs in DOC.items():
    tr=[];de=[]
    for h in hs:
        A=seq(a,h); x=[t.rstrip('~') for _,t in A if isn(t)]; y=[t.rstrip('~') for _,t in seq(b,h) if isn(t)]
        alt=list(x)
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,x,y,False).get_opcodes():
            if op=='replace' and i2-i1==j2-j1:
                for i,j in zip(range(i1,i2),range(j1,j2)): alt[i]=x[i]+'|'+y[j]
            elif op in('replace','delete'):
                for i in range(i1,i2): alt[i]=x[i]+'|-'
        tot+=len(alt); same+=sum('|' not in z for z in alt)
        it=iter(alt); lines={}
        for k,t in A: lines.setdefault(k,[]).append(next(it) if isn(t) else t)
        for k in sorted(lines):
            tr.append('%s-%02d\t%s'%(k[0],k[1],' '.join(lines[k])))
            d=[]
            for t in lines[k]:
                if not isn(t): d.append(t); continue
                c=[V[z] for z in t.split('|') if z in V]; c=list(dict.fromkeys(c))
                d.append('['+t+']' if not c else (c[0] if '|' not in t else '/'.join(c)+'?'))
            de.append('%s-%02d\t%s'%(k[0],k[1],' '.join(d)))
    open(f'{out}/transcription/{doc}.txt','w').write('# a|b: the two copies differ (images 900 pixels wide). {words}: clear text on the line. <struck>: struck out. Line labels: image, half, line.\n'+'\n'.join(tr)+'\n')
    open(f'{out}/decryption/{doc}.txt','w').write('# key.tsv, grades A and B, applied by program. [n]: no value. word?: the two copies of the number differ.\n'+'\n'.join(de)+'\n')
print('groups',tot,'same in both',same)
