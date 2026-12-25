import sys,random,re
sys.path.insert(0,sys.argv[1]+'/tools/holdout'); import measure as m
T=sys.argv[1]+'/targets/'
key=m.load_key(T+'zablocki1789/lot3/key_B_v3_SP.tsv'); lex={m.norm(w) for w in open(T+'zablocki1789/verification/lexicon_1790-93.txt')}
for i in range(1,6):
    g=[];
    for l in open(T+f'jablonowski1791/tests/pairs_1792/tx/pair{i}.txt'):
        if l.startswith('C '): g+=['?' if '?' in x else x for x in l.split()[1:] if x not in('-','--')]
    for sub in (g,g[:450]):
        s=m.score_lex(sub,key,lex,5,2); codes=sorted({x for x in sub if x in key}); vals=[key[c] for c in codes]; r=random.Random(20261224); cs=[]
        for _ in range(300):
            r.shuffle(vals); cs.append(m.score_lex(sub,dict(zip(codes,vals)),lex,5,2))
        print('published pair',i,len(sub),'groups lex',round(s,4),'best control',round(max(cs),4))
