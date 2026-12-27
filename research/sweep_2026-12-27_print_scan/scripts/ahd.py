import re,glob,sys
sys.stdout.reconfigure(encoding='utf8')
P=re.compile(r"(geheimschr\w*|chiffr\w*|kryptogr\w*|unverst[aä]nd\w*|unerkl[aä]r\w*|r[aä]t?h?selhaft\w*|nicht zu (?:deuten|entziffern|lesen|enträtseln)|verstehe ich nicht|weiss ich nicht zu\w*|undeutbar\w*|unentziffer\w*)",re.I)
for f in sorted(glob.glob('*.txt')):
    t=open(f,encoding='utf8',errors='replace').read(); n=0
    for m in P.finditer(t):
        c=re.sub(r'\s+',' ',t[max(0,m.start()-170):m.end()+170]); n+=1; print('@@',f[15:18],m.group(1),'|',c)
    print('==',f,n)
