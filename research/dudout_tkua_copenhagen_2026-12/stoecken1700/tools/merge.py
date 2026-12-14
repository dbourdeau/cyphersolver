import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
import glob
# arbitrages visuels/règles (lid, index parmi groupes non-#, ancienne, nouvelle)
OVR={('v060g.L07',0):'180',('v060g.L08',0):'168',('v060g.L08',2):'176',('v060g.L05',4):'X',
 ('v088g.L05',1):'W',('v189g.L04',2):'X',('v189g.L09',5):'774',('v331d.L01',0):'771',('v331d.L01',1):'371',
 ('v331d.L01',3):'1091',('v331d.L02',2):'X',('v331d.L06',1):'1001',('v331g.L04',1):'510',('v331g.L05',4):'24',
 ('v340d.L03',5):'950',('v340d.L11',2):'1003',('v459d.L01',0):'772',('v460g.L04',4):'509'}
SPLIT={('v189g.L07','1518'):['5','18']}
out=[]
for d in ('tA','tB','tC','tD'):
    for f in sorted(glob.glob(f'{SK}/{d}/v*.txt')):
        for line in open(f):
            if line.startswith('#') or '\t' not in line: continue
            lid,toks=line.rstrip('\n').split('\t',1)
            res=[];i=0
            for t in toks.split():
                x=tok(t)
                if x is None: continue
                if x=='#': res.append('#'); continue
                if (lid,x) in SPLIT: res+=SPLIT[(lid,x)]; i+=1; continue
                res.append(OVR.get((lid,i),x)); i+=1
            out.append(lid+'\t'+' '.join(res))
open(sys.argv[1],'w').write('\n'.join(out)+'\n')
print(len(out),'lignes', sum(len([t for t in l.split('\t')[1].split() if t!='#']) for l in out),'groupes')
