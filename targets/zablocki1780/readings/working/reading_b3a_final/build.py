import re,os,sys,collections
sys.path.insert(0,'<workdir>/zab_reading_b3a')
import gaps
KEYF='<workdir>/zablocki1780/key/key_v6_3.tsv'
key={}
for l in open(KEYF,encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    t=l.rstrip('\n').split('\t')
    if t[0]=='code': continue
    key[t[0]]=t
def sk(c):
    m=re.match(r'(\d+)([a-z]*)',c); return (int(m.group(1)),m.group(2))
codes=sorted(key,key=sk)
def nbr(c,strong):
    k=sk(c); ok=lambda x: key[x][1] not in('?','') and (key[x][2] in('S','P') if strong else key[x][2] in('S','P','T'))
    lo=[x for x in codes if sk(x)<k and ok(x)]; hi=[x for x in codes if sk(x)>k and ok(x)]
    f=lambda x: f"{x} {key[x][1]} ({key[x][2]})" if x else '-'
    return f(lo[-1] if lo else None), f(hi[0] if hi else None)
STOP={'3371','3377','3378','3380','3381','3382','3383','3374'}
DES=[('274','No 274','Berlin, 28 Jul 1792'),('275','No 275','Berlin, 31 Jul 1792'),('279','No 279','Berlin, 14 Aug 1792'),
     ('280','No 280','Berlin, 18 Aug 1792'),('282','No 282','Berlin, 25 Aug 1792'),('284','No 284','Berlin, 4 Sep 1792'),('285','No 285','Berlin, 8 Sep 1792'),('286','No 286','Berlin, 11 Sep 1792'),
     ('288','No 288','Berlin, 18 Sep 1792'),('289','No 289','Berlin, 22 Sep 1792'),('290','No 290','Berlin, 2 Oct 1792'),('291','No 291','Berlin, 9 Oct 1792')]
Z='<workdir>/zablocki1780/'
RD={'274':'stamp_read_b2_final','275':'stamp_read_b2_final','279':'stamp_read_b3_279','280':'stamp_read_b3_zab_read_b3_w1_113959','282':'stamp_read_b3_zab_read_b3_w1_113959',
 '284':'stamp_read_b3_zab_read_b3_w2_114045','285':'stamp_read_b3_zab_read_b3_w2_114045','286':'stamp_read_b3_zab_read_b3_w3_114132','288':'stamp_read_b3_zab_read_b3_w3_114132',
 '289':'stamp_read_b3_zab_read_b3_w4_114221','290':'stamp_read_b3_zab_read_b3_w4_114221','291':'stamp_read_b3_zab_read_b3_w5_114316'}
def CIPH(d): return Z+RD[d]+f'/CIPHER_No{d}.txt'
def DDIR(d): return Z+('stamp_decode_b2_part3' if d in('274','275') else 'stamp_decode_b3_fix2_114612')
def strip_marks(d,g): return g.lstrip('^~') if d in('274','275') else g.replace('^','').lstrip('~')
ONLY=sys.argv[1:]
if ONLY: DES=[x for x in DES if x[0] in ONLY]
cov={}
for p in ('stamp_decode_b2_part3','stamp_decode_b3_fix2_114612'):
  for l in open(Z+p+'/COVERAGE.tsv'):
    t=l.split('\t')
    if t[0]!='despatch': cov[t[0]]=list(map(int,t[1:8]))
TAG=re.compile(r'<([^<>|]*?)(\?\??)\|([^<>|]+)>')
OPEN=re.compile(r'\[(\??\d+[a-z]?|--)\]')
errs=[]; rows=[]
LEG="""**How to read the text.** Plain words rest on key values of status S or P. A word followed by ° contains one group read with a tentative (T) key value (°° = two). `<word?|code>` is a guess for a group that has no key value or is doubtful in the transcription: it is not a reading. `<word??|code>` is a guess from the sentence where the key's alphabetical order only roughly agrees. `<word?|Tcode>` replaces a T value that breaks the sense. `[code]` is a group left open; `[?code]` a doubtful group left open. «x» is a decoded value kept as it stands because it gives no word; ‡ marks an S/P value that breaks the sense (listed in the notes). Letters in square brackets, as in mora[le], are supplied by the editor. `{…}` is clear text in the original that was not transcribed (section 4). `[--]` is a dash written in the line which the decode counts as a group; it is carried as an open group so that the counts agree. Punctuation groups are set by sense; quotation marks stand where the key gives them. Spelling follows the key (étoit, tems, connoissance). Capitals and accents on names are editorial."""
for d,title,date in DES:
    # 1. recount from cipher + key (same rules as decode.py)
    cnt=collections.Counter()
    for l in open(CIPH(d),encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        l=re.sub(r'\{[^}]*\}',' [clear] ',l.split(' #')[0]); t=l.split()
        if t[0].endswith('CW'): continue
        for g in t[1:]:
            if g=='[clear]': continue
            cnt['G']+=1; raw=strip_marks(d,g); c=raw.replace('?','').replace('_','')
            if '?' in raw: cnt['U']+=1; continue
            base=re.sub(r'[a-z]$','',c)
            if base in STOP and c==base: cnt['M']+=1; continue
            v=key.get(c) or (key.get(base) if c!=base else None)
            if v and v[2] in('S','P','T'): cnt[v[2]]+=1
            else: cnt['N']+=1
    mine=[cnt[x] for x in 'GSPTNUM']
    if mine!=cov[d]: errs.append(f'{d}: recount {mine} != COVERAGE {cov[d]}')
    G_,S,P,T,N,U,M=mine; W=G_-M
    # 2. gaps in the decode
    dg=[]
    for l in open(f'{DDIR(d)}/DECODE_No{d}.txt',encoding='utf-8'):
        if l.startswith('#'): continue
        t=l.split()
        for g in t[1:]:
            m=re.fullmatch(r'\[(\??\d+[a-z]?|--)\]',g)
            if m: dg.append((t[0],m.group(1)))
    if len(dg)!=N+U: errs.append(f'{d}: gaps {len(dg)} != N+U {N+U}')
    cat=collections.Counter(); want_tag=collections.Counter(); want_open=collections.Counter()
    for line,c in dg:
        if c not in gaps.G[d]: errs.append(f'{d}: {line} {c} not classified'); continue
        k=gaps.G[d][c][0]; cat[k]+=1
        (want_tag if k in('B','W','D','D2') else want_open)[c]+=1
    # 3. texts
    fr_lines=[l.rstrip('\n') for l in open(f'src/No{d}.fr.txt',encoding='utf-8') if l.strip()]
    en=open(f'src/No{d}.en.txt',encoding='utf-8').read().strip()
    fr_all='\n'.join(x.split('| ',1)[1] for x in fr_lines)
    tov=0
    for name,txt in (('FR',fr_all),('EN',en)):
        tg=collections.Counter(); to=0
        for m in TAG.finditer(txt):
            c=m.group(3)
            if c.startswith('T'): to+=1
            else:
                tg[c]+=1
                k=gaps.G[d].get(c,('?',))[0]
                if (m.group(2)=='??')!=(k=='W'): errs.append(f'{d} {name}: tag {m.group(0)} mark does not match class {k}')
        op=collections.Counter(m.group(1) for m in OPEN.finditer(txt))
        if tg!=want_tag: errs.append(f'{d} {name}: guess tags differ: missing {dict(want_tag-tg)} extra {dict(tg-want_tag)}')
        if op!=want_open: errs.append(f'{d} {name}: open groups differ: missing {dict(want_open-op)} extra {dict(op-want_open)}')
        if name=='FR': tov=to
        elif to!=tov: errs.append(f'{d}: T replacements FR {tov} EN {to}')
    deg=fr_all.count('°')
    if deg+tov!=T:
        errs.append(f'{d}: ° {deg} + T replaced {tov} != T {T}')
        # per-line help
        dl={l.split()[0]:len(re.findall(r'\((?:[^()]|\([^()]*\))*\)',l.split(None,1)[1])) for l in open(f'{DDIR(d)}/DECODE_No{d}.txt',encoding='utf-8') if not l.startswith('#')}
        for x in fr_lines:
            lid,tx=x.split('| ',1); n=tx.count('°')+sum(1 for m in TAG.finditer(tx) if m.group(3).startswith('T'))
            if n!=dl.get(lid,0): print('   line',d,lid,'text',n,'decode',dl.get(lid,0))
    dag=fr_all.count('‡')
    # join the French
    cur=None; buf=''
    for x in fr_lines:
        lid,tx=x.split('| ',1); page=lid[:5]; mark=''
        if page!=cur: mark=f'`[{page}]` '; cur=page
        if buf.endswith('-') and not buf.endswith(' -'):
            head,_,rest=tx.partition(' '); buf=buf[:-1]+head+' '+mark+rest
        elif buf.endswith("'"): buf+=(' '+mark if mark else '')+tx if mark else tx
        elif tx[:1] in ',.;': 
            head,_,rest=tx.partition(' '); buf=buf.rstrip()+head+' '+mark+rest
        else: buf+=('' if buf.endswith(' ') or not buf else ' ')+mark+tx
    fr_join=buf
    B,Wk,D,D2,O,Nn=(cat[x] for x in('B','W','D','D2','O','N'))
    guesses=B+Wk+D+D2; left=O+Nn
    if guesses+left!=N+U: errs.append(f'{d}: class sum')
    rows.append(dict(d=d,title=title,date=date,G=G_,M=M,W=W,S=S,P=P,T=T,N=N,U=U,B=B,Wk=Wk,D=D,D2=D2,O=O,Nn=Nn,deg=deg,tov=tov,dag=dag))
    # bounds table
    tb=['| group | guess | class | times | nearest valued code below | nearest valued code above | nearest S/P below | nearest S/P above | remark |','|---|---|---|---|---|---|---|---|---|']
    seen=[]
    for line,c in dg:
        if c in seen: continue
        seen.append(c); k,g,r=gaps.G[d][c]
        if k in('B','W','D2'):
            cc=c.lstrip('?'); a,b=nbr(cc,False); a2,b2=nbr(cc,True)
            tb.append(f"| {c} | {g} | {k} | {want_tag[c]} | {a} | {b} | {a2} | {b2} | {r} |")
    td=['| group (digits as read) | key value used | key status | times | remark |','|---|---|---|---|---|']
    for c in seen:
        k,g,r=gaps.G[d][c]
        if k=='D':
            kv=key.get(c.lstrip('?'))
            td.append(f"| {c} | {g} | {kv[2] if kv else 'none'} ({kv[1] if kv else ''}) | {want_tag[c]} | {r} |")
    to_=['| group | class | times | remark |','|---|---|---|---|']
    for c in seen:
        k,g,r=gaps.G[d][c]
        if k in('O','N'): to_.append(f"| {c} | {'open' if k=='O' else 'open, opening/closing group'} | {want_open[c]} | {r} |")
    notes=open(f'src/No{d}.notes.md',encoding='utf-8').read().strip()
    clear=open(f'src/No{d}.clear.md',encoding='utf-8').read().strip()
    nclr=sum(len(re.findall(r'\{[^}]*\}',l.split(' #')[0])) for l in open(CIPH(d),encoding='utf-8') if not l.startswith('#'))
    if fr_all.count('{…}')!=nclr or en.count('{…}')!=nclr: errs.append(f'{d}: clear marks in cipher {nclr}, FR {fr_all.count("{…}")}, EN {en.count("{…}")}')
    md=f"""# Reading of {title} (Bernard Zabłocki, {date})

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

Source: cipher despatch in AGAD, Zbiór Popielów 14, as transcribed in `{CIPH(d)}` and decoded in `{DDIR(d)}/DECODE_No{d}.txt` with key v6.3 (`key_v6_3.tsv`). No clear copy of this despatch is known to this project; this is a first reading. The key was recovered by AI tools and no person has checked each group by hand; the same holds for this reading. No outside source was consulted for it.

{LEG}

## 1. French text

{fr_join}

## 2. English translation

Same gaps and the same tags as the French; the word inside a tag is the English for the guess. T marks (°) are not repeated in the English.

{en}

## 3. Counts

Counted by `build.py` from the transcription, the key and the tagged text; the first two lines were checked against `COVERAGE.tsv` of the decode and agree.

- Groups in cipher: {G_}. Punctuation and paragraph marks: {M}. Word groups: {G_} - {M} = **{W}**.
- Check: S {S} + P {P} + T {T} + no key value {N} + doubtful in the transcription {U} = {S+P+T+N+U} (= {W}).
- Read from S/P key values: {S} + {P} = **{S+P}** of {W} = {100*(S+P)/W:.1f}%. Of these, {dag} place(s) in the French text carry ‡ (value breaks the sense; a place can cover more than one group).
- T (tentative) values used: **{T}** of {W} = {100*T/W:.1f}%. Kept as decoded (°): {deg}. Replaced by a guess (`|T…` tags): {tov}. {deg} + {tov} = {T}.
- Gaps (no key value or doubtful): {N} + {U} = **{N+U}** of {W} = {100*(N+U)/W:.1f}%.
  - Bounded guesses, key order and sentence agree (B): {B}.
  - Sentence guesses, key order only approximate (W, shown with ??): {Wk}.
  - Doubtful groups where the key value of the digits as read fits (D): {D}.
  - Doubtful groups read with one digit changed (D2): {D2}.
  - Guesses in all: {B} + {Wk} + {D} + {D2} = **{guesses}**.
  - Left open: {O} in the sentence + {Nn} opening/closing groups = **{left}**.
  - Check: {guesses} + {left} = {guesses+left} (= {N+U}).
- None of the {guesses} guesses is counted as read. Read on S/P alone: {S+P}/{W} = {100*(S+P)/W:.1f}%. With T: {S+P+T}/{W} = {100*(S+P+T)/W:.1f}%. If every guess were right: {S+P+T+guesses}/{W} = {100*(S+P+T+guesses)/W:.1f}%.
- This is not the project's "read" bar: that needs a measured share of tokens read as sense, which was not measured here.

### Guesses and their bounds (B, W, D2)

Neighbours are taken from `key_v6_3.tsv` in code order (H to Y run from 1 to about 1776; A to G from 1806 to about 3334; numbers above 3400). T neighbours can themselves be wrong, so the nearest S/P neighbours are given too.

{chr(10).join(tb)}

### Doubtful groups taken at the key value of the digits as read (D)

{chr(10).join(td) if len(td)>2 else 'None.'}

### Groups left open

{chr(10).join(to_) if len(to_)>2 else 'None.'}

## 4. Clear passages in the original (not transcribed)

Opening words as recorded in the header of the transcription file. These passages were not transcribed and are not part of this reading.

{clear}

## 5. Notes

{notes}
"""
    open(f'READING_No{d}.md','w',encoding='utf-8').write(md)
import json
if not ONLY: json.dump(rows,open('src/counts.json','w'),indent=1)
print('ERRORS' if errs else 'validation: no errors'); [print(' ',e) for e in errs]
for r in rows: print(r)
