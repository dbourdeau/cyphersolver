import json,glob,re
def key(s): return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)',s)]
num=lambda x:int(re.match(r'\d+',x)[0])
for d,lst in (('b','bam.lst'),('k','k.lst'),('pk','park.lst')):
    out=[];pages=0
    for f in glob.glob(d+'/*/done'):
        j=json.load(open(f,encoding='utf8')); g=list(j['got'].values()) if isinstance(j['got'],dict) else j['got']
        pages+=len(g)
        g=[re.sub(r' \(\d+\)','',str(x)) for x in g]
        g=sorted({x for x in g if re.match(r'\d+[rv]?$',x)},key=lambda x:(num(x),x[-1]))
        n=[num(x) for x in g]
        if len(g)<3: s=', '.join(g)
        else:
            i=max(range(1,len(n)),key=lambda i:n[i]-n[i-1]); s=f"{g[0]}-{g[i-1]}, {g[i]}-{g[-1]}"
        out.append((j['sm'].replace('_',' '),s))
    out.sort(key=lambda x:key(x[0]))
    open(f'seen_{d}.txt','w',encoding='utf8').write('; '.join(f'{a} ({s})' for a,s in out))
    L=[l.rstrip('\n').split('\t') for l in open(lst,encoding='utf8')]
    norm=lambda s:s.replace(' ','').replace('_','').replace('Msc.','')
    done={norm(a) for a,_ in out}; rem=[x[1] for x in L if norm(x[1]) not in done]
    print(d,len(out),pages,'left',len(rem),'; '.join(rem))
