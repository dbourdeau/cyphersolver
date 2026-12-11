"""Readings with three labelled key layers: K1 (frozen, from 267 aligned), K3 (pair 7142/item 8), K2 (inferred)."""
import csv
def key(path, grades, col=2):
    K={}
    for l in open(path,encoding='utf8'):
        if l.startswith('#') or l.startswith('char'): continue
        f=l.rstrip('\n').split('\t')
        if len(f)>col and f[col] in grades: K[f[1]]=f[0]
    return K
K1=key('frozen/K1_wu_key.tsv',('A','B'))
K2all=key('data/K2_wu_key.tsv',('I',))
K3=key('data/K3_wu_key.tsv',('P',))
K2={c:ch for c,ch in K2all.items() if c not in K1}
rows_out=[]
summary=[]
for cat in ['7142','7146','7147','7151','7152']:
    rows=list(csv.DictReader(open(f'data/settled_{cat}.tsv',encoding='utf8'),delimiter='\t'))
    out=open(f'readings/T{cat}_reading.tsv','w',encoding='utf8')
    out.write('n\tpart\tpage\tA\tB\tB_alt\ttranscription\tgroup_used\tchar\tlayer\n')
    body=False; st={'K1':0,'K3':0,'K2':0,'-':0}; text=[]; nb=0; settled_ok=0
    for i,r in enumerate(rows):
        g=r['settled'] if r['settled'] else (r['A'].split('|')[0] if r['A'] and '?' not in r['A'] else r['B'])
        if g in K1: ch,ly=K1[g],'K1'
        elif g in K3: ch,ly=K3[g],'K3'
        elif g in K2: ch,ly=K2[g],'K2'
        else: ch,ly='','-'
        if body:
            nb+=1; st[ly]+=1; settled_ok+= r['status'] in ('agree','compatible','settled_AC','settled_BC')
            text.append(ch if ch else '·')
        out.write(f"{i+1}\t{r['part']}\t{r['page']}\t{r['A']}\t{r['B']}\t{r['B_alt']}\t{r['status']}\t{g}\t{ch}\t{ly if body else 'address'}\n")
        if not body and g=='0582':
            body=True
            if i+1<len(rows) and (rows[i+1]['settled']=='1378'): pass
    out.close()
    summary.append((cat,nb,settled_ok,st,''.join(text)))
with open('readings/SUMMARY.txt','w',encoding='utf8') as f:
    f.write('Wu (午) telegrams. Body = groups after the 午 marker (0582; a following 1378 密 is counted in the body). Layers: K1 = frozen key from telegram 267 aligned with its clear copy; K3 = from the second pair, 7142 with item 8 (taotai clear text); K2 = inferred from repeated contexts after the K1 test. · = not read.\n')
    tot={'K1':0,'K3':0,'K2':0,'-':0}; tn=0
    for cat,nb,so,st,t in summary:
        for k in tot: tot[k]+=st[k]
        tn+=nb
        read=st['K1']+st['K3']+st['K2']
        f.write(f"\n{cat}: body {nb} groups ({so} settled by two readings); read {read} ({read/nb:.0%}): K1 {st['K1']} ({st['K1']/nb:.0%}), K3 {st['K3']} ({st['K3']/nb:.0%}), K2 {st['K2']} ({st['K2']/nb:.0%})\n{t}\n")
        print(cat,nb,so,st,f"{read/nb:.0%}")
    read=tot['K1']+tot['K3']+tot['K2']
    f.write(f"\nALL: body {tn}; read {read} ({read/tn:.0%}); K1 {tot['K1']}, K3 {tot['K3']}, K2 {tot['K2']}\n")
    print('ALL',tn,tot,f"{read/tn:.0%}")
