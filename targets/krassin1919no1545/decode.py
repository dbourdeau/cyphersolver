"""Apply key.json to ciphertext.txt; write decryption.txt (rows of the key width; ? = a cell with no letter received).
    python decode.py           write decryption.txt and count reading.tsv
    python decode.py --check   compare with decryption.txt"""
import json,pathlib,sys,csv,collections
D=pathlib.Path(__file__).resolve().parent
K=json.loads((D/'key.json').read_text(encoding='utf8')); W=K['width']; order=K['order']
s=''.join((D/'ciphertext.txt').read_text(encoding='utf8').split()); assert len(s)==K['cells']==W*(len(s)//W)
R=len(s)//W; cols={c:s[k*R:(k+1)*R] for k,c in enumerate(order)}
t=''.join(cols[c][r] for r in range(R) for c in range(W))
assert ''.join(t[c::W] for c in order)==s
out='\n'.join(t[i:i+W] for i in range(0,len(t),W))+'\n'; f=D/'decryption.txt'
if '--check' in sys.argv:
    ok=f.read_text(encoding='utf8')==out; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(out,encoding='utf8',newline='\n')
rows=list(csv.DictReader(open(D/'reading.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
assert ''.join(r['received'] for r in rows)==t
C=collections.Counter(r['status'] for r in rows); L=C['L']+C['S']; T=L+C['R']+C['U']
print(f"{len(t)} cells; {L} of {T} words as received ({L/T:.3f}), {C['R']} corrected, {C['U']} unread")
