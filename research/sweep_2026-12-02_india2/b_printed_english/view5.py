import json,sys,re,glob
rows=[json.loads(l) for f in sorted(glob.glob('raw/ctx_*.jsonl')) for l in open(f,encoding='utf8')]
P=re.compile(r'(rest|remainder|portion|part|parts|passages?|paragraph|sentence)s?( of (the|this) (letter|despatch|dispatch|paragraph))? (is|are|was|were)? ?(in|written in|left in) (cy|ci)pher|in (cy|ci)pher[ ,]{0,3}(is |are |was )?(omitted|not (de)?(coded|ciphered|cyphered)|untranslated|undeciphered)|(cy|ci)pher.{0,60}(omitted|not (de)?(coded|ciphered|cyphered)|untranslated|undeciphered|unintelligible)|(un)?decoded|not (yet )?(de)?(coded|ciphered|cyphered)|key (to|of) (the|this) (cy|ci)pher|in numerals|letters? in (cy|ci)pher|cyphered letter|ciphered letter|in (cy|ci)pher\)|\[in (cy|ci)pher|in (a )?secret (language|character|writing|script)|letter in code|in code language|in code\b',re.I)
seen=set(); n=0
skip=re.compile(sys.argv[2]) if len(sys.argv)>2 else None
for r in rows:
    c=r[3]; m=P.search(c[100:500])
    if not m: continue
    k=(r[0],r[2]//600)
    if k in seen: continue
    seen.add(k)
    if skip and skip.search(r[0]): continue
    n+=1; print('##',r[0][-24:],r[2],'|',c[max(0,100+m.start()-130):100+m.end()+150].encode('ascii','replace').decode())
print(len(rows),n)
