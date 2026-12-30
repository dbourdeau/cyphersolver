import re,html,sys,os,glob
P=re.compile(r'(\b[cz][iy]f(?:r|er)[aeiou]\w*|\bcyfr\w*|\bxifr\w*|\bchiffr\w*|dechiffr\w*|\bGeheim(?:schrift|zeichen|alphabet)\w*|\bcipher\w*|\bcypher\w*|[ck]r[iy]ptogra\w*|per?m?utaci?t?ionem? alphabet\w*|alphabet(?:um|i|o)\b|secret\w* (?:litter|caract|scriptur)\w*|litter\w* (?:occult|secret|ignot)\w*|caract\w+ secret\w*|notis arcanis|unverständliche\w* Zeichen|unaufgelös\w*)',re.I)
done=set(open('grepped.txt').read().split()) if os.path.exists('grepped.txt') else set()
for f in sorted(glob.glob('st/*.txt')):
    i=os.path.basename(f)[:-4]
    if i in done: continue
    s=open(f,encoding='utf8',errors='replace').read(); a=s.find('<pre>'); s=html.unescape(s[a:] if a>0 else s); s=re.sub(r'-\n\s*','',s); s=re.sub(r'\s+',' ',s)
    H=list(P.finditer(s)); print(f'##### {i} {len(s)} chars, {len(H)} hits',flush=True)
    last=-999
    for m in H[:60]:
        if m.start()-last<250: continue
        last=m.start(); print('  ',f'{100*m.start()/len(s):.0f}%',s[max(0,m.start()-130):m.end()+150])
    open('grepped.txt','a').write(i+'\n')
