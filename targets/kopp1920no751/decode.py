"""Apply key.json to ciphertext.txt and write decryption.txt (unedited key output, rows of 25; ? = a lost letter).
    python decode.py            write decryption.txt
    python decode.py --check    compare with it"""
import json,pathlib,sys
D=pathlib.Path(__file__).resolve().parent
K=json.loads((D/'key.json').read_text(encoding='utf8')); W,N=K["width"],K["cells"]; slot=K['sending_slot_of_each_column_zero_based']
s=''.join((D/'ciphertext.txt').read_text(encoding='utf8').split()); assert len(s)==N,len(s)
rows=-(-N//W); full=N%W; order=sorted(range(W),key=lambda c:slot[c]); cols={}; p=0
for c in order:
    h=rows if (full==0 or c<full) else rows-1; cols[c]=s[p:p+h]; p+=h
t=''.join(cols[c][r] for r in range(rows) for c in range(W) if r<len(cols[c]))
out='# Output of the key, not corrected. ? = a lost letter (the unmarked lost group and six short groups).\n'+'\n'.join(t[i:i+W] for i in range(0,N,W))+'\n'
f=D/'decryption.txt'
if '--check' in sys.argv:
    ok=f.read_text(encoding='utf8')==out; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(out,encoding='utf8',newline='\n')
# reading.tsv: every word with its received letters; L as received, S a stop as received, R corrected, U unread, M name marker x
import csv,collections
g=''.join(l for l in f.read_text(encoding='utf8').splitlines() if not l.startswith('#')); C=collections.Counter(); q=0
for r in csv.DictReader(open(D/'reading.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    assert int(r['start'])==q+1 and g[q:int(r['end'])]==r['received']; q=int(r['end'])
    assert (r['received']==r['reading'])==(r['status'] in 'LSM'); C[r['status']]+=1
assert q==N; t=C['L']+C['S']+C['R']+C['U']
print(f"{N} cells; {C['L']+C['S']} of {t} words as received ({(C['L']+C['S'])/t:.3f}), {C['R']} corrected, {C['U']} unread")
