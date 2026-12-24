import json,sys
base=json.load(open('k1.json'))
add=dict(l.split('=') for l in sys.argv[2].split())
base.update(add); json.dump(base,open(sys.argv[1],'w'),indent=0)
