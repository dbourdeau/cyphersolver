import sys,importlib.util
spec=importlib.util.spec_from_file_location('d','decode_v1.0.py'); d=importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
for h,u in d.parse(sys.argv[2]):
    print(h[:7]); out=[]
    for x in d.words(u):
        if x[0]!='w': continue
        if all(c[1] in d.key for c in x[1]): out.append('%s(%d)'%(d.dec(x[1]),len(x[1])))
    print(' '.join(out))
