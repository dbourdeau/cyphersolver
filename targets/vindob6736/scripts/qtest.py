import json,re,sys,random
import numpy as np
tr,qj=sys.argv[1],sys.argv[2]
M={'ا':'A','أ':'A','إ':'A','آ':'A','ٱ':'A','ب':'B','ت':'B','ث':'B','ن':'B','ي':'Y','ى':'Y','ئ':'Y','ج':'J','ح':'J','خ':'J',
'د':'D','ذ':'D','ر':'R','ز':'R','س':'S','ش':'S','ص':'C','ض':'C','ط':'T','ظ':'T','ع':'E','غ':'E','ف':'F','ق':'F','ك':'K',
'ل':'L','م':'M','ه':'H','ة':'H','و':'W','ؤ':'W'}
q=json.load(open(qj))
text=[];pos=[]
for s in q['data']['surahs']:
  for a in s['ayahs']:
    for ch in a['text']:
      if ch in M: text.append(M[ch]); pos.append((s['number'],a['numberInSurah']))
C='ABYJDRSCTEFKLMHW'
T=np.array([C.index(c) for c in text],dtype=np.int8)
N=len(T)
def toks(line):
  out=[]
  for t in re.findall(r'\[[^\]]+\]|\S+',line):
    if t.startswith('['): out.append(set(t[1:-1].split('|')))
    elif t in C: out.append({t})
    else: out.append(None)
  return out
def best(tk):
  n=len(tk); L=N-n
  sc=np.zeros(L,dtype=np.int16)
  for k,s in enumerate(tk):
    if s is None: continue
    m=np.isin(T[k:k+L],[C.index(c) for c in s if c in C])
    sc+=m
  i=int(sc.argmax()); return sc[i]/n,i
lines={}
for l in open(tr):
  if re.match(r'L[1-5]:',l): k,v=l.split(':',1); lines[k]=toks(v)
rng=random.Random(6736); res={}
for k,tk in lines.items():
  b,i=best(tk)
  ctrl=[]
  for _ in range(200):
    p=tk[:]; rng.shuffle(p); ctrl.append(best(p)[0])
  ok=b>=0.80 and b>max(ctrl)
  print(k,len(tk),'best=%.3f'%b,'at',pos[i],''.join(text[i:i+len(tk)]),'ctrl max=%.3f mean=%.3f'%(max(ctrl),sum(ctrl)/200),'PASS' if ok else 'fail')
