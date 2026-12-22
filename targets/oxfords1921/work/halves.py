"""Held-out parts (22 Dec 2026): our own rerun of a test the independent cold check suggested. Part A of a message alone: score the key's
square on A against every keyword square of the 261,640-word list and against 200,000 random squares; then the key's
decode of the unused part B. Score = mean English 4-gram log probability over the decode of A (pairs with '?' skipped)."""
import sys,json,random,os
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE,'w2'))
from w2_decode import square,dec
Q=json.load(open(os.path.join(HERE,'quadgrams.json')))
QQ=Q['q'];FL=Q['floor']   # English 4-grams, not committed
A25='ABCDEFGHIKLMNOPQRSTUVWXYZ'
def sc(t):
    v=[QQ.get(t[i:i+4],FL) for i in range(len(t)-3) if '?' not in t[i:i+4]];return sum(v)/len(v)
words=[l.split('\t')[0] for l in open(os.path.join(HERE,'keys_pf.tsv'))]   # built by ../../elphin1921/work/build.py, not committed
O4='TGGDPNDNQGTPFBULKPPCPFUAZSXNGBAQUKQIDPQNMXDPMBWNG?UREND'
W2b='VPZFIAWRABSFTLMRMBUYFFDSYSFOCAL?LBHLWHUNPVPAGRECTICQL?TUZSTX'
W2a='YPXBXLPQAMLSOBPKUES?ZYFUZ???'
cases=[('O4: A = first 28 letters, B = the rest','PAKSTER',O4[:28],O4[28:]),
       ('W2: A = last 30 letters, B = the first 58 (part 1 and the start of part 2)','YAPOCK',W2b[-30:],W2a+W2b[:-30])]
rng=random.Random(2212)
for name,kw,A,B in cases:
    k=square(kw);s0=sc(''.join(dec(k,A)))
    ws=sum(1 for w in words if sc(''.join(dec(w,A)))>=s0)
    rs=0
    for i in range(200000):
        l=list(A25);rng.shuffle(l)
        if sc(''.join(dec(''.join(l),A)))>=s0: rs+=1
    Bp=B if len(B)%2==0 else B+'?'
    print(name);print('  key',kw,'score on A %.3f'%s0,'| word squares as high or higher:',ws,'of',len(words),'| random squares:',rs,'of 200000')
    print('  decode of A:',''.join(dec(k,A)).lower());print('  decode of unused B:',''.join(dec(k,Bp)).lower())
