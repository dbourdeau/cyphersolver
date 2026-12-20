"""cmp1808.py consolidated_key.tsv : decode the three 1808 St Petersburg letters with
(a) 1808 HIGH table, (b) Berlin strong key, (c) Berlin strong + 1808 HIGH fill-in, (d) Berlin strong+single+1808 HIGH.
Score with mesure_fr.py (LCS precision, 200 permuted controls, seed 1808)."""
import sys,csv,subprocess,os
sys.path.insert(0,'.')
from common import T,load_key
B=T+'bourdeaux1808/dudout/inv319-fr/'
M=B+'scripts/mesure_fr.py'
LET=[('N05 (1808 train)','transcriptions/N05-chiffre.txt','clairs/N05-clair.txt'),
     ('N09 (1808 train)','transcriptions/N09-chiffre.txt','clairs/N09-clair.txt'),
     ('N10/L557 (1808 held out)','transcriptions/L319-0557-chiffre.txt','clairs/L319-0557-clair.txt')]
src=sys.argv[1]
R=list(csv.DictReader(open(src,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
H={c:v[0] for c,v in load_key(T+'bourdeaux1808/key.tsv').items()}
def keyfile(name,D):
    p='../data/k1808_%s.tsv'%name
    with open(p,'w',encoding='utf-8') as f:
        f.write('code\tvaleur\n')
        for c,v in D.items(): f.write('%s\t%s\n'%(c,v))
    return p
strong={r['code']:r['value'] for r in R if r['status'] in ('aligned-multi','aligned+1808')}
single={r['code']:r['value'] for r in R if r['status']=='aligned-single'}
K={'1808HIGH':H,'Berlin':strong,'Berlin+HIGH':{**H,**strong},'Berlin+single+HIGH':{**H,**single,**strong}}
for lab,ch,cl in LET:
    for name,D in K.items():
        out=subprocess.check_output([sys.executable,'-I',M,keyfile(name,D),B+ch,B+cl,'1808','200'],text=True).strip()
        print('%-26s %-20s %s'%(lab,name,out))
