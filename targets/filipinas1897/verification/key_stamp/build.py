# settled text (d1_unposted second copies) -> one line per telegram: cipher numbers, clear words in [..]; doubtful places with their other shapes kept
# run in the cavite1897 folder. Writes set4/settled.txt and set4/doubt.tsv; prints places where settled and first copy differ, never for held-back telegrams
import re,glob,os,difflib,sys
P="../../d1_unposted/philippines_copies/settled/"
HB=set(re.findall(r'f\d{4}_im\d{3}',open('freeze6_lot/LOT.txt').read().split('Besides')[0]))
first={};head={}
def nums(s): return [int(x) for x in re.findall(r'(?<!\d)(\d{2})(?!\d)',re.sub(r'\[[^\]]*\]','|',s))]
for f in sorted(glob.glob('set2/copy1_?.txt'))+sorted(glob.glob('set3/copy1_*.txt')):
    k=None
    for l in open(f):
        m=re.match(r'@(\S+)\s+(.*)',l)
        if m:
            k=m[1] if m[1].startswith('f') else 'f0170_'+m[1]; head[k]=m[2].split('|')[0].strip(); first[k]=[]
        elif k and l[0]!='#': first[k]+=nums(l)
for k,f in [('f0170_im433','t_first.txt'),('f0170_im162','civil/im162.txt'),('f0170_im185','civil/im185.txt'),('f6695_im564','civil/f6695_im564.txt'),('f8662_im924','civil/f8662_im924.txt'),('f8662_im951','civil/im951.txt')]:
    if k!='f0170_im433': first[k]=nums(' '.join(l for l in open(f) if l[0] not in '#@'))
# numbers that are in clear in the settled text: telegram -> list of (number, following/preceding word regex)
CLEAR=eval(open('set4/clear.txt').read()) if os.path.exists('set4/clear.txt') else {}
out=[];dt=[]
for f in sorted(glob.glob(P+'*.txt')):
    k=os.path.basename(f)[:-4]; k=k if k.startswith('f') else 'f0170_'+k
    ls=[l.rstrip('\n') for l in open(f) if l.strip() and l[0]!='#']
    # body starts after the heading line with Clave; if none, everything
    i0=0
    for i,l in enumerate(ls):
        if re.search(r'Clave|en 17\b',l): i0=i; break
    t=' / '.join(ls[i0:])
    t=re.sub(r'\{[^{}]*\}',' ',t) if k!='f9354_im296' else re.sub(r'\{(92)\[98,42\]†\}',' ',t)
    t=t.replace('^','')
    for a,b in CLEAR.get(k,[]): 
        if not re.search(a,t): print('!! clear rule not found',k,a)
        t=re.sub(a,b,t,count=1)
    toks=[(m.start(),m.end(),int(m[1]),m[2] or '',bool(m[3])) for m in re.finditer(r'(?<![\d.,])(\d{2})(?![\d])(\[[^\]]*\]|\(\d+[^)]*\))?(†)?',t)]
    seq=[x[2] for x in toks]; fs=first.get(k)
    DROP={'f6695_im551':[20],'f6695_im558':[30],'f9354_im294':[83],'f0170_im414':[10],'f0170_im433':[1],'f0170_im445R_second_page_S09':[1,2]}.get(k,[])
    ops=difflib.SequenceMatcher(None,fs or [],seq,autojunk=False).get_opcodes() if fs else []
    drop={d-1 for d in DROP}
    if ops and ops[0][0]=='insert': drop|=set(range(ops[0][3],ops[0][4]))   # heading and clear numbers before the cipher
    s='';p=0;q=0;st=0
    for n,(a,b,v,alt,dag) in enumerate(toks):
        if n in drop:
            s+=t[p:a]+' n'+'IVXLCDM'[v%7]+'n '; p=b; continue   # number in clear, kept out of the count
        q+=1
        s+=t[p:a]+str(v)+('?' if alt else ''); p=b
        if alt or dag: dt.append((k,q,v,alt.strip('[]()'),'decided' if dag else '',t[max(0,a-12):b+12].replace('\t',' ')))
    s+=t[p:]
    seq=[v for n,v in enumerate(seq) if n not in drop]
    s=re.sub(r'(?:(?![/|])[^\d?]){0,3}[A-Za-zÁÉÍÓÚÑáéíóúñºª"(][^\d/]*',lambda m:' ['+m[0].strip()+'] ',s)
    s=re.sub(r'\] */ *\[',' ',s); s=re.sub(r'\s+',' ',s)
    out.append((k,s,len(seq)))
    if fs is None: print(k,'no first copy',len(seq)); continue
    if k in HB: continue
    for op,a,b,c,d in difflib.SequenceMatcher(None,fs,seq,autojunk=False).get_opcodes():
        if op!='equal': print(k,op,'first',fs[a:b],'settled',seq[c:d],'at',c+1,'…',t[max(0,toks[c][0]-15) if c<len(toks) else 0:(toks[min(d,len(toks)-1)][1]+6)][:90] if toks else '')
with open('set4/settled.txt','w') as o:
    o.write('# numbers of the settled texts; clear words in [..]; N? = other shapes in doubt.tsv\n')
    for k,s,n in out: o.write(f'@{k} {head.get(k,"? 0")} | {n} numbers\n{s}\n')
with open('set4/doubt.tsv','w') as o:
    o.write('telegram\tposition\tsettled\tother_shapes\tdecided\tcontext\n')
    for r in dt: o.write('\t'.join(map(str,r))+'\n')
print(len(out),sum(n for *_,n in out),len(dt))
