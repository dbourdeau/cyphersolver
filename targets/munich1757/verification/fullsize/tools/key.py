"""Values proposed from the full-size copies, checked place by place against the clear text of 1757 (which runs ahead of the numbers)."""
import re,sys,os,unicodedata,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from compare import load
# figures settled on an enlarged crop after the two copies were frozen; the copies themselves are not changed
FIX={('013L-09','744'):'748',('013R-05','1094'):'1097',('014R-08','714'):'717',('024R-09','490'):'496',('027L-42','490'):'496',('027L-44','692'):'6?2',('027R-07','913'):'413',('028L-05','248'):'278'}
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=re.sub(r'<[^<>]*>|margin:|\[[^\]]*\]|\bnone\b',' ',s); return re.sub('[^a-z0-9]','',s).replace('y','i').replace('j','i').replace('v','u')
V={}
# spellings of the clear text of 1757 that differ from the value
SEEN={'1264':['deuelbruck'],'1244':['terreing'],'1201':['folard'],'1118':['preising'],'287':['courier'],'1030':['son','sase','sae'],'35':['sase','sae'],'981':['cte','comte'],'406':['interrets'],'401':['ble','bli'],'377':['reponse','repond'],'496':['arrange'],'201':['bauiere','bauar']}
for e in re.split('[;\n]',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'values.txt'),encoding='utf-8').read()):
    if e.strip(): n,v=e.strip().split(' ',1); V[n]=v
def forms(n): return alts(V[n])|set(SEEN.get(n,[]))
def alts(v):
    v=v.rstrip('?'); v=re.sub(r'\(1030.*','',v); o=set()
    for a in v.split(','):
        o|={norm(re.sub(r'\([^)]*\)','',a)),norm(a.replace('(','').replace(')',''))}
    return {x for x in o if x}
def stream(p):
    d=load(p); out=[]
    for k in sorted(d):
        l='%s-%02d'%k; c=d[k]['C']; g=d[k]['G']
        c=re.sub(r'<struck:[^<>]*>',' ',c)
        for t in re.findall(r'\{[^{}]*\}|[\d?]*\d[\d?]*~?',c):
            if t[0]=='{': out.append((l,'T',t[1:-1]))
            else:
                n=t.rstrip('~'); out.append((l,'N',FIX.get((l,n),n)))
        out.append((l,'G',g))
    return out
