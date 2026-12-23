"""adjudicate2.py: writes transcription/lot2/ADJUDICATION.tsv from compare.py's list. Rule, set before any decoding of lot 2:
same digits and letter in both blind copies, one of them marked '?' = the digits stand (every case was looked at again on the image);
different digits = the entry in LOOK if the image settles it, else copy A's digits with '?'. Grey crosses (_x, _z) are not letters: dropped."""
import re,subprocess,sys,itertools
d='transcription/lot2/'
LOOK={('s383R15',3):'3000',('s393R24',2):'44',('s378R05',13):'435_b',('s405L19',9):'77',('s405L19',10):'3018',('s405L19',13):'859?',('s406R21',9):'411',
('s412R01',5):'1706',('s420R08',12):'3381',('s420R14',13):'62',('s421L04',2):'411',('s421R06',5):'625',('s421R10',1):'2138',('s422R12',13):'62',
('s421L02',1):'326_d',('s421L15',1):'326_d',('s421L17',2):'326_d',('s421R03',8):'2413_d',('s421R06',6):'1377_d',('s381L03',7):'1055?',('s387R05',2):'2455?',('s387R13',10):'84_f',
('s382R06',11):'256?',('s398R04',13):'1024_f?',('s417L11',1):'1158?',('s386L19',4):'1145?',('s391R04',10):'55?'}
out=subprocess.run([sys.executable,'-I','-B','tools/compare.py',d+'CIPHER_A.txt',d+'CIPHER_B.txt'],capture_output=True,text=True).stdout
st=lambda g:re.sub(r'[~^?]','',g); rows=[]; c=[0,0,0]
for l in out.split('\n'):
    m=re.match(r"\S+ \('(s\d+[LR]\d\d)', (\d+)\) A: (.*?) \| B: \S+ \d+\) (.*)$",l)
    if not m: continue
    for i,(a,b) in enumerate(zip(m[3].split(),m[4].split())):
        if a==b: continue
        k=(m[1],int(m[2])+i)
        if k in LOOK: r=LOOK[k]; w='settled on the image'; c[1]+=1
        elif st(a)==st(b): r=st(a); w='same digits in both copies'; c[0]+=1
        else: r=st(a)+'?'; w='left open'; c[2]+=1
        rows.append(f'{k[0]}\t{k[1]}\t{a}\t{b}\t{r}\t{w}')
open(d+'ADJUDICATION.tsv','w').write('# '+' '.join(__doc__.split())+'\nlabel\tpos\tA\tB\trecord\twhy\n'+'\n'.join(rows)+'\n')
print('same digits',c[0],'settled',c[1],'left open',c[2], 'open groups in record from differences',sum(r.split('\t')[4].endswith('?') for r in rows))
