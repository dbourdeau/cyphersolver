# python3 etape2.py, compter3.py, compter4.py, compter-0007.py, then python3 build.py (from this folder): writes ../key.tsv, ../transcription.txt, ../decryption.txt, ../decryption.tsv
import re,contextlib,io,collections
buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(open('compter.py',encoding='utf8').read())
out.close()
G={l.split('\t')[0] for l in open('cle-gelee-0006.tsv',encoding='utf8') if l[0]!='#' and l.split('\t')[2]=='1'}
o=open('../key.tsv','w',encoding='utf8'); o.write('number\tvalue\tbasis\n')
for k in sorted(K,key=int):
    v,c=K[k]
    b='slip 0006 and its clear text, frozen before the test' if k in G else {'P':'clear text of 0007 (scans 0004-0005), after the test','D':'filled in between two equal values','C':'context, scans 0014-0076, three words or more','c':'context, one or two words'}[c]
    if k=='308': b='gloss of the time, scans 0016 and 0017'
    if k=='180': b='clear text of 0007; the frozen table had s from a doubtful number'
    if k=='142': v='e, f'; b='e in 0007 (dagen, partie); f in fond, scan 0004 left'
    if k=='154': b='IN DOUBT. context, one word (conuoi); scan 0067 has s where a number read 154 stands (ose, scan 0076), perhaps 184'
    if k=='168': b+='; one open number read 168 has another letter in the clear text of scan 0067 (conn, scan 0076): words with it are not counted as certain'
    if k=='131': o.write('130\tb\tgloss of the time on scan 0019 (baponne), one word, found after the failed test T1 and not used in it\n')
    o.write(f'{k}\t{v}\t{b}\n')
o.write('221\tfinances\tclear text of the passage on scan 0004 left (written ZZ1)\n')
clean=lambda s:re.sub(r'\s+',' ',s).strip()
def strip(s):
    s=s.split('#')[0].replace('18?[118]','18?').replace('{surchargé, peut-être barré : 187}','187?'); s=re.sub(r'\{(barr|soulign|trait|au-dessus de|écrit)[^}]*\}','',s)
    s=re.sub(r'\?\[(\d{3})\]',r'?<<\1>>',s); s=re.sub(r'\{(surcharg|ces mots|t surch|pli|B surch|Les :|que :)[^}]*\}','',s)
    s=re.sub(r'\[(?!\.\.\.|\d{3}\])[^\]]*\]','',s); s=re.sub(r'\((?:ligne coup|ligne|surch|soul|signe|\d+=|179|4 de|tache|dernier|milieu)[^)]*\)','',s)
    return s.replace('<<','[').replace('>>',']')
words={}
for l in open('lecture-suite-4.tsv',encoding='utf8'):
    a=l.rstrip('\n').split('\t')
    if a[0]!='piece': words.setdefault(a[0],[]).append(a)
raw=collections.OrderedDict()
for f in sorted(glob.glob('suite-A-L?.txt')):
    for l in open(f,encoding='utf8'):
        m=re.match(r'\s*(00\d\d[a-z]?)\s+(L\d+[a-z]?)\s?(.*)',l)
        if m: raw.setdefault(m[1],[]).append([m[2],strip(m[3])])
NUM=re.compile(r'(?<!\d)(\d{3})(\?\[[^\]]*\]|\?)?(?!\d)')
# doubt marks after the third copy and the fourth reader (nombres-fixes.tsv): a fixed number loses its mark, an open one shows every other reading
FX={}
for l in list(open('nombres-fixes.tsv',encoding='utf8'))[1:]:
    a=l.rstrip('\n').split('\t'); FX.setdefault(a[0],[]).append(a)
for pc in raw:
    k=0
    for x in raw[pc]:
        def sub(m):
            global k
            if pc not in FX or m[1] in('100','308') or (pc=='0075g' and x[0]=='L00'): return m[0]
            r=FX[pc][k]; k+=1; assert r[3][:3]==m[1],(pc,x,r)
            if r[7]=='oui': return r[8]
            o=sorted(({re.sub(r'\D','',y) for y in r[4:7]}|set(re.findall(r'\d{3}',m[2] or '')))-{m[1],''}); return m[1]+'?'+('['+'/'.join(o)+']' if o else '')
        x[1]=NUM.sub(sub,x[1])
    assert pc not in FX or k==len(FX[pc]),pc
tr=open('../transcription.txt','w',encoding='utf8'); de=open('../decryption.txt','w',encoding='utf8')
tr.write('# NL-HaNA 3.01.18 inv. 417. Copied from the images by Claude Opus agents (copy A, with two more blind copies and a fourth reader for the later letters), 23 December 2026; not checked by a person.\n# ?[ ] number still open and the other readings; [...] lost or not read; struck groups left out. Words in clear were copied once per copyist and are not proofread.\n')
de.write('# *word* = from cipher; *word(?)* = probable (see decryption.tsv); [...] lost or not read. The rest is in clear in the original. u stands for u and v, i for i and j.\n')
six=[l.rstrip('\n') for l in open('0006-copie-A.txt',encoding='utf8')]
tr.write('\n## scan 0006, slip\n# 4 and 9 not separated by this copyist: see NOTES.md\n'+'\n'.join(six)+'\n')
seven=[(m[1],strip(re.sub(r'\{[^}]*\}','',m[2]))) for m in re.finditer(r'^(L\d+b?)\s+(.*)$',open('copie-0007.txt',encoding='utf8').read(),re.M)]
tr.write('\n## scan 0007\n'+'\n'.join('0007 %s %s'%(a,clean(b)) for a,b in seven)+'\n')
def dec(pc,lines,ws,ids):
    # ws: list of (n,word,status); ids: order of number tokens
    de.write(f'\n## scan {pc}\n');
    toks=[(i,m.start()) for i,(n,s) in enumerate(lines) for m in NUM.finditer(s) if m[1] not in('100','308') and not(pc=='0075g' and n=='L00')]
    if sum(w[0] for w in ws)!=len(toks): print('ECART',pc,sum(w[0] for w in ws),len(toks),[(lines[i][0],sum(1 for t in toks if t[0]==i)) for i in range(len(lines))]); return
    idx={}; seq=ids if ids else list(range(len(toks))); p=0
    for n,w,st in ws:
        for q in range(n): idx[toks[seq[p+q]]]=(w,st) if q==0 else None
        p+=n
    assert p==len(toks),(pc,p,len(toks))
    for i,(n,s) in enumerate(lines):
        r='';e=0
        for m in NUM.finditer(s):
            r+=s[e:m.start()]; e=m.end(); k=(i,m.start())
            if k in idx:
                v=idx[k]
                r+=(' *'+('[...]' if v[1]=='trou' else v[0]+('(?)' if v[1]=='probable' else ''))+'* ') if v else '\x00'
            else: r+={'308':'*Fagel*'}.get(m[1],m[0])
        r+=s[e:]
        r=re.sub(r"(?<=\x00)[\s.,'/:=|\-–]+|[\s.,'/:=|\-–]+(?=\x00)",'',r).replace('\x00',' ').replace('**','* *')
        r=re.sub(r'\{au-dessus\s*(?::\s*)?\}','',r); r=re.sub(r'\{[^}:]*:\s*([^}]*)\}',r'<\1>',r); r=re.sub(r"\*\s*[.:'/=]+",'* ',r); r=clean(re.sub(r'(?<=\*)(?=[\w<{])(?=[^*]*(?:\*[^*]*\*[^*]*)*$)',' ',re.sub(r'\?\[[^\]]*\]','?',r)))
        r=r.replace('{au-dessus }','').replace('<*[...]* >','*[...]*'); r=clean(r)
        if r: de.write(f'{pc} {n} {r}\n')
w7=[]
for l in open('lecture-0007.tsv',encoding='utf8'):
    a=l.rstrip('\n').split('\t')
    if a[0]!='groupes_A':
        nm={'@LeRoy':'le Roy','@MrlePrince':'Mr le Prince','@cavalerie':'cavalerie','@infanterie':'infanterie','@Louvois':'Louvois','@Tournay':'Tournay'}.get(a[2],a[2])
        w7.append((len(a[0].split('.')),nm,'probable' if a[3]=='probable' else 'sur'))
dec('0007',[list(x) for x in seven],w7,None)
tsv=open('../decryption.tsv','w',encoding='utf8'); tsv.write('scan\tline\tnumbers\tletters_from_key\tword\tstatus\treason\n')
FR={'sur':'certain','probable':'probable','trou':'not read','code':'code known from the clear text','sur (table gelee 0006)':'certain, frozen table alone','sur (table etendue)':'certain, table extended after the test'}
RS={'copies en desaccord':'copies differ','groupe douteux':'doubtful number','nombre non fixé':'number still open','valeur rare ou absente':'value seen in one or two words, or none','ecart de lettre':'a letter differs','valeur contredite':'value 154 or 168, put in doubt by a clear text of the time','mot pris du clair 0067':'word from the clear text of scan 0067; the numbers give conn'}
rs=lambda s:'; '.join(RS[x] for x in s.split('; ') if x) or '-'
for l in open('lecture-0007.tsv',encoding='utf8'):
    a=l.rstrip('\n').split('\t')
    if a[0]!='groupes_A': tsv.write('\t'.join(['0007','',a[0],a[1],a[2].lstrip('@'),FR[a[3]],rs(a[4])])+'\n')
for pc in raw:
    tr.write(f'\n## scan {pc}\n'+'\n'.join(f'{pc} {n} {clean(s)}' for n,s in raw[pc] if clean(s))+'\n')
    if pc not in words:
        de.write(f'\n## scan {pc}\n'+''.join(f"{pc} {n} {clean(re.sub(r'{[^}:]*: *([^}]*)}',r'<\1>',s).replace('308','*Fagel*'))}\n" for n,s in raw[pc])); continue
    ws=[(len(a[2].split('.')),a[4],a[5]) for a in words[pc]]; ids=None
    if pc=='0053':
        t=[(n,m[1]) for n,s in raw[pc] for m in NUM.finditer(s)]; j=[k for k,x in enumerate(t) if x[0]=='L14c']
        ids=[k for k in range(len(t)) if k not in j]; e=max(q for q,k in enumerate(ids) if t[k][0]=='L15'); ids[e+1:e+1]=j
    dec(pc,raw[pc],ws,ids)
    for a in words[pc]: tsv.write('\t'.join([a[0],a[1],a[2],a[3],a[4],FR[a[5]],rs(a[6])])+'\n')
