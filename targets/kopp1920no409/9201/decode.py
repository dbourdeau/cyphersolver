"""Apply the folder's column order to ciphertext.txt and write decryption.txt (unedited key output; ? = a lost letter).
    python decode.py            write decryption.txt
    python decode.py --check    compare with it
Then recount reading.tsv: L as received, S a stop as received, R corrected, U unread, M separator (x or a garble of it)."""
import collections,csv,json,pathlib,sys
D=pathlib.Path(__file__).resolve().parent
K=json.loads((D/'../key.json').read_text(encoding='utf8')); W=K['width']
if 'sending_slot_of_each_column_zero_based' in K: slot=K['sending_slot_of_each_column_zero_based']
elif 'wire_block_for_each_plain_column_zero_based' in K: slot=K['wire_block_for_each_plain_column_zero_based']
else: slot=[x-1 for x in K['key_numbers_over_plain_columns_from_1']]
assert sorted(slot)==list(range(W))
s=''.join((D/'ciphertext.txt').read_text(encoding='utf8').split()); N=len(s); g=['']*N; p=0
for c in sorted(range(W),key=lambda c:slot[c]):
    m=len(range(c,N,W)); g[c::W]=s[p:p+m]; p+=m
g=''.join(g)
out='# Output of the key, not corrected. ? = a lost letter.\n'+'\n'.join(g[i:i+W] for i in range(0,N,W))+'\n'
f=D/'decryption.txt'
if '--check' in sys.argv:
    ok=f.read_text(encoding='utf8')==out; print('same' if ok else 'DIFFERS')
    if not ok: sys.exit(1)
else: f.write_text(out,encoding='utf8',newline='\n')
C=collections.Counter(); q=0
for r in csv.DictReader(open(D/'reading.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    assert int(r['start'])==q+1 and g[q:int(r['end'])]==r['received'],r; q=int(r['end'])
    assert (r['received']==r['reading'])==(r['status'] in 'LSM'),r; C[r['status']]+=1
assert q==N
t=C['L']+C['S']+C['R']+C['U']; e=C['L']+C['S']
print(f"{N} cells; {e} of {t} words as received ({e/t:.3f}), {C['R']} corrected, {C['U']} unread")
