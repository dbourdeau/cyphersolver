import re,sys,difflib
def n(f):
    t=''.join(l for l in open(f) if not l.startswith('#')); t=t.replace('?','')
    return re.findall(r'\d+',t)
for p in ('51','54','61'):
    a=n(f'transcriptions/chiffre_p{p}.txt'); b=n(f'transcriptions/chiffre_p{p}_L2.txt'); s=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print(p,len(a),len(b),'egaux',sum(m.size for m in s.get_matching_blocks()))
    for o in s.get_opcodes():
        if o[0]!='equal': print('  ',a[max(0,o[1]-1):o[2]+1],b[max(0,o[3]-1):o[4]+1])
