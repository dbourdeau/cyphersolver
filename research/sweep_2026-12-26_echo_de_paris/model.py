"""Four-letter model with word spaces (symbol 26), trained on the column's own clear notices, 1899-1907.

Needs cols.jsonl: one JSON row per "Correspondance personnelle" heading (date, head, text), cut from the BnF text files of
L'Écho de Paris (l_echo_de_paris.zip, 1.69 GB, not kept here). Writes ab4.npy for solve.py.
"""
import json,re,unicodedata,numpy as np
def norm(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.replace('œ','oe')) if not unicodedata.combining(c)).lower()
    return re.sub('[^a-z]+',' ',s)
if __name__!="__main__": raise SystemExit
c=np.zeros((27,)*4,np.float64); n=0
for l in open('cols.jsonl',encoding='utf8'):
    r=json.loads(l)
    if not '1899'<=r['date']<'1908' or 'personnelle' not in r['head'].lower(): continue
    t=r['text'][:5000]; m=re.search(r'\n[^a-z\n]{9,}\n',t); t=t[:m.start()] if m and m.start()>200 else t[:2000]
    y=np.array([26 if ch==' ' else ord(ch)-97 for ch in norm(t)]); 
    if len(y)<50: continue
    np.add.at(c,(y[:-3],y[1:-2],y[2:-1],y[3:]),1); n+=len(y)
c3=c.sum(0);c2=c3.sum(0);c1=c2.sum(0);p1=(c1+1)/(c1.sum()+27)
p2=(c2+20*p1)/(c2.sum(-1,keepdims=True)+20);p3=(c3+10*p2)/(c3.sum(-1,keepdims=True)+10);p4=(c+5*p3)/(c.sum(-1,keepdims=True)+5)
np.save('ab4.npy',np.log(p4)); print('chars',n)
