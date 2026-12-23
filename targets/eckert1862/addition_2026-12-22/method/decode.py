"""decode.py: applies the frozen no10_table.tsv and hours.tsv to a telegram. tokens(text) -> list of (word, base, kind, value).
kind: code (in table), open (a printed code word that the table does not give), hour, plain, blind (after the signature and its hour word), homo (also a plain word)."""
import sys,csv,re; sys.path.insert(0,'output/cipher_no10_2026-12-22')
from ledger import *; import align
from make_table import base,PRINTED,PLAIN,HOMO,MATE
O='output/cipher_no10_2026-12-22/'
TAB={r['word']:r for r in csv.DictReader(open(O+'no10_table.tsv'),delimiter='\t')}
HV={'catherine':'catharine','imogen':'imogene','francis':'frances','franis':'frances','rosailia':'rosalie','rosaile':'rosalie','harriett':'harriet','minie':'minnie','jenny':'jennie','cathanin':'catharine','emely':'emily','nellie':'nelly','annie':'ann'}
HOUR={r['word'].lower():r['hour'] for r in csv.DictReader(open(O+'hours.tsv'),delimiter='\t')}
PEOPLE={w for w,r in TAB.items() if re.match('General [A-Z(]|The President|Secretary|Commodore|Assistant',r['meaning'])}
def signature(w):
    """index of the signature: the last person word in the last 20 words (not one that follows 'for' or 'to')"""
    for p in range(len(w)-1,max(4,len(w)-21),-1):
        if base(w[p]) in PEOPLE and w[p-1] not in ('for','to','of','by','from') and (w[p-1] in ('signed','sig') or p+1==len(w) or HV.get(w[p+1],w[p+1]) in HOUR or len(w)-p<=8): return p
def tokens(text):
    w=align.norm(text); sg=signature(w); out=[]
    for p,x in enumerate(w):
        b=base(x); h=HV.get(x,x)
        if sg is not None and p>sg: out.append((x,b,'hour',HOUR[h]) if p==sg+1 and h in HOUR else (x,b,'blind','')); continue
        if h in HOUR and b not in TAB: out.append((x,b,'hour',HOUR[h]))
        elif b in TAB and b in HOMO: out.append((x,b,'homo',TAB[b]['meaning']))
        elif b in TAB: out.append((x,b,'code',TAB[b]['meaning']))
        elif b and b not in PLAIN: out.append((x,b,'open',''))
        else: out.append((x,b,'plain',''))
    return w,out
