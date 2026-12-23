"""SOLNZE tables C1-C4 (targets/solnze1921c*/key.json: last two digits of each group = row, column) on
four-digit groups; control = 2000 random re-assignments of the same table's letters to the 100 cells."""
import sys,json,re,random

from ru import score as sc

T='C:/Users/dbour/cypher-hunt500b/targets/solnze1921'
def load(fn):
    out={};cur=None
    for l in open(fn,encoding='utf8'):
        l=l.strip()
        if l.startswith('#'): cur=l[1:].split('|')[0].strip(); out[cur]=[]
        elif cur and l: out[cur]+=l.split()
    return out

def main():
  for lab,gs in load(sys.argv[1]).items():
      pairs=[g[-2:] for g in gs if re.fullmatch(r'\d{3,4}',g)]
      for c in 'c1 c2 c3 c4'.split():
          mp=json.load(open(f'{T}{c}/key.json',encoding='utf8'))['map']
          txt=''.join(mp.get(p,'') for p in pairs).replace('?','')
          real=sc(txt); cells=[mp.get('%02d'%i,'') for i in range(100)]; rng=random.Random(5); null=[]
          for _ in range(2000):
              rng.shuffle(cells); m2={'%02d'%i:cells[i] for i in range(100)}
              null.append(sc(''.join(m2.get(p,'') for p in pairs).replace('?','')))
          print(f'{lab} {c}: {len(pairs)} groups, score {real:.3f}, random-table max {max(null):.3f}, rank {sum(x>=real for x in null)}/2000 | {txt[:70]}')
  
if __name__=='__main__': main()
