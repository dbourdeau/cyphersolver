"""Decode the settled Hong transcriptions with H1 (frozen) and H1r (rebuilt; additions only), re-run the coherence
measure of frozen/PREREG_H1.md on the settled transcriptions (labelled a re-run, not a new held-out test), and write
readings/T<cat>_reading.tsv, readings/SUMMARY.txt and data/fractions.json."""
import csv, json, random, os
def key(p,cols=(1,0)):
    K={}
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or l.startswith('char'): continue
        f=l.rstrip('\n').split('\t'); K[f[1]]=f[0]
    return K
H1=key('frozen/H1_hong_key.tsv'); H1r=key('data/H1r_hong_key.tsv')
add={c:ch for c,ch in H1r.items() if c not in H1}
ref=''
for p in ['data/sheng7150_printed.txt','data/T267_clear.txt','data/item8_taotai_clear.txt','data/ref_item121_clear.txt']:
    ref+='|'+''.join(l.strip() for l in open(p,encoding='utf8') if not l.startswith('#'))
BIG=set(ref[i:i+2] for i in range(len(ref)-1))
os.makedirs('readings',exist_ok=True)
fr={}; summ=[]
random.seed(20261212)
for cat in ['7144','7145','7148','7153','7150']:
    rows=list(csv.DictReader(open(f'data/settled_{cat}.tsv',encoding='utf8'),delimiter='\t'))
    seq=[(r['settled'] if r['status'] in ('agree','compatible','settled_A') else '', r) for r in rows]
    if cat=='7150': start=17
    else: start=next(i for i,(v,r) in enumerate(seq) if v=='3163')+1
    body=seq[start:]
    out=open(f'readings/T{cat}_reading.tsv','w',encoding='utf8')
    out.write('n\tpart\tpage\tB\tD\tstatus\tgroup\tchar\tlayer\n')
    st={'H1':0,'H1r':0,'-':0}; text=[]
    for i,(v,r) in enumerate(seq):
        if i<start: ly='address'; ch=''
        elif v in H1: ch,ly=H1[v],'H1'
        elif v in add: ch,ly=add[v],'H1r'
        else: ch,ly='','-'
        if i>=start: st[ly]+=1; text.append(ch if ch else '·')
        out.write(f"{i+1}\t{r['part']}\t{r['page']}\t{r['B']}\t{r['D']}\t{r['status']}\t{v}\t{ch}\t{ly}\n")
    n=len(body); settled=sum(1 for v,r in body if v)
    d=[H1.get(v) for v,r in body]; pr=[(a,b) for a,b in zip(d,d[1:]) if a and b]
    real=sum(1 for a,b in pr if a+b in BIG)/len(pr) if pr else 0
    codes=list(H1); chars=list(H1.values()); nulls=[]
    for _ in range(1000):
        random.shuffle(chars); K=dict(zip(codes,chars)); dd=[K.get(v) for v,r in body]; p2=[(a,b) for a,b in zip(dd,dd[1:]) if a and b]
        nulls.append(sum(1 for a,b in p2 if a+b in BIG)/len(p2) if p2 else 0)
    fr[cat]=dict(body=n,settled=settled,H1=st['H1'],H1r_add=st['H1r'],H1_share=round(st['H1']/n,3),all_share=round((st['H1']+st['H1r'])/n,3),
                 rerun_pairs=len(pr),rerun_coherence=round(real,3),rerun_null_mean=round(sum(nulls)/len(nulls),4),rerun_null_max=round(max(nulls),4))
    summ.append((cat,fr[cat],''.join(text)))
    print(cat,fr[cat])
json.dump(fr,open('data/fractions.json','w'),indent=1)
with open('readings/SUMMARY.txt','w',encoding='utf8') as f:
    f.write('Hong (洪) telegrams, settled transcriptions (blind readers B and D; A on 7 disputes of 7150). Body = groups after 3163 (洪); for 7150 (key source, printed in 1939) after the 17 address groups. Layers: H1 = frozen key; H1r = 4 codes added when H1 was re-derived from the settled transcription. · = not read. The re-run of the coherence measure on the settled transcriptions is NOT a new held-out test (the telegrams were decoded in round 2).\n')
    for cat,x,t in summ: f.write(f"\n{cat}: {json.dumps(x)}\n{t}\n")
