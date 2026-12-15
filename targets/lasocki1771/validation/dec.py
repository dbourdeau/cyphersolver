import json,sys
t=json.load(open(sys.argv[1]))
for l in open(sys.argv[2]):
    out=[]
    for n in l.split():
        v=t.get(n)
        out.append(('/'.join(v) if len(v)>1 else v[0]) if v else '['+n+']')
    print(' '.join(out))
