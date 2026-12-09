import re,itertools
rows=[l.rstrip('\n').split('\t') for l in open(__import__('pathlib').Path(__file__).resolve().parent.parent/'transcription.tsv',encoding='utf-8') if not l.startswith('#')]
W=[];G=[];GL=[];WL=[]
for n,p,g in rows:
    n=int(n); ws=[w.lower() for w in re.findall(r"[A-Za-z']+|&",p)]
    if n in(8,32,44): ws=ws[1:]          # plaintext catchword repeated
    if n==20: ws=ws[1:]                  # 'Of' repeated after 'Situation of'
    gs=g.split()
    if n in(8,32,44): gs=gs[1:]
    W+=ws;G+=gs;GL+=[n]*len(gs);WL+=[n]*len(ws)
STOP={'the','of','to','a','&','in','and','that','this','i','be','may','have','has','it','is','or','his','their','at','as','by'}
print(len(W),len(G))
occ={}
for i,x in enumerate(G): occ.setdefault(x,[]).append(i)
anchors=[]
for x,ii in occ.items():
    if len(ii)<2: continue
    # candidate words: content word appearing within +-12 of linear position for ALL occurrences
    cands=None
    for i in ii:
        c=round(i*len(W)/len(G))
        s={W[j] for j in range(max(0,c-12),min(len(W),c+13))}
        cands=s if cands is None else cands&s
    cands={w for w in cands if w not in STOP}
    for w in cands:
        js=[]
        for i in ii:
            c=round(i*len(W)/len(G))
            js.append(min((j for j in range(max(0,c-12),min(len(W),c+13)) if W[j]==w),key=lambda j:abs(j-c)))
        anchors.append((x,w,list(zip(ii,js))))
for a in anchors: print(a)
