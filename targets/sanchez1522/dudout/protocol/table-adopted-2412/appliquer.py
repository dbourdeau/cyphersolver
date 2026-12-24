"""appliquer.py : table adoptée + six valeurs de code (du sens seul, donc « ? » : jamais sûres) sur les lectures des deux lecteurs ; compte strict inchangé."""
import re,os,subprocess,sys
S=sys.argv[1]; O=S+'table-adoptee/'  # working folder
D={'R9594':'lot4/R9594','R9603':'lot1/R9603','R9604':'lot1/R9604','R9608':'.','R9609':'lot1/R9609','R9611':'lot1/R9611','R9612':'lot2/R9612','R9614':'table-adoptee/R9614','R9616':'test-table-B/execution/R9616','R9618':'lot2/R9618','R9620':'lot2/R9620','R9623':'lot2/R9623','R9628':'lot3/R9628','R9630':'lot3/R9630','R9631':'lot4/R9631'}
V={'paf':'manda?','xog':'dezi?','mug':'palabra?','pil':'miento?','no':'mucha?','dog':'viniese?'}
# clé : seules les six lignes changent
K=open(O+'key_codes.tsv',encoding='utf-8').read().split('\n'); n=0
for i,l in enumerate(K):
    a=l.split('\t')
    if len(a)==2 and a[0].rstrip('?') in V: K[i]=a[0]+'\t'+V[a[0].rstrip('?')]; n+=1
assert n==6; open(O+'key_six.tsv','w',encoding='utf-8').write('\n'.join(K))
src=open(S+'outils/compte_lot_v9.py',encoding='utf-8').read(); a="H+'/../cle-gelee/key_codes.tsv'"; assert src.count(a)==1
open(O+'compte_lot_v10.py','w',encoding='utf-8').write(src.replace(a,'sys.argv[2]').replace("H+'/etiquette_v5.py'","'%soutils/etiquette_v5.py'"%S))
def fix(w,C):
    if w.startswith('«'): return w
    if '<' in w: return w.replace('·mente','·miento').replace('miento[?]','miento') if 'pil' in C else w
    tail='-' if w.endswith('-') else ''; b=re.sub(r'[{}†]|\[\?\]','',w).rstrip('-'); c=b
    if 'paf' in C: c=re.sub(r'menda','manda',c)
    if 'pil' in C: c=re.sub(r'(?<!lo)mente(s?)$',r'miento\1',c); c=c.replace('offrecmientos','offrecimientos')
    if 'xog' in C: c=c.replace('dezirr','dezir').replace('dezira','dezia')
    if 'mug' in C: c=c.replace('palabla','palabra')
    if 'no' in C: c=c.replace('nuissa','mucha')
    if 'dog' in C: c=c.replace('vimes','viniese')
    hit=(c!=b) or ('paf' in C and b.startswith('manda')) or ('pil' in C and re.search('miento',b)) or ('xog' in C and re.match('dezi[ra]',b)) or ('mug' in C and b.startswith('palabra')) or ('no' in C and re.match('muchas?$',b)) or ('dog' in C and b.startswith('viniese'))
    return c+tail if hit else w
log=open(O+'SIX-VALEURS.tsv','w',encoding='utf-8'); log.write('letter\tline\tcodes\treader\tbefore\tafter\n')
for r,d in D.items():
    q=O+'lettres/'+r; os.makedirs(q,exist_ok=True); sg=open(S+d+'/'+r+'_signs.txt',encoding='utf-8').read(); open(q+'/'+r+'_signs.txt','w',encoding='utf-8').write(sg)
    C={l.split()[0]:{t.rstrip('?') for t in l.split()[1:]}&set(V) for l in sg.splitlines() if l and l[0]!='#'}
    for i in '12':
        os.makedirs(q+'/lecture'+i,exist_ok=True); open(q+'/lecture%s/NOMS.txt'%i,'w',encoding='utf-8').write(open(S+d+'/lecture%s/NOMS.txt'%i,encoding='utf-8').read()); out=[]
        for l in open(S+d+'/lecture%s/LECTURE.txt'%i,encoding='utf-8'):
            l=l.rstrip('\n'); f=l.split(' ',1); c=C.get(f[0])
            if c and len(f)>1:
                if 'xog' in c: f[1]=f[1].replace('dezir r[?]','dezir[?]')
                P=re.findall(r'«[^»]*»\S*|\S+',f[1]); N=[fix(w,c) for w in P] if (r,f[0])!=('R9630','180r.08') else [w.replace('nuissa','mucha') for w in P]
                for x,y in zip(P,N):
                    if x!=y: log.write('\t'.join([r,f[0],','.join(sorted(c)),i,x,y])+'\n')
                l=f[0]+' '+' '.join(N)
            out.append(l)
        open(q+'/lecture%s/LECTURE.txt'%i,'w',encoding='utf-8').write('\n'.join(out)+'\n')
    for nm,k in (('SANS-SIX',O+'key_codes.tsv'),('AVEC-SIX',O+'key_six.tsv')):
        cwd=(S+d) if nm=='SANS-SIX' else q
        if nm=='SANS-SIX':
            cwd=q+'/avant'; os.makedirs(cwd+'/lecture1',exist_ok=True); os.makedirs(cwd+'/lecture2',exist_ok=True); open(cwd+'/'+r+'_signs.txt','w',encoding='utf-8').write(sg)
            for i in '12':
                for z in ('LECTURE','NOMS'): open(cwd+'/lecture%s/%s.txt'%(i,z),'w',encoding='utf-8').write(open(S+d+'/lecture%s/%s.txt'%(i,z),encoding='utf-8').read())
        p=subprocess.run([sys.executable,'-B',O+'compte_lot_v10.py',r,k],cwd=cwd,capture_output=True,text=True); assert p.returncode==0,(r,p.stderr[-600:])
        open(q+'/COMPTE-%s.txt'%nm,'w',encoding='utf-8').write(p.stdout); print(r,nm,[l for l in p.stdout.splitlines() if l.startswith('table B')][0])
