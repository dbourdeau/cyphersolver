import os,re,sys
pat=re.compile(r"(?i)crypt(o|ic)|kryptogr|crittogr|cipher|encipher|undecipher|unintellig|meaningless|nonsens|gibberish|senza senso|privo di senso|incomprensibil|indecifr|non decifr|enigma|anagram|pseudo-?(inscr|script|iscri)|secret writ|isopseph|unexplained|makes? no sense|no (clear |obvious )?sense|scrambled|jumbled|reversed (letters|order)|letters? (in|of) (random|no)|abecedar|imitation (of )?(letters|writing|inscr)|cannot be (read|understood|interpreted)|not understood|illiterate")
for root in sys.argv[1:]:
    n=0
    for d,_,fs in os.walk(root):
        if '.git' in d: continue
        for f in fs:
            if not f.endswith('.xml'): continue
            n+=1
            b=open(os.path.join(d,f),encoding='utf8',errors='replace').read()
            i=b.find('</encodingDesc>')
            body=b
            e=re.search(r'<div[^>]*type="edition"[^>]*>(.*?)</div>',b,re.S)
            t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',e.group(1))).strip() if e else ''
            letters=len(re.sub(r'\W','',t))
            seen=set()
            for m in pat.finditer(body):
                k=m.group(0).lower()
                if k in seen: continue
                seen.add(k)
                c=re.sub(r'\s+',' ',re.sub(r'<[^>]*>|^[^<]*>|<[^>]*$',' ',body[max(0,m.start()-160):m.end()+160]))
                print(f"{f}\t{letters}\t{k}\t{c.strip()}\t|| {t[:200]}")
    print('ROOT',root,n)
