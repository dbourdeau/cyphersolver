import csv,collections
def load(p): return {r['id']:r['letter'].strip().lower() for r in csv.DictReader(open(p),delimiter='\t')}
J={n:load(f'answers/jointk_{n}.tsv') for n in ['fable','astra','gemini']}
M=list(csv.DictReader(open('sealed/IDMAP_JOINTK_v1.0_6Dec2026.tsv'),delimiter='\t'))
def verdict(i):
    c=collections.Counter(J[n][i] for n in J); l,k=c.most_common(1)[0]
    return l if k>=2 else None
res=collections.defaultdict(list)
for r in M: res[r['subset']].append((r,verdict(r['id'])))
O=res['O']; W=res['W']; Oc=res['O-ctl']; Wc=res['W-ctl']
easy=[(r,v) for r,v in Oc if r['true_letter']!='g']
gate=sum(v==r['true_letter'] for r,v in easy)
Ok=sum(v=='k' for r,v in O); Og=sum(v=='g' for r,v in Oc if r['true_letter']=='g'); Ogn=sum(1 for r,v in Oc if r['true_letter']=='g')
Wk=sum(v=='k' for r,v in W); Wcc=sum(v==r['true_letter'] for r,v in Wc)
print(f'counts O={len(O)} W={len(W)} Octl={len(Oc)} Wctl={len(Wc)}')
print(f'GATE easy O controls correct: {gate}/{len(easy)} (need 25) -> {"PASS" if gate>=25 else "VOID"}')
print(f'O disputed judged k: {Ok}/{len(O)} (need 17); O g-controls judged g: {Og}/{Ogn} (need 10) -> {"CONFIRMED" if Ok>=17 and Og>=10 else "NOT CONFIRMED"}')
print(f'W disputed judged k: {Wk}/{len(W)} (need 16); W controls correct: {Wcc}/{len(Wc)} (need 15) -> {"CONFIRMED" if Wk>=16 and Wcc>=15 else "NOT CONFIRMED"}')
print('no-majority crops:',sum(v is None for L in res.values() for r,v in L))
for n in J:
    print(n,'O k',sum(J[n][r['id']]=='k' for r,v in O),'/21','W k',sum(J[n][r['id']]=='k' for r,v in W),'/20','Oeasy',sum(J[n][r['id']]==r['true_letter'] for r,v in easy),'/30','Og',sum(J[n][r['id']]=='g' for r,v in Oc if r['true_letter']=='g'),'/12','Wctl',sum(J[n][r['id']]==r['true_letter'] for r,v in Wc),'/18')
print('O non-k verdicts:',[(r['id'],r['src_id'],v) for r,v in O if v!='k'])
print('W non-k verdicts:',[(r['id'],r['src_id'],v) for r,v in W if v!='k'])
print('control misses:',[(r['id'],r['subset'],r['true_letter'],v) for r,v in Oc+Wc if v!=r['true_letter']])
