import os
import csv,sys,re
K={}
for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','key','KEY.tsv')),delimiter='\t'):
    K[float(r['code'])]=(r['value'],r['status'])
def isnull(c):
    if '8' in str(int(c)): return True
    for a,b in [(1,43),(130,199),(506,539),(577,899),(2045,2399),(2472,2510),(2538,2623),(2632,4124),(4256,5111)]:
        if a<=c<=b: return True
    return False
def look(tok):
    m=re.match(r"^(-*)(\d+(?:\.5)?)(\??)(_([a-z]))?$",tok)
    if not m: return ('?',tok,'N')
    cut0=len(m.group(1)); c=float(m.group(2)); cutE=m.group(5)
    if c in K:
        v,s=K[c]
        if cut0: v=v[cut0:]
        if cutE: v=v[:-(ord(cutE)-96)]
        return ('V',v,s)
    if isnull(c): return ('0','·','NULL')
    return ('?','[%s]'%m.group(2),'N')
if __name__=='__main__':
    for line in open(sys.argv[1]):
        line=line.strip()
        if not line or line.startswith('#'): continue
        lab,*toks=line.split()
        print(lab,' '.join(look(t)[1] for t in toks))
