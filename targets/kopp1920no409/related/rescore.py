"""Repeat the variant and null scores using the original external model. NumPy required."""
from pathlib import Path as P
import csv, hashlib, itertools, json, string, sys, random, io
from array import array
import numpy as np

d = P(__file__).resolve().parent
rank = json.loads((d.parent / 'key.json').read_text())['wire_block_for_each_plain_column_zero_based']
if len(sys.argv) != 2 or not __debug__:
    raise SystemExit("Run with assertions enabled and one argument, the marginal.bin file")
model = P(sys.argv[1]).read_bytes()
assert hashlib.sha256(model).hexdigest()=='652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c'
m=np.frombuffer(model,dtype='<f4')
abc=string.ascii_uppercase+'?'
def best(rows):
 n=len(rows[0])
 p=sorted(range(n),key=lambda i:(rank[i%23],i))
 tapes=np.frombuffer(''.join(rows).encode(),dtype=np.uint8).reshape(len(rows),n)
 raw=tapes[:,np.argsort(p)]
 x=np.pad(np.where(raw==63,26,raw.astype(np.int32)-65),((0,0),(3,0)),constant_values=26)
 scores=m[((x[:,:-3]*27+x[:,1:-2])*27+x[:,2:-1])*27+x[:,3:]].mean(axis=1,dtype=np.float64)
 return [(float(scores[i]),rows[i],raw[i].tobytes().decode()) for i in np.flatnonzero(scores==scores.max())],scores
def opt(t):
 if len(t)<5:return sorted(set(t[:i]+'?'*(5-len(t))+t[i:] for i in range(len(t)+1)))
 if len(t)==6:return sorted(set(t[:i]+t[i+1:] for i in range(len(t))))
 return [t]
with io.StringIO() as f:
 print('edition','slot','score','rank_among_letters',sep='\t',file=f)
 for tag,name in [('earlier','36171.txt'),('cold','36171.body.txt')]:
  s=(d/name).read_text().strip()
  top,scores=best([s+c for c in abc])
  for c,v in zip(abc,scores):print(tag,c,round(v,9),1+int((scores[:26]>v).sum()) if c!='?' else '-',sep='\t',file=f)
  print(tag,[(z[1][-1],round(z[0],6)) for z in top],'H rank',1+(scores[:26]>scores[7]).sum())
 assert f.getvalue()==(d/'terminal.tsv').read_text()
with io.StringIO() as f:
 print('edition','length','front','back','score','ties','candidate','input','output',sep='\t',file=f)
 for tag in ('first','second'):
  groups=(d/('838-'+tag+'.rows')).read_text().split()
  assert groups[-1]=='OLI'
  variants=[''.join(a)+'OLI' for a in itertools.product(*(opt(g) for g in groups[:-1]))]
  assert all(len(a)==253 for a in variants)
  print(tag,len(variants))
  for n in (253,263,273,283,293):
   peaks=[]
   for left in range(0,n-253+1):
    right=n-253-left
    top,scores=best(['?'*left+a+'?'*right for a in variants])
    peaks.append((float(scores.max()),left))
    for i,(score,tape,out) in enumerate(top):
     print(tag,n,left,right,round(score,10),len(top),i,tape,out,sep='\t',file=f)
   print(n,sorted(peaks,reverse=True)[:2])

 assert f.getvalue()==(d/'placements.tsv').read_text()

def reorder(wire,order):
    plain = ['?'] * len(wire)
    positions = sorted(range(len(wire)), key=lambda i:(order[i%len(order)],i))
    for i,c in zip(positions,wire):
        plain[i]=c
    return ''.join(plain)

prior=(d/'36171.txt').read_text().strip()
cold=(d/'36171.body.txt').read_text().strip()
key=rank
weights=array('f')
weights.frombytes(model)
if sys.byteorder!='little':
    weights.byteswap()
def score(stream):
    prefix = 19682
    weight = 0.0
    for letter in stream:
        index = prefix * 27 + (26 if letter == "?" else ord(letter) - 65)
        weight += weights[index]
        prefix = index % 19683
    return weight / len(stream)

def write_null_summary():
    seed = 19201119
    draws = 9999
    buf=io.StringIO()
    out = csv.writer(buf, delimiter="\t", lineterminator="\n")
    out.writerow(["edition", "seed", "draws_per_null", "observed", "column_null_max",
                  "letter_null_max", "column_null_at_or_above", "letter_null_at_or_above"])
    for edition, stream in [("earlier", prior + "H"), ("cold", cold + "H")]:
        observed = score(reorder(stream, key))
        rng = random.Random(seed)
        order_max = letter_max = float("-inf")
        order_exceedances = letter_exceedances = 0
        for _ in range(draws):
            wrong_key = key[:]
            rng.shuffle(wrong_key)
            letters = [letter for letter in stream if letter != "?"]
            rng.shuffle(letters)
            sequence = iter(letters)
            wrong_stream = "".join("?" if letter == "?" else next(sequence) for letter in stream)
            order_score = score(reorder(stream, wrong_key))
            letter_score = score(reorder(wrong_stream, key))
            order_max = max(order_score, order_max)
            letter_max = max(letter_score, letter_max)
            order_exceedances += order_score >= observed
            letter_exceedances += letter_score >= observed
        out.writerow([edition, seed, draws, f"{observed:.9f}", f"{order_max:.9f}",
                      f"{letter_max:.9f}", order_exceedances, letter_exceedances])


    assert buf.getvalue()==(d/'h_nulls.tsv').read_text()

write_null_summary()
for row in csv.DictReader((d/'projections.tsv').open(),delimiter='\t'):
    assert f"{score(row['projection']):.9f}"==row['score']
print("All observed projections, controls, final letters and placements reproduce.")
