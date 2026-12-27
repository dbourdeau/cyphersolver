"""Apply key.json to the groups in transcription.tsv (column "used"); check decryption.txt and reading.tsv, print the count.
Status in reading.tsv: L as received, S a transmitted stop or paragraph word as received, R corrected, U unread, M name marker x."""
import csv,json,pathlib,collections
D=pathlib.Path(__file__).resolve().parent
T=lambda f: list(csv.DictReader(open(D/f,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
K=json.load(open(D/'key.json',encoding='utf8')); w,n=K['width'],K['cells']
s=''.join(r['used'] for r in T('transcription.tsv') if r['used']!='-')
assert len(s)==n and s==''.join((D/'ciphertext.txt').read_text(encoding='utf8').split())
g=['']*n; p=0
for c in K['columns_in_sending_order_from_1']:
    m=len(range(c-1,n,w)); g[c-1::w]=s[p:p+m]; p+=m
g=''.join(g); assert g==''.join((D/'decryption.txt').read_text(encoding='utf8').split())
C=collections.Counter(); q=0
for r in T('reading.tsv'):
    assert int(r['start'])==q+1 and g[q:int(r['end'])]==r['received']; q=int(r['end'])
    assert (r['received']==r['reading'])==(r['status'] in 'LSM') or r['status'] in 'MU'; C[r['status']]+=1
assert q==n
t=C['L']+C['S']+C['R']+C['U']
print(f"{n} cells; {C['L']+C['S']} of {t} words as received ({(C['L']+C['S'])/t:.3f}), {C['R']} corrected, {C['U']} unread")
