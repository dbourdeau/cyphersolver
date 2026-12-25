# show.py KEYJSON rec... : print words with provisional key (unknown groups stay as digits)
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
from common2 import words_of,parse
key=json.load(open(sys.argv[1]))
key={k:v for k,v in key.items() if not k.startswith('_')}
for r in sys.argv[2:]:
    print('==',r)
    out=[]
    for w in words_of(r,skip_damaged=False):
        out.append('.'.join(key.get(g,g) for g in w))
    print('  '.join(out))
