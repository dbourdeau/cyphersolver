# compare une cle numerique (nombre valeur) a toutes les cles .tsv/.csv du depot : nombres communs, valeurs egales
import sys,re,subprocess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import norm
K={l.split('\t')[0]:l.split('\t')[1] for l in open(sys.argv[1]) if l[0].isdigit()}
out=[]
for f in open(sys.argv[2]).read().split('\n'):
    if not f: continue
    t=subprocess.run(['git','-C',sys.argv[3],'show','origin/main:'+f],capture_output=True).stdout.decode('utf-8','replace')
    c=e=0
    for l in t.splitlines():
        p=re.split(r'[\t,]',l)
        if p and re.fullmatch("[0-9]+",p[0].strip()) and str(int(p[0])) in K:
            c+=1; e+=any(norm(x)==K[str(int(p[0]))] for x in p[1:] if norm(x))
    if c>=10: out.append((e/c,e,c,f))
print(len(out),'cles avec 10 nombres communs au moins'); [print('%d / %d  %s'%(e,c,f)) for r,e,c,f in sorted(out,reverse=True)[:8]]
