"""make_fills.py: PLAINTEXT_FILLS.tsv under RULE_PAPERS.md point 6. For each hole of the count (work_t/c.txt) the letters of the paper
(clear text and runs) are aligned with those of the plain text of the time; a hole is filled when its word stands there whole (spelling
aside) and the nearest read words before and after it stand next to it (within the letters of the holes between, plus 6). Other places
are decided by hand in ACC (accepted, with the reason) and REJ (left as holes, with the reason). For 0054R-0055R and 0066L-0067R at least half
the letters of the word must also stand in order in the unedited decode there (a name: its code)."""
import difflib,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import find_fills as F, show as S
C=S.C; pl,st=S.pl,S.st; R=F.R
ACC={('0086L','1','<Traite>'):'the code 466 stands there; the struck 203 after the deleted groups cancels it by the rule',('0058L','6','<le Czaar>'):'the number 218 = le Czaar stands there, struck by the clerk',('0083R','2','honnete'):'spelled honnett',('0083R','2','<20>'):'26r. = 20 and 6',('0083R','2','<6>'):'26r. = 20 and 6',('0084L','6','resteroient'):'plain: resteront',('0085L','3','<Traitte>'):'plain: traité',('0086R','2','V.E.'):'plain: V: E:',('0088R','2','loelhoefel'):'section a/ begins here',('0089L','1','<Mr de Printzen>'):'plain: Mr Prince; the code 208 is Mr de Printzen',
('0089L','2','droit'):"after l'etiquette (plain: l'equite)",('0053L','6','raccommoder'):'spelled raccomoder',('0053L','3','dabord'):"d'abord",('0056R','1','fort'):'fort goutée',('0053L','6','<la Suede>'):None,
('0056R','1','soit'):'n\'y / ne before it',('0056R','1','goutee'):'fort goutée',('0056R','5','fidelement'):'spelled fidellement',('0069L','1','sauroit'):'spelled sçauroit',('0069L','5','correspondance'):'spelled Correspondence',
('0069L','5','aigri'):'spelled aiggri',('0069L','8',"<Mr d'Ilgen>"):'plain: Ilgen',('0069R','1','lasseuroit'):"plain: l'assuroit",('0068R','3','conter'):'plain: compter',('0084L','8','gard-'):'garder',('0084R','1','-er'):'garder; the key gives -ir',('0092R','2','comme'):''}
REJ={('0087L','4','de'),('0053L','6','qu'),('0085L','3','arrete'),('0088R','3','elle'),('0088R','3','ete'),('0088R','3','communique'),('0088R','3','en'),('0088R','3','y'),('0088R','3','certain'),('0088R','3','onnete'),('0091R','2','en'),('0091R','2','[?]'),('0096R','5','iours'),
('0053L','5','nous'),('0053L','6','[?]'),('0056R','3','qui'),('0056R','3','sera'),('0069L','1','se'),('0069L','1','retablir'),('0069L','8','me'),('0069L','8','uint'),('0069R','1','netoit'),('0069R','1','deguise'),('0069R','1','et')}
CODE={('0058L','6','<le Czaar>')}   # a name whose code stands there, wrongly struck
G=[('0094L','2','<le Roi de Prusse>','le R. de pr','gloss 0094L'),('0095L','2','<le Roy de Prusse>','le Roy','gloss 0095L'),('0107R','1','withwort','vvithvvort','gloss 0107R')]
T={}
def toks(p,r):
    if p not in T: T[p]={x['run_no']:x['numbers'].split() for x in C.rows(R/f'work_t/{p}_settled.tsv')}
    return T[p][r]
def share(p,r,idx,reading):
    dec=[s for v,_,_ in C.decode(toks(p,r),pl,st) for s in C.syms(v)]; rs,src=[],[]
    for k,(kd,ss,raw) in enumerate(C.parse_reading(reading)): rs+=ss; src+=[k]*len(ss)
    ok=[False]*len(rs)
    for a,b in C.align(dec,rs):
        if a is not None and b is not None and dec[a]==rs[b]: ok[b]=True
    m=[ok[k] for k in range(len(rs)) if src[k]==idx]; return sum(m)/max(1,len(m))
RD={}
for l in open(R/'pkg/reading/papers_runs.tsv',encoding='utf-8'):
    if l[0]=='0': p,r,t=l.rstrip('\n').split('\t'); RD[p,r]=t
def fill(name,pg,pp):
    S_=F.paper(pg);P=F.ptoks(pp);a='';ia=[];b='';ib=[];out=[]
    for i,w in enumerate(S_): q=F.n(w[0]); a+=q; ia+=[i]*len(q)
    for i,w in enumerate(P): q=F.n(w[0]); b+=q; ib+=[i]*len(q)
    M={}
    for x,y,l in difflib.SequenceMatcher(a=a,b=b,autojunk=False).get_matching_blocks():
        for k in range(l): M[x+k]=y+k
    pos={}
    for k,i in enumerate(ia): pos.setdefault(i,[]).append(k)
    for i,w in enumerate(S_):
        if w[4]!='hole': continue
        key=(w[1],w[2],w[0]); ks=pos.get(i,[]); m=[M[k] for k in ks if k in M]
        ok=bool(ks) and len(m)==len(ks) and m==list(range(m[0],m[0]+len(m)))
        def near(d):
            j=i+d;gap=0
            while 0<=j<len(S_) and S_[j][4]=='hole': gap+=len(pos.get(j,[])); j+=d
            if not 0<=j<len(S_): return True
            q=[M[k] for k in pos.get(j,[]) if k in M]
            if len(q)*2<len(pos.get(j,[])) or not q or not m: return False
            return abs((q[-1] if d<0 else q[0])-(m[0] if d<0 else m[-1]))<=gap+7
        note=''
        if key in REJ: dec='hole'
        elif key in ACC and ACC[key] is not None: dec='fill';note=ACC[key]
        elif ok and (near(-1) or near(1)):
            dec='fill'; note='' if near(-1) and near(1) else 'ONE SIDE'
        else: dec='UNDECIDED'
        tw=sorted(set(ib[y] for y in m)); mk='m' if pp[0][:4] in('0054','0055','0066') else 'd'
        if mk=='m' and dec=='fill':
            s=share(w[1],w[2],w[3],RD[w[1],w[2]])
            if s<.5 and key not in CODE: dec='hole';note=f'half-letter test {s:.2f}'
        out.append((w[1],w[2],w[3],w[0],dec,mk,' '.join(dict.fromkeys(P[x][0] for x in tw)),P[tw[0]][1] if tw else '',P[tw[0]][2] if tw else '',note))
    return out
if __name__=='__main__':
    rows=[]
    for n,(pg,pp) in F.PAP.items(): rows+=fill(n,pg,pp)
    for p,r,w,pw,src in G:
        for i,(a,fr,cl) in enumerate(dict(F.CL[p])[r]):
            if a==w and cl=='hole':
                rows=[x for x in rows if not (x[0]==p and x[1]==r and x[2]==i)]; rows.append((p,r,i,w,'fill','g',pw,src,'','')); break
        else: print('gloss word not a hole:',p,r,w)
    MAN={('0083R','2','<6>'):'26r.',('0083R','2','<20>'):'26r.',('0068R','3','conter'):None}
    with open(R/'pkg/reading/PLAINTEXT_FILLS.tsv','w',encoding='utf-8') as f:
        f.write('page\trun\tword_no\tword\tmark\tplain_word\tsource_page\tsource_line\tnote\n')
        for x in rows:
            if x[4]=='fill':
                f.write('\t'.join(map(str,(x[0],x[1],x[2],x[3],x[5],x[6],x[7],x[8],x[9])))+'\n')
                if x[9] or not x[6]: print('FILL',x)
            else: print(x[4],x)
    print(sum(x[4]=='fill' for x in rows),'fills')
