"""g2s.py G_FILE -> settled/S_<id>.txt : glosses kept as ^ lines (not used by the decoder); doubts in '# word N: letter K a or b' comments
become [ab] alternatives in that cipher word (doubts listed by the transcriber before any decoding). Unparsed comments are kept and printed."""
import re,sys,os
f=sys.argv[1]; id=os.path.basename(f)[2:-4].replace('_','')
out=[];unp=[]
for line in open(f).read().replace('æ','x').replace('Æ','X').split('\n'):
    if line.lstrip().startswith('#') or '{' not in line: out.append(line); continue
    body,_,com=line.partition('#')
    words=list(re.finditer(r'\{([^}]*)\}',body)); W=[m.group(1) for m in words]
    gl=re.findall(r'\{[^}]*\}(?:\[([^\]]*)\])?',body)
    wi=0 if len(W)==1 else None
    for seg in re.split(r'[;,](?= *(?:word|letter))',com):
        m=re.search(r'word (\d+):(.*)',seg)
        if m: wi=int(m.group(1))-1; rest=m.group(2)
        else: rest=seg
        rest=re.sub(r'(?:the )?last letter',lambda m:'letter 999',rest)
        for mm in re.finditer(r'letters? ([\d ,and]+?) (?:is |are )?(?:written like an? )?([a-zA-Zæ]+(?:[ ,/]+(?:or )?[a-zA-Zæ+]+)*)\b(?: or ([a-zA-Z+]+))?',rest):
            if wi is None or wi>=len(W): unp.append(seg.strip()); continue
            pos=[int(x) for x in re.findall(r'\d+',mm.group(1))]
            al=re.findall(r'\b([a-zA-Z])\b',mm.group(2)+' '+(mm.group(3) or ''))
            if len(al)<2: continue
            w=W[wi]; letters=re.findall(r'\[[^\]]+\]|.',w)
            pos=[len(letters) if p==999 else p for p in pos]
            for p in pos:
                if 0<p<=len(letters): letters[p-1]='['+''.join(dict.fromkeys(a.lower() for a in al))+']'
            W[wi]=''.join(letters)
    nb=body
    for m,w in reversed(list(zip(words,W))): nb=nb[:m.start()]+'{'+w+'}'+nb[m.end():]
    nb=re.sub(r'\[[^\]]*\]','',re.sub(r'\{([^}]*)\}',lambda m:'{'+m.group(1).replace('[','<').replace(']','>')+'}',nb))
    nb=re.sub(r'\{([^}]*)\}',lambda m:'{'+m.group(1).replace('<','[').replace('>',']')+'}',nb)
    out.append('^ glosses: '+' | '.join(g for g in gl)); out.append(nb+('  #'+com if com else ''))
open(f'settled/S_{id}.txt','w').write('# converted from '+f+' by code/g2s.py; [ab] = transcriber-listed doubt\n'+'\n'.join(out))
print(id, 'unparsed:', unp)
