"""Compare two forms of the same telegram and try the original key on other traffic."""
from pathlib import Path
from hashlib import sha256
import csv
import re
import string
root=Path(__file__).resolve().parent

def frozen(name, expected=None):
    b=(root/name).read_bytes()
    if expected and sha256(b).hexdigest()!=expected:
        raise ValueError('Changed since first reading: '+name)
    return b.decode('utf8')

key=frozen('key.tsv','dea45350390d73f173f1dad4d3225cfa797c2300c77843c835666162715b5c54')
a=frozen('transcription.txt','d1dc4427a7d3dc172a42b8c4fa409f4f9376396cebae626c35545545a8bc2dc6')
b=frozen('mexico-copy.txt')
plain,cipher=[r.split()[1] for r in key.splitlines()]
enc=str.maketrans(plain,cipher)
dec=str.maketrans(cipher,plain)
assert plain==string.ascii_uppercase and len(set(cipher))==26
assert b.translate(dec).translate(enc)==b
def letters(t):
    return re.sub('[^A-Z]','',t)
x,y=letters(a),letters(b)
assert len(x)==340 and len(y)==339
print('Mexico City sheet. Working readings, including tentative C/O choices')
print(b.translate(dec))
# The 6th line has KDXOFE where the Torreon sheet has KDXSOFE.
# Anchor on the printed passage and record the gap, never supply a letter.
assert x.count('KDXSOFE')==y.count('KDXOFE')==1
z=y.replace('KDXOFE','KDX-OFE')
cells=[(i,j) for i,line in enumerate(a.splitlines(),1)
       for j,c in enumerate(line,1) if c in plain]
diff=[(n,*cells[n-1],p,q) for n,(p,q) in enumerate(zip(x,z),1) if p!=q]
print('Letter number, Torreón line, column, Torreón, México')
for row in diff: print(*row)
assert [r[0] for r in diff]==[38,88,116,199,292,293,310]
print(len(x)-len(diff),'matching cells out of',len(x))
# Show how much of the match depends on readings most susceptible to confusion.
uncertain=set('CO')
print('Equal cells after excluding ALL C/O cells on either sheet:',
      sum(p==q and p not in uncertain for p,q in zip(x,z)))
changes=list(csv.DictReader(frozen('edits.tsv').splitlines(),delimiter='\t'))
changed={cells.index(tuple(map(int,r['line.column'].split('.'))))+1 for r in changes}
matches=changed-{r[0] for r in diff}
print('Torreón edited positions also bearing that sign on México working transcript:',len(matches),'of',len(changed))
print('Those shared even excluding every C/O position:',sum(x[i-1] not in uncertain for i in matches))
for w in ['UCIMD','AAFV','NMOKGKS','JKFEDCI','JKFCDCI','BLMCMOOKM','VYZ','ACVKOLC']:
    i=x.index(w)
    print(w,x[i:i+len(w)].translate(dec),'vs',z[i:i+len(w)],z[i:i+len(w)].translate(dec))
print('Different messages. Trial excerpts only. No key changes or repairs.')
for r in csv.DictReader(frozen('other-telegrams.tsv').splitlines(),delimiter='\t'):
    ct=r['cipher_excerpt']
    out=ct.translate(dec)
    print(r['document'],'|',ct,'=>',out)
    if r['known_plaintext']!='-':
        expected=r['known_plaintext'].translate(enc)
        print('Clear copy:',r['known_plaintext'],'would require',expected)
        assert not letters(ct).startswith(expected)
