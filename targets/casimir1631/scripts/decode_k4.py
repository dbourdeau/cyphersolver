# Decode enciphered words with the polyphonic key K4: every lexicon reading (max 3), else the letter-set pattern.
# Usage: python3 -I decode_k4.py key_k4.tsv lexicon.txt transcription.txt > out
import sys
key={l.split('\t')[0]:l.split('\t')[1] for l in open(sys.argv[1]) if not l.startswith('#') and l.strip()}
lex=set(w.strip() for w in open(sys.argv[2]) if w.strip()); pref={w[:i] for w in lex for i in range(1,len(w)+1)}
def reads(sets):
  out=[]
  def rec(i,p):
    if len(out)>=3: return
    if p and p not in pref: return
    if i==len(sets):
      if p in lex: out.append(p)
      return
    for c in sets[i]: rec(i+1,p+c)
  rec(0,''); return out
for l in open(sys.argv[3]):
  if l.startswith('#'): print(l.rstrip()); continue
  g=l.strip().split('.')
  if not g or not g[0]: continue
  if len(g)==1 and g[0].startswith('K'): print(f'{g[0][1:]}\t<code>'); continue
  if any(x not in key for x in g):
    print('.'.join(g)+'\t'+''.join(key[x] if x in key and len(key[x])==1 else ('('+key[x]+')' if x in key else '‹?›') for x in g)); continue
  r=reads([key[x] for x in g])
  print('.'.join(g)+'\t'+('/'.join(r) if r else '['+'|'.join(key[x] for x in g)+']'))
