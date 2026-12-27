"""Put the letters of ciphertext_placed.txt back in rows with key.json; check them against ciphertext.txt (as received),
decryption.txt and reading.tsv, and print the counts. "." is a letter lost in reception (its place is fitted).
Status in reading.tsv: L word as received, R word with a letter lost or changed, S transmitted stop, M name marker x or unread sign."""
import csv,json,pathlib
D=pathlib.Path(__file__).resolve().parent
T=lambda f:''.join((D/f).read_text(encoding='utf8').split())
K=json.load(open(D/'key.json',encoding='utf8')); w,n=K['width'],K['cells']
s=T('ciphertext_placed.txt'); r=T('ciphertext.txt'); assert len(s)==n
assert s.replace('.','')+'k'==r  # the last received k has no cell
g=['']*n; p=0
for c in K['columns_in_sending_order_from_1']:
    m=len(range(c-1,n,w)); g[c-1::w]=s[p:p+m]; p+=m
g=''.join(g); assert g==T('decryption.txt')
rows=list(csv.DictReader(open(D/'reading.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE)); q=0
for x in rows:
    assert int(x['start'])==q+1 and g[q:int(x['end'])]==x['received']; q=int(x['end'])
    if x['status'] in 'LR': assert (x['received']==x['reading'])==(x['status']=='L')
assert q==n
t=''.join(x['reading'] for x in rows); same=sum(a==b for a,b in zip(t,g)); lost=g.count('.')
L=sum(x['status']=='L' for x in rows); N=L+sum(x['status']=='R' for x in rows)
print(f"{len(r)} letters received, {n} cells: {same} as received, {lost} lost, {n-same-lost} different; {L} of {N} words whole ({L/N:.3f})")
