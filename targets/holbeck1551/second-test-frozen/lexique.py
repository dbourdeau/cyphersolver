import re,sys
def norm(w):
    w=w.lower().replace('y','i').replace('v','u').replace('j','i'); w=re.sub(r'(.)\1+',r'\1',w)
    if len(w)>2 and w.endswith('e'): w=w[:-1]
    return w
lex=set()
for f in sys.argv[1:]:
    for w in re.findall(r"[A-Za-z]+",open(f,errors='ignore').read()):
        if len(w)>1 or w.lower() in('a','i'): lex.add(norm(w))
print('\n'.join(sorted(lex)))
