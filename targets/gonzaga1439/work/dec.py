import sys, json
sys.path.insert(0,'C:/Users/dbour/cypher/targets/gonzaga1439/work')
import solve as S
K=json.load(open('C:/Users/dbour/cypher/targets/gonzaga1439/work/key_manual.json'))
which = S.tgt if 'tgt' in sys.argv else S.sib
for i,r in enumerate(which):
    print(i, ''.join(K.get(x,'['+x+']') for x in r))
