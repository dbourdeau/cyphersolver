"""Apply key.json to the ciphertext file(s) and write the unedited key output; recount the word ledger(s).
    python decode.py            write the decryption file(s) and print the counts
    python decode.py --check    compare with the files in the folder"""
import json,pathlib,sys,csv,collections
D=pathlib.Path(__file__).resolve().parent
K=json.loads((D/'key.json').read_text(encoding='utf8')); W=K['width']; slot=K['sending_slot_of_each_column_zero_based']
ok=True
for doc,T in K['texts'].items():
    s=''.join((D/T['ciphertext']).read_text(encoding='utf8').split()); N=T['cells']; assert len(s)==N,(doc,len(s))
    rows=-(-N//W); full=N%W; cols={}; p=0
    for c in sorted(range(W),key=lambda c:slot[c]):
        h=rows if (full==0 or c<full) else rows-1; cols[c]=s[p:p+h]; p+=h
    t=''.join(cols[c][r] for r in range(rows) for c in range(W) if r<len(cols[c]))
    out=f'# Catalogue {doc}: output of the key, not corrected, rows of {W}. ? = a lost or masked letter.\n'+'\n'.join(t[i:i+W] for i in range(0,N,W))+'\n'
    f=D/T['decryption']
    if '--check' in sys.argv:
        same=f.read_text(encoding='utf8')==out; ok&=same; print(doc,'same' if same else 'DIFFERS')
    else: f.write_text(out,encoding='utf8',newline='\n')
    # ledger: every word with its received letters; L as received, R corrected, U unread, M name marker x (not counted)
    C=collections.Counter(); q=0
    for r in csv.DictReader(open(D/T['ledger'],encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        assert int(r['start'])==q+1 and t[q:int(r['end'])]==r['received'],(doc,r); q=int(r['end'])
        assert (r['received']==r['reading'])==(r['status'] in 'LM'),(doc,r); C[r['status']]+=1
    assert q==N,(doc,q,N); n=C['L']+C['R']+C['U']
    print(f"{doc}: {N} cells; {C['L']} of {n} words as received ({C['L']/n:.3f}), {C['R']} corrected, {C['U']} unread")
sys.exit(not ok)
