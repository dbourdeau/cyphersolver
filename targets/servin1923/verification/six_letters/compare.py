import difflib,collections,re
def rd(fs):
    R=collections.defaultdict(list)
    for f in fs:
        for l in open(f):
            if l.strip() and l[0]!='#':
                c=l.rstrip('\n').split('\t'); q=c[0] if c[0].startswith('DCXXI') else 'DCXXI.'+c[0]; R[q]+=[g for g in c[2].split('-') if g]
    return R
A=rd(['tx_six_A.tsv']);B=rd(['tx_typed_B.tsv','tx_hand_B.tsv'])
for q in A:
    a=[g.upper() for g in A[q]];b=[g.upper() for g in B[q]];s=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print(q,len(a),len(b),'agree',sum(m.size for m in s.get_matching_blocks()))
    for t,i,j,k,l in s.get_opcodes():
        if t!='equal': print('  ',t,'-'.join(a[max(0,i-3):i]),'| A',a[i:j],'| B',b[k:l])
