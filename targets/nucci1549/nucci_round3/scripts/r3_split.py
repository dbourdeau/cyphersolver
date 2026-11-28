"""Find where the figures of 395 c. 130r end in the decipherment 131r: decode 130r (all 30 lines, build material) with the ROUND-2
table and align it to the full 131r reading (local, free ends). Prints the 131r line where the last 130r letter falls. Claude Opus 5.5, 28 Nov 2026."""
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import r3_lib as L
T=json.load(open(os.path.join(L.R2,'table_frozen.json')))['table']
EXP={'CHE':'CHE','PER':'PER','VS':'VS','SEX':'SEX'}
dec=[T.get(t,'?') for t in L.tokens('S_395_130r_full')]
lines=L.slip_lines('slip_395_131r_reading_full.txt')
ref=[];lineof=[]
import re
for k,l in enumerate(lines):
    tmp=os.path.join('/tmp','x')  # not used
for k in range(len(lines)):
    pass
units=L.slip_units('slip_395_131r_reading_full.txt')
# map units to lines by re-tokenising line by line
per=[]
for k,l in enumerate(lines):
    open(os.path.join(L.R3,'_line.tmp'),'w').write(l+'\n'); u=L.slip_units('_line.tmp'); per+=[k+1]*len(u)
os.remove(os.path.join(L.R3,'_line.tmp'))
assert len(per)==len(units),(len(per),len(units))
n,m=len(dec),len(units)
prev=[0]*(m+1)
B=[]
for i in range(1,n+1):
    cur=[i]+[0]*m
    for j in range(1,m+1):
        cur[j]=min(prev[j-1]+(0 if dec[i-1]==units[j-1] else 1),prev[j]+1,cur[j-1]+1)
    prev=cur
j=min(range(m+1),key=lambda j:prev[j])
print('decoded 130r units',n,'reference units',m,'best end unit',j,'cost',prev[j],'-> 131r line',per[j-1])
print('reference tail around end:',''.join(u if len(u)==1 else '['+u+']' for u in units[j-30:j]),'|',''.join(u if len(u)==1 else '['+u+']' for u in units[j:j+30]))
print('decode tail:',''.join(u if len(u)==1 else '['+u+']' for u in dec[-40:]))
