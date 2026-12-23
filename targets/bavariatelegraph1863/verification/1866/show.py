import json,sys
sys.path.insert(0,'.')
from compare import A,B,ga,gb
f=sys.argv[1];J=json.load(open(f));J=J.get('T',J)
O=json.load(open('../bayhsta-wien1705-1864/transcriptions.json'))
for v in sys.argv[2:]:
    g=O[v]['g'].split() if v in O else gb(B[v])
    print('##',v,len(g),'couverts',sum(x in J for x in g));print(' '.join((J[x]['v'].replace(' ','_')+'/'+x if x in J else '<'+x+'>') for x in g))
