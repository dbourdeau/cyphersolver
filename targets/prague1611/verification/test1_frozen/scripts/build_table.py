# Build the substitution table from letter 1 alignments only. Run: python3 build_table.py <freeze dir>
import sys,json,collections,unicodedata
d=sys.argv[1]
votes=collections.defaultdict(collections.Counter)
def signs(w):
    w=unicodedata.normalize('NFC',w); out=[];i=0
    while i<len(w):
        c=w[i]
        if i+1<len(w) and unicodedata.combining(w[i+1]): c+=w[i+1]; i+=1
        out.append(c); i+=1
    return out
n=0
for ln in open(f'{d}/letter1_alignment.tsv',encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    c,p=ln.rstrip('\n').split('\t'); cs=signs(c); ps=list(unicodedata.normalize('NFC',p))
    if len(cs)!=len(ps): print('LENGTH MISMATCH',c,p); continue
    n+=1
    for a,b in zip(cs,ps): votes[a][b]+=1
table={};conflicts={}
for s,cnt in votes.items():
    (b,k),=cnt.most_common(1); table[s]=b
    if len(cnt)>1: conflicts[s]=dict(cnt)
# reciprocity fill (declared in PROTOCOL.md): an unobserved plain letter x whose cipher partner X is observed X->y gets Y->x when Y is an unobserved sign
latin='abcdefghiklmnopqrstuwxyzäö'
for s,b in list(table.items()):
    if len(s)==1 and s in latin and b in latin and b not in table and b!=s:
        if not any(v==s for v in table.values()) or True:
            table.setdefault(b, s); 
out={'pairs_used':n,'table':dict(sorted(table.items())),'conflicts':conflicts,'votes':{k:dict(v) for k,v in votes.items()}}
json.dump(out,open(f'{d}/table_v1.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(n,'pairs'); print(json.dumps(out['table'],ensure_ascii=False)); print('conflicts',json.dumps(conflicts,ensure_ascii=False))
