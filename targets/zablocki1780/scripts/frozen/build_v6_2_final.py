# build_v6_2_final.py = scripts/build_v6_2.py (md5 in the inputs list) with the changes below, made for the v6.2 freeze. The old script is untouched.
#  C1 P96: conf S in P96/align_No96.txt was set by rule from key v6.1 (P96 NOTES), so it is not an independent S: every P96 S token is read as P (it still counts as a context; it cannot make a code S on its own).
#  C2 P188: the two tokens named in P188/ADDENDUM.md are applied as X (R04 pos 3 2485=corps/X, R05 pos 3 247=là-dessus/X); ADDENDUM.md is md5-checked against FREEZE_ADDENDUM.txt. The frozen align file is not edited.
#  C3 '[del]=?/N' tokens (a group struck out in the cipher, P66) are skipped and counted on their own; they are not groups.
#  C4 P66: the unaligned tail (14s7:L03 pos 10 to the end; the clear copy's last leaf is missing) is dropped whole: it makes no observation, no N code and no n_seen. Every dropped token must be N or X, or the build stops.
#  C5 tag 'v6_2' writes key/key_v6_2.tsv, key/key_v6_2_preaudit.tsv, key/key_v6_2_report.txt (no doubled tag); the list of every input file read, with md5, goes to key/key_v6_2_inputs.txt (or key_v6_2_<tag>_inputs.txt).
#  C6 report only: a 'codes split' section (bare code against its lettered forms; codes that are new against v6.1 beside a v6.1 code) and the whole report printed. No rule of the build or of the audit is changed.
# Key v6.2 merge + build + alphabetical audit. Writes NEW files only (key/key_v6_2_<tag>_preaudit.tsv, key/key_v6_2_<tag>.tsv, key/key_v6_2_<tag>_report.txt). No decode, no scoring.
# Run: python3 -I scripts/build_v6_2.py <tag> [--p all | --p 66,71,...] [--mode syll_ij_uv]
# Sources, in this order:
#   v5      transcription/align_A_v5.txt                      (glossed pages, ZbPop 423, 1789)
#   v61     transcription/align_v6_2_base.txt                 (the frozen v6.1 pairs with the 9 token changes of scripts/fix_v6_2.py)
#   own62   transcription/v62parts/No*.txt                    (pairs added by the key-building agent for v6.2)
#   P<No>   <workdir>/zablocki_pairs/P<No>/align_No<No>.txt (parallel agents) -- read ONLY if P<No>/FREEZE.txt lists the align file with an md5 that matches the file on disk
#           (the same test as md5sum -c on that line) and, with --p <list>, only if <No> is in the list given by the main chat. Folders are opened read-only.
# Two-context rule (unchanged from v5/v6/v6.1): S or P needs >=2 contexts with the same normalised value (S if one of them is an S alignment, else P); one context, or no agreement, = T.
# Left out: tokens marked X or N, groups ending in '?', value '?'. A group with a small letter under it (2770a) is its own code. v5 subscripts as in v5 (used only when a code has no unflagged context).
# Refused: any token of a despatch in a held-out set or next to one, and any line naming a barred or closed cipher scan (list below). Such a file is rejected whole and reported.
# Alphabetical audit (refined order model, as in the scorer's audit of key v6): bare S/P codes in table order (codes >= 1790 first, then 1-1789; 3370+ = stops, marks and numerals, not audited);
#   sort key of a value: letters only, accents stripped, J read as I and V as U; inside each initial letter a block of syllables comes first (1-2 letters, or consonant+consonant+vowel, 'qu'+vowel;
#   shorter first, then alphabetical), then the words in alphabetical order. Modes: syll_ij_uv (as asked: I=J, U=V everywhere), syll_init (I=J, U=V for the initial letter only),
#   syll_init_names (as syll_init, and values written with a capital - names and titles - close each letter section). All modes are run and their longest runs reported. A bare S/P code that lies on NO longest non-decreasing run drops to T. Lettered codes are checked against their
#   neighbours for the report only. T and N codes are not touched. No twin codes merged, no class I values made, no value changed or added by the audit.
import re, collections, unicodedata, os, sys, glob, hashlib
tag=sys.argv[1]; args=sys.argv[2:]
plist='all'; mode='syll_init'; protect=0
for i,a in enumerate(args):
    if a=='--p': plist=args[i+1]
    if a=='--mode': mode=args[i+1]
    if a=='--protect': protect=int(args[i+1])   # 0 = off. N>0: a bare S/P code with N or more agreeing contexts is not dropped by the audit, only flagged
T='transcription/'; PDIR='<workdir>/zablocki_pairs/'
HELD={119,176,205,108,162,185}; NEAR={118,120,175,177,107,109,161,163,184,186}
BARSCAN=set(range(25,36))|set(range(58,69))|set(range(80,93))|set(range(134,146))|set(range(182,195))|{99,100,116,117,177,178,179,205,206,221,222,248,249}
def norm(v):
    v=unicodedata.normalize('NFD',v.lower()); v=''.join(c for c in v if unicodedata.category(c)!='Mn')
    return v.replace('-','').replace('_',' ').strip()
subs=set()
for l in open(T+'subscripts_v2.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('scan'): continue
    s,line,pos,*_=l.rstrip('\n').split('\t'); subs.add((s,line,int(pos)))
obs=collections.defaultdict(list); stats=collections.OrderedDict(); R=[]; INPUTS=[]
md5f=lambda p: hashlib.md5(open(p,'rb').read()).hexdigest()
OVR={('P188','14s227:R04',3):('2485','correspondance','S','corps','X'),('P188','14s227:R05',3):('247','?','X','là-dessus','X')}   # C2: (group, old value, old conf, new value, new conf)
def p66tail(label,pos):   # C4
    m=re.fullmatch(r'14s7:L(\d+)',label)
    return bool(m) and (int(m.group(1))>3 or (int(m.group(1))==3 and pos>=10))
def read(path,src):
    st=collections.Counter(); new=[]; INPUTS.append((src,path,md5f(path)))
    for l in open(path,encoding='utf8'):
        m=re.match(r'(\d+) (\S+) \| (.*)',l.rstrip('\n'))
        if not m: continue
        if src!='v5':
            no=int(m.group(1)); sc=re.match(r'14s(\d+)',m.group(2))
            if no in HELD|NEAR or (sc and int(sc.group(1)) in BARSCAN): return 'REFUSED: line "%s %s" is a held-out, neighbouring or barred despatch/scan'%(m.group(1),m.group(2))
        st['lines']+=1
        for i,t in enumerate(m.group(3).split()):
            if '=' not in t or '/' not in t.split('=',1)[1]: st['malformed token skipped']+=1; continue
            g,rest=t.split('=',1); val,conf=rest.rsplit('/',1); und=g.startswith('~'); g=g.lstrip('~≈')
            if g=='[del]': st['[del] skipped']+=1; continue                                   # C3
            if src=='P66' and p66tail(m.group(2),i+1):                                         # C4
                assert conf in ('N','X'), 'P66 tail token is not N/X: '+t
                st['P66 tail dropped']+=1; continue
            st['tokens']+=1; addm=''
            if (src,m.group(2),i+1) in OVR:                                                    # C2
                og,ov,oc,nv,nc=OVR[(src,m.group(2),i+1)]; assert (g,val,conf)==(og,ov,oc), 'addendum token not as expected: '+t
                val,conf=nv,nc; st['addendum applied']+=1; addm='[addendum]'
            if src=='P96' and conf=='S': conf='P'; st['P96 S read as P']+=1                    # C1
            if conf not in ('S','P','T','X','N'): st['malformed token skipped']+=1; continue
            if g.endswith('?') or not re.fullmatch(r'\d+[a-z]?',g): st['unsure/odd group left out']+=1; continue
            if src=='v5': ev='423s%s:%s/%d'%(m.group(1),m.group(2),i+1); sub=(m.group(1),m.group(2),i+1) in subs; ev+='[sub]' if sub else ''
            else: ev='No%s:%s/%d'%(m.group(1),m.group(2),i+1)+('[underlined]' if und else '')+addm; sub=False
            if conf in 'XN' or val=='?': st[('X' if conf=='X' else 'N')+' left out']+=1
            else: st['used (S/P/T)']+=1
            new.append((g,(val,conf,ev,sub,src)))
    for g,o in new: obs[g].append(o)
    stats[src]=st; return 'ok'
R.append('key v6.2 build report, tag %s, order model %s, protect %d, P folders asked: %s; script scripts/build_v6_2_final.py (changes C1-C6 in its head)'%(tag,mode,protect,plist))
read(T+'align_A_v5.txt','v5'); read(T+'align_v6_2_base.txt','v61')
for f in sorted(glob.glob(T+'v62parts/No*.txt')):
    r=read(f,'own62:'+os.path.basename(f)[:-4]); R.append('own part %s: %s'%(f,r))
R.append('P folders (FREEZE.txt check = md5 of the align file as listed in FREEZE.txt against the file on disk):')
want=None if plist=='all' else {x for x in plist.split(',') if x}
if plist=='none': want=set()
for d in sorted(glob.glob(PDIR+'P*'),key=lambda d:int(re.sub(r'\D','',os.path.basename(d)) or 0)):
    no=re.sub(r'\D','',os.path.basename(d)); al='%s/align_No%s.txt'%(d,no); fz=d+'/FREEZE.txt'
    if want is not None and no not in want: R.append('  P%s: not in the list given, skipped'%no); continue
    if not os.path.exists(al) or not os.path.exists(fz): R.append('  P%s: no align file or no FREEZE.txt yet, skipped'%no); continue
    md5=hashlib.md5(open(al,'rb').read()).hexdigest(); listed=[m.group(1) for l in open(fz,encoding='utf8',errors='replace') for m in [re.match(r'([0-9a-f]{32})\s+\*?(\S+)',l.strip())] if m and os.path.basename(m.group(2))==os.path.basename(al)]
    if not listed: R.append('  P%s: align file not listed in FREEZE.txt, skipped'%no); continue
    if md5 not in listed: R.append('  P%s: md5 MISMATCH (disk %s, FREEZE %s), skipped'%(no,md5,','.join(listed))); continue
    extra=''
    if no=='188':   # C2: the addendum must verify too
        ad=d+'/ADDENDUM.md'; fa=d+'/FREEZE_ADDENDUM.txt'; lst=[m.group(1) for l in open(fa,encoding='utf8') for m in [re.match(r'([0-9a-f]{32})\s+ADDENDUM\.md',l.strip())] if m]
        assert lst==[md5f(ad)], 'P188 ADDENDUM.md does not verify'; INPUTS.append(('P188 addendum',ad,md5f(ad))); extra='; ADDENDUM.md verifies (md5 %s), 2 tokens applied as X'%md5f(ad)
    r=read(al,'P'+no); R.append('  P%s: FREEZE verifies (md5 %s): %s%s'%(no,md5,r,extra))
if want:
    for no in sorted(want-{re.sub(r'\D','',os.path.basename(d)) for d in glob.glob(PDIR+'P*')}): R.append('  P%s: asked for but no folder found'%no)
R.append('token counts by source (lines; tokens; used S/P/T; X left out; N left out; unsure group left out; malformed):')
tot=collections.Counter()
for s,st in stats.items():
    R.append('  %-22s lines %4d  tokens %5d  used %5d  X %4d  N %4d  unsure %3d  malformed %d'%(s,st['lines'],st['tokens'],st['used (S/P/T)'],st['X left out'],st['N left out'],st['unsure/odd group left out'],st['malformed token skipped'])); tot.update(st)
R.append('  %-22s lines %4d  tokens %5d  used %5d  X %4d  N %4d  unsure %3d  malformed %d'%('TOTAL',tot['lines'],tot['tokens'],tot['used (S/P/T)'],tot['X left out'],tot['N left out'],tot['unsure/odd group left out'],tot['malformed token skipped']))
R.append('not in the token counts above: [del] tokens skipped %d (P66); P66 unaligned tail dropped %d tokens (all N or X). Inside the counts: P96 S tokens read as P %d; P188 addendum tokens set to X %d'%(tot['[del] skipped'],tot['P66 tail dropped'],tot['P96 S read as P'],tot['addendum applied']))
cs=collections.Counter((x[4],x[1]) for L in obs.values() for x in L if x[0]!='?' and x[1] in 'SPT')
R.append('conf of the used tokens by source (after C1, C2): '+'; '.join('%s S %d P %d T %d'%(s,cs[(s,'S')],cs[(s,'P')],cs[(s,'T')]) for s in stats))
rank={'S':3,'P':2,'T':1}; rows=[]
for g,L in obs.items():
    good=[x for x in L if x[0]!='?' and x[1] in 'SPT']
    full=[x for x in good if not x[3]] or good
    ev=' ; '.join('%s[%s/%s]'%(e,v,c) for v,c,e,s,src in L)
    srcs='+'.join(sorted(set(x[4].split(':')[0] for x in L)))
    if not full: rows.append([g,'?','N',len(L),'','own',srcs,ev]); continue
    cnt=collections.Counter(norm(x[0]) for x in full)
    best=max(cnt,key=lambda k:(cnt[k],max(rank[x[1]] for x in full if norm(x[0])==k),sum(x[4]!='v5' for x in full if norm(x[0])==k),k))
    agree=[x for x in full if norm(x[0])==best]
    others=sorted(set(norm(x[0]) for x in good if norm(x[0])!=best))
    top=max(agree,key=lambda x:rank[x[1]])[1]
    st=('S' if top=='S' else 'P') if len(agree)>=2 else 'T'
    rows.append([g,agree[0][0],st,len(L),'|'.join(others),'own',srcs,ev])
num=lambda g:int(re.match(r'\d+',g).group())
rows.sort(key=lambda r:(num(r[0]),r[0]))
stem='key/key_v6_2' if tag=='v6_2' else 'key/key_v6_2_%s'%tag; pre=stem+'_preaudit.tsv'; fin=stem+'.tsv'; rep=stem+'_report.txt'; inp=stem+'_inputs.txt'
for f in (pre,fin,rep,inp): assert not os.path.exists(f) or os.environ.get('OVERWRITE_V6_2')=='1', f+' exists'
HEAD=['# Key v6.2 (%s), later-1789 Zablocki code (Berlin despatches 1789-1791). Built by scripts/build_v6_2_final.py from align_A_v5.txt (glossed pages, ZbPop 423), align_v6_2_base.txt, v62parts and the verified P folders (ZbPop 14 against the clear copies in ZbPop 372/373).\n'%tag,
 '# status: S strong, P probable (both need two or more agreeing contexts), T tentative (one context or no agreement), N seen but no value. source: own = our recovery from adjacent or parallel plaintext of the time; cabinet 0; ciphertext-only 0.\n',
 '# Read by AI tools (several AI readers for the pairs); no person has checked each group by hand.\n']
with open(pre,'w',encoding='utf8') as f:
    f.writelines(HEAD); f.write('code\tvalue\tstatus\tn_seen\tother_values\tsource\tseen_in\tevidence\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
c=collections.Counter(r[2] for r in rows)
R.append('PRE-AUDIT codes (types) %d: S %d, P %d, T %d, N %d'%(len(rows),c['S'],c['P'],c['T'],c['N']))
# ---- alphabetical audit
VOW='aeiouy'
def letters(v):
    v=unicodedata.normalize('NFD',v.lower()); return ''.join(ch for ch in v if ch.isalpha() and unicodedata.category(ch)!='Mn')
def syll(k): return len(k)<=2 or (len(k)==3 and k[0] not in VOW and k[2] in VOW and (k[1] not in VOW or k[:2]=='qu'))
ABBR={'mr':'monsieur','vmte':'votremajeste','pce':'prince','pcesse':'princesse','cte':'comte','sr':'sieur'}   # abbreviations sort as the word they stand for
def skey(v,m):
    k=letters(v); k=ABBR.get(k,k)
    if m=='plain' or not k: return k
    if 'init' in m:   # I=J and U=V for the INITIAL letter only (the letter section of the table); inside a word u and v, i and j keep their own places
        k=k[0].replace('j','i').replace('v','u')+k[1:]
    else:
        if 'ij' in m: k=k.replace('j','i')
        if 'uv' in m: k=k.replace('v','u')
    if 'names' in m and not syll(k) and v.lstrip('-')[:1].isupper() and letters(v)[:1]!='':   # proper names and titles (written with a capital) close each letter section
        return k[0]+'2'+k
    return k[0]+('0'+str(len(k)) if syll(k) else '1')+k
def lis(keys):
    n=len(keys); f=[1]*n; g=[1]*n
    for i in range(n):
        for j in range(i):
            if keys[j]<=keys[i] and f[j]+1>f[i]: f[i]=f[j]+1
    for i in range(n-1,-1,-1):
        for j in range(i+1,n):
            if keys[i]<=keys[j] and g[j]+1>g[i]: g[i]=g[j]+1
    L=max(f) if f else 0; return L,[f[i]+g[i]-1==L for i in range(n)]
trank=lambda n:(0 if n>=1790 else 1,n)
bare=sorted([r for r in rows if r[2] in 'SP' and r[0].isdigit() and num(r[0])<3370 and letters(r[1])],key=lambda r:trank(num(r[0])))
lens={m:lis([skey(r[1],m) for r in bare])[0] for m in ('plain','syll','syll_ij','syll_ij_uv','syll_init','syll_init_names')}
L,on=lis([skey(r[1],mode) for r in bare]); out={bare[i][0] for i in range(len(bare)) if not on[i]}
nagree=lambda r: sum(1 for x in obs[r[0]] if x[1] in 'SPT' and x[0]!='?' and norm(x[0])==norm(r[1]))
prot={r[0] for r in bare if r[0] in out and protect and nagree(r)>=protect}; drop=out-prot
R.append('ALPHABETICAL AUDIT: bare S/P codes audited %d; longest run by order model: %s; model used: %s; longest run %d; on no longest run: %d; protect threshold %d (0 = off): kept and flagged %d; dropped to T: %d'%(len(bare),', '.join('%s %d'%kv for kv in lens.items()),mode,L,len(out),protect,len(prot),len(drop)))
for r in bare:
    if r[0] in prot: R.append('  out of run but kept (%d agreeing contexts of %d seen) %s\t%s\t%s'%(nagree(r),r[3],r[0],r[1],r[2]))
for r in bare:
    if r[0] in drop: R.append('  dropped %s\t%s\t%s -> T\t(%d contexts)'%(r[0],r[1],r[2],r[3]))
keptk=[(trank(num(r[0])),skey(r[1],mode)) for r in bare if r[0] not in drop]
lett=[r for r in rows if r[2] in 'SP' and not r[0].isdigit() and num(r[0])<3370 and letters(r[1])]; lout=[]
for r in lett:
    p=trank(num(r[0])); k=skey(r[1],mode); lo=[kk for pp,kk in keptk if pp<=p]; hi=[kk for pp,kk in keptk if pp>p]
    if (lo and k[0]<lo[-1][0]) or (hi and k[0]>hi[0][0]): lout.append(r)
R.append('lettered S/P codes %d; outside the initial letter of their neighbours (report only, not changed): %d: %s'%(len(lett),len(lout),' '.join('%s=%s'%(r[0],r[1]) for r in lout)))
with open(fin,'w',encoding='utf8') as f:
    for h in HEAD: f.write(h.replace('Built by scripts/build_v6_2_final.py','Built and audited by scripts/build_v6_2_final.py'))
    f.write('# After the alphabetical audit (order model %s): bare S/P codes on no longest alphabetical run are set to T; column audit = kept / dropped(from S|P) / not_audited.\n'%mode)
    f.write('code\tvalue\tstatus\tn_seen\tother_values\tsource\tseen_in\tevidence\taudit\n')
    bset={r[0] for r in bare}
    for r in rows:
        if r[0] in drop: a='dropped(from %s)'%r[2]; r=r[:2]+['T']+r[3:]
        elif r[0] in prot: a='kept(out of run, protected)'
        elif r[0] in bset: a='kept'
        else: a='not_audited'
        f.write('\t'.join(map(str,r))+'\t'+a+'\n')
k62={}
for l in open(fin,encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if p[0][:1].isdigit(): k62[p[0]]=p
c=collections.Counter(p[2] for p in k62.values())
R.append('KEY AFTER AUDIT codes (types) %d: S %d, P %d, T %d, N %d'%(len(k62),c['S'],c['P'],c['T'],c['N']))
R.append('codes by where seen (top 12): '+', '.join('%s=%d'%kv for kv in collections.Counter(p[6] for p in k62.values()).most_common(12)))
# ---- comparison with the frozen key v6.1
k61={}
for l in open('key/key_v6_1.tsv',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>3 and p[0][:1].isdigit(): k61[p[0]]=(p[1],p[2])
srt=lambda g:(num(g),g)
gone=sorted([g for g in k61 if g not in k62],key=srt); new=[g for g in k62 if g not in k61]
changed=[(g,k61[g],(k62[g][1],k62[g][2])) for g in sorted(k61,key=srt) if g in k62 and k61[g][0]!='?' and k62[g][1]!='?' and norm(k61[g][0])!=norm(k62[g][1])]
stat=[(g,k61[g][1],k62[g][2]) for g in k61 if g in k62 and k61[g][1]!=k62[g][2]]
up=sum(1 for g,a,b in stat if 'NTPS'.index(b)>'NTPS'.index(a))
cn=collections.Counter(k62[g][2] for g in new)
R.append('against key v6.1 (%d codes): still present %d, no longer present %d (%s); new codes %d (S %d, P %d, T %d, N %d; with a letter under the group %d)'%(len(k61),len(k61)-len(gone),len(gone),' '.join(gone),len(new),cn['S'],cn['P'],cn['T'],cn['N'],sum(1 for g in new if not g.isdigit())))
R.append('status changed %d (raised %d, lowered %d); S/P in v6.1 that are T or N now: %s'%(len(stat),up,len(stat)-up,' '.join('%s(%s->%s)'%x for x in sorted(stat,key=lambda x:srt(x[0])) if x[1] in 'SP' and x[2] in 'TN')))
R.append('values changed from v6.1 (normalised value differs): %d, of which S or P in v6.1: %d'%(len(changed),sum(1 for g,a,b in changed if a[1] in 'SP')))
for g,a,b in changed: R.append('  %s\tv6.1 %s/%s\t-> v6.2 %s/%s\tother: %s'%(g,a[0],a[1],b[0],b[1],k62[g][4]))
R.append('codes with more than one value seen: %d (S/P among them: %d)'%(sum(1 for p in k62.values() if p[4]),sum(1 for p in k62.values() if p[4] and p[2] in 'SP')))
# ---- C6 codes split
let62=sorted([g for g in k62 if not g.isdigit()],key=srt); let61=[g for g in k61 if not g.isdigit()]
bybare=collections.defaultdict(list)
for g in let62: bybare[str(num(g))].append(g)
both=[b for b in sorted(bybare,key=int) if b in k62]
newsplit=[g for g in let62 if g not in k61 and str(num(g)) in k61]
R.append('CODES SPLIT (a group with a small letter under it is its own code): lettered codes %d (v6.1: %d) on %d bare numbers; bare numbers that have both the bare code and a lettered form in v6.2: %d; lettered codes new in v6.2 whose bare number was already a code in v6.1: %d'%(len(let62),len(let61),len(bybare),len(both),len(newsplit)))
R.append('  new lettered forms beside a v6.1 bare code: '+' ; '.join('%s=%s/%s (bare %s=%s/%s)'%(g,k62[g][1],k62[g][2],num(g),k62[str(num(g))][1] if str(num(g)) in k62 else '-',k62[str(num(g))][2] if str(num(g)) in k62 else '-') for g in newsplit))
R.append('  new codes by where seen: '+', '.join('%s=%d'%kv for kv in collections.Counter(k62[g][6] for g in new).most_common()))
R.append('INPUT FILES READ (md5; full list in %s):'%inp)
INPUTS.append(('subscripts','transcription/subscripts_v2.tsv',md5f('transcription/subscripts_v2.tsv'))); INPUTS.append(('compare','key/key_v6_1.tsv',md5f('key/key_v6_1.tsv'))); INPUTS.append(('base script','scripts/build_v6_2.py',md5f('scripts/build_v6_2.py')))
for s_,p_,m_ in INPUTS: R.append('  %s  %s  (%s)'%(m_,p_,s_))
open(inp,'w',encoding='utf8').write('# inputs read by scripts/build_v6_2_final.py for tag %s: md5, path, role. P folders are read-only and were not edited.\n'%tag+''.join('%s  %s\t%s\n'%(m_,p_,s_) for s_,p_,m_ in INPUTS))
open(rep,'w',encoding='utf8').write('\n'.join(R)+'\n'); print('\n'.join(R))
