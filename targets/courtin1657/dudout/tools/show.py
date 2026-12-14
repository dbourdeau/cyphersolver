import sys,json
sys.path.insert(0,'/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/courtin-1657/tools')
from common import load_segments
segs=load_segments(sys.argv[1]); key=json.load(open(sys.argv[2]))
for i,s in enumerate(segs):
    print(f'S{i+1:02d} '+' '.join(key.get(t,'['+t+']') for t in s))
