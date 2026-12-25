"""fusion.py LETTRE UNITE... : COPIE-1 + ARBITRE.tsv -> R*_signs.txt (règles de fusion_r9614.py). Formes hors liste et groupes amputés -> [..] ; biffés ôtés ; cédille -> c."""
import re,sys
W='sanchez-11/copies/'; L=sys.argv[1]; OUT=sys.argv[2]
H={'R9607':('14 May 1522','9/24 ff. 65r-67v'),'R9610':('2 June 1522','9/24 ff. 132r-134r'),'R9633':('1522, undated','9/26 ff. 4r-7v'),'R9636':('30 September - 3 October 1522','9/26 ff. 68r-70v'),'R9639':('15 October 1522','9/26 ff. 111r-115r'),'R9640':('22 October 1522','9/26 ff. 139r-141r'),'R9647':('8 November 1522','9/26 ff. 257r-258v'),'R9651':('8 and 13 November 1522','9/26 ff. 276r-278v')}
J=lambda s:re.findall(r'\{biffé|\[[^\]]*\]\S*|\^\[|\^\]|\S+',s.replace('ç','c'))
out=['# %s = Alonso Sánchez to Charles V, Venice, %s (RAH Salazar %s; DECODE %s).'%(L,H[L][0],H[L][1],L),'# Copied by sign form, blind to the key, by two AI agents; differences settled on the image by a third. Labels: ../sign_table_forms.tsv.','# "=" clear word; "?" doubtful form; [..] unread, cut or not in the table; interlinear additions are placed where they enter the line. Written lines are numbered.']
for u in sys.argv[3:]:
    A={f[0].zfill(2):f for f in (l.rstrip('\n').split('\t') for l in open(W+u+'/ARBITRE.tsv',encoding='utf-8')) if re.match(r'\d+$',f[0])}
    E={l.split(' ')[0].zfill(2):l.rstrip('\n') for l in open(W+u+'/ECARTS.txt',encoding='utf-8') if l.strip()}
    assert set(A)==set(E),(u,set(A)^set(E)); done=set();
    for l in open(W+u+'/c1/COPIE.txt',encoding='utf-8'):
        m=re.match(r'(\d+[rv]\.\d\d)\s*(.*)',l)
        if not m: continue
        r,t=m[1],J(m[2]); orig=t[:]; pos=0; res=[]
        for n,e in sorted(E.items(),key=lambda z:int(z[0])):
            if ' | %s | '%r not in e: continue
            assert A[n][1]==r,(u,n,A[n]); ctx=J(re.search(r'après « ?(.*?) ?»',e)[1]); q=re.search(r'\| 1: (.*?) \| 2: ',e); o=q[1] if q else re.search(r'les deux : (.*?) \| avant',e)[1]; old=[] if o=='(rien)' else J(o)
            for i in range(pos,len(orig)+1):
                if orig[i:i+len(old)]==old and orig[max(0,i-3):i]==ctx: break
            else: raise SystemExit('introuvable '+u+' '+e)
            new=[] if A[n][2].strip()=='(rien)' else J(A[n][2]); res+=orig[pos:i]+new; pos=i+len(old); done.add(n)
        s=' '.join(res+orig[pos:]); assert s.count('{biffé')==len(re.findall(r'(?<=\s)\}',s)),(u,r,s)
        s=re.sub(r'\{biffé.*?\}','',s).replace('^[','').replace('^]',''); s=re.sub(r'\[[^\]]*\]\S*','[..]',s); s=re.sub(r'\s+',' ',s).strip(); s=re.sub(r'(\[\.\.\] )+\[\.\.\]','[..]',s); out.append(r+' '+s)
    assert done==set(A),(u,set(A)-done)
open(OUT,'w',encoding='utf-8').write('\n'.join(out)+'\n')
T={l.split('\t')[0] for l in open('wt-sanchez-11/targets/sanchez1522/sign_table_forms.tsv',encoding='utf-8')}
import collections; toks=[t for l in out[3:] for t in l.split()[1:]]; bad=collections.Counter(t for t in toks if t[0] not in '=[' and t.rstrip('?') not in T|{'ll','dt','#o'} and not re.match(r'[a-z]{2,3}\??$',t))
print(L,len(out)-3,'lignes',len(toks),'jetons ; douteux',sum(t.endswith('?') for t in toks),'; perdus',sum(t[0]=='[' for t in toks),'; hors table',dict(bad))
