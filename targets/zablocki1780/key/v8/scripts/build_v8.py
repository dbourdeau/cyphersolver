# build_v8.py: key v8 of the later Zablocki code (System A). Written 4 Dec 2026 by an AI agent from the frozen build_v7.py by
#   /home/claude/zab_p1/v8/scripts/make_build_v8.py (fixed text replacements, inputs only; the rule is unchanged). Not checked by a person. PRIVATE.
#   python3 -I -B build_v8.py v8 --p 66,83,96,111,121,131,151,160,180,188,214,224,236 --mode syll_init --protect 4 --noread [--leave ...] [--outdir DIR]
# NEW in v8 (G1-G4); everything below is build_v7.py, with only the lines marked G changed:
#  G1 inputs = every key v7 input unchanged + the 22 T3+T4 blind pairs (stamp manifest 38222b5c...), numbered despatch only
#     (cut_clear.py v1.0), aligned by scorer A with key v7 as anchor (/home/claude/zab_p1/v8/align, NOS.txt). Gate: V8_GATE_v1.0_4Dec2026.md.
#     The H1 ledgers (240 241 312 123 178 183) are NOT entered: F3 still refuses them, and all H1/H2/neighbour bars stay.
#  G2 F4: a T3+T4 ledger's key line must name key_v7.tsv. The new ledgers join V7SRC (no old-input md5 check; listed as new evidence).
#  G3 outputs <outdir>/key_v8[_<tag>]*.tsv (file suffixes as v7).
#  G4 regression: '--leave <the 22> --noread' must reproduce the rows of the frozen key_v7.tsv (md5 b06def0a...).
# build_v7.py: key v7 of the later Zablocki code (System A). Written 4 Dec 2026 by an AI agent from build_v6_4.py by
#   /home/claude/zab_p1/v7/scripts/make_build_v7.py (fixed text replacements; the rule is unchanged). Not checked by a person. PRIVATE.
#   python3 -I -B build_v7.py v7 --p 66,83,96,111,121,131,151,160,180,188,214,224,236 --mode syll_init --protect 4 --noread [--leave ...] [--outdir DIR]
# NEW in v7 (F1-F8); everything below the v6.4 head is build_v6_4.py, with only the lines marked F changed:
#  F1 inputs follow PROTOCOL_v7_prereg.md section 2: key v6.3 lineage + No 301 + the ledgers of the spent tests now in training
#     (Nos 70 and 309, v6.4 test ledgers, scorer A, key v6.4) + the 24 new training pairs of TRANCHES.tsv tranches 1-2
#     (blind copies, manifest bb30d8a1...; aligned by scorer A with key v6.4 as anchor; /home/claude/zab_p1/v7/align).
#  F2 the 140 reader-guess values and the 71 hand rows of v6.4 are NOT in v7 (protocol section 2): --noread is required (E2/E3 off).
#     The v6.4 rule for aligned evidence (E1/D2: hit = P context, slot = T, unsure = no evidence) is applied to every new ledger.
#  F3 refusal: any ledger or old-source line of an H1 or H2 despatch (240 241 312 123 178 183 / 239 243 246 113 125 196), of a
#     neighbour barred by HELDOUT_H1_H2.md (112 114 122 124 126 177 179 182 184 195 197 238 242 244 245 247 311 313), of the seven
#     pairs kept out (73 81 89 98 105 148 171) or of No 255 (not added this round) stops the build; so does a new ledger line on a
#     closed ZbPop 14 scan (s107 s122-125 s209-210 s217-218 s232-233 s299-305 s309-312).
#  F4 a ledger's key line must name key_v6_4.tsv for Nos 70, 309 and the new pairs (key_v6_3.tsv for 301, key_v6_2.tsv for the five).
#  F5 Nos 70 and 309: per-despatch manifests RESULT_MANIFEST_<No>.txt and FREEZE_INPUTS_<No>.txt; No 309 is ZbPop 21.
#  F6 E9 input check: every input read is checked against key/key_v6_4_inputs.tsv except the 26 new ledgers and their clear inputs.
#  F7 outputs key/key_v7[_<tag>]*.tsv; the v6.4-script comparison (against v6.3) is kept as _changes_vs_v6_3.tsv, and a new
#     comparison against the frozen key v6.4 (md5 2083dd4c017856537be5a9e5fa3a2d1c) is written to _changes_vs_v6_4.tsv.
#  F8 regression: '--leave 301,70,309,<the 24> --noread' must reproduce key_v6_3.tsv rows.
# build_v6_4.py: key v6.4 of the later Zablocki code = the key v6.3 evidence (read exactly as scripts/build_v6_3.py read it: C1-C4, D1-D8 kept)
#   + the aligned groups of No 301 (ZbPop 14 s417-418, the held-out despatch of the key v6.3 test, now spent; scorer-A ledger made with key v6.3)
#   + the reading contexts of the four reading batches b1, b2, b3a, b3b (37 despatches and 2 slips of 1792 read with key v6.3 and no clear copy).
#   Written 3 Dec 2026 by an AI agent; not checked by a person. PRIVATE. Writes NEW files only (key/key_v6_4*.tsv); refuses to overwrite. No image opened.
#   python3 -I -B scripts/build_v6_4.py v6_4 --p 66,83,96,111,121,131,151,160,180,188,214,224,236 --mode syll_init --protect 4 [--leave 301,303] [--noread] [--outdir DIR]
#   The held-out draw for key v6.4 (HELDOUT_v6_4.md: Nos 70 and 309) was made and frozen before this script was written. This script reads nothing of Nos 70, 309.
# NEW in v6.4 (E1-E9); everything else is build_v6_3.py unchanged:
#  E1 No 301 enters under D2 exactly as the five earlier ledgers did (hit = P, slot = T, unsure = no evidence). Its hits are look-ups with key v6.3. No hand contexts.
#  E2 reading contexts. Source: the frozen READING_No*.md of each batch (md5-checked against the batch's FREEZE_READING file), section "1. French text".
#     A tag <word?|code> on a sure group with no key value ('gap') and a tag <word?|Tcode> that replaces a T value ('Trep') each give a reading context.
#     A tag on a doubtful group (<word?|?code>) gives NO evidence (doubtful groups give no evidence, as everywhere). A T value the reader kept (the ° marks) gives NO
#     evidence either: the reader saw that value, so its fitting is not a new context.
#  E3 untagged reader proposals (key/key_v6_4_reading_hand.tsv, written from the readers' notes): one reading context per row, same standing as a tag. The script
#     checks that the code number stands in the notes of the despatch named.
#  E4 a reading context is conf T. Contexts are counted BY DESPATCH: one context per code, despatch and value, however often the group recurs in that despatch.
#     Guesses repeated across batches are not independent (later readers had the earlier lists): no extra weight is given, and E6 caps the result.
#  E5 reading values of one code that differ only by an ending are merged: a value whose normalised form begins with a shorter reading value of the same code
#     (3 letters or more) is counted with the shorter one, and the key takes the form that most despatches have (ties: the shorter form).
#     Reading values are NEVER merged with an aligned value by prefix, only by equality (the reader of a Trep tag rejected the key value: peuple is not peu).
#  E6 P at most: a code is S only if its winning value has an S alignment AND two or more agreeing contexts that are not reading contexts. Any value that needs a
#     reading context to reach two is P. The two-context rule and the tie-break are otherwise those of v6.3.
#  E7 the alphabetical audit is unchanged (order model by --mode, --protect N counts agreeing contexts, reading contexts included, one per despatch).
#  E8 --leave takes 301 as well; --noread leaves out E2/E3. '--leave 301 --noread' must reproduce key v6.3 (regression, run to /tmp).
#  E9 comparison is against the frozen key v6.3 (md5 checked); every v6.3 input is md5-checked against key/key_v6_3_inputs.tsv.
# ---- head of build_v6_3.py follows, unchanged ----
# build_v6_3.py: key v6.3 of the later Zablocki code = the v6.2 evidence (read exactly as scripts/build_v6_2_final.py read it, C1-C4 kept)
#   + the aligned groups of five despatches that were held out for key v6.2 and are now spent: Nos 108, 162, 185 (ZbPop 14; scorer-A ledgers on the
#   adjudicated transcription) and Nos 302, 303 (ZbPop 21, Jan 1793; scorer-A ledgers). Written 3 Dec 2026 by an AI agent; not checked by a person.
# Writes NEW files only (key/key_v6_3*.tsv); refuses to overwrite. No image is opened, no cipher is read, no frozen file is edited. Run: python3 -I -B
#   python3 -I -B scripts/build_v6_3.py v6_3 --p 66,83,96,111,121,131,151,160,180,188,214,224,236 --mode syll_init --protect 4 [--leave 185,303] [--outdir DIR]
# UNCHANGED from build_v6_2_final.py: the token reader for the old sources, C1 (P96 S read as P), C2 (P188 addendum), C3 ([del]), C4 (P66 tail), the two-context
#   rule (S or P needs >=2 contexts with the same normalised value; S if one of them is an S alignment, else P; otherwise T), the alphabetical audit (order model
#   by --mode, bare S/P codes on no longest run drop to T unless --protect N agreeing contexts), no twin merged, no class I value, no value made by the audit.
# NEW in v6.3 (D1-D8):
#  D1 released: Nos 108, 162, 185 leave the refused list and their cipher scans (14 s99-100, s177-179, s221-222) leave the barred list; Nos 119, 176, 205 and
#     their neighbours 118, 120, 175, 177 stay refused, as do the older barred scans. No old input holds any of them; the test stays in the reader.
#  D2 ledger evidence. For each of the five despatches the frozen scorer ledger (md5-checked against the test folder's RESULT_MANIFEST.txt) and the frozen clear
#     input (md5-checked against FREEZE_INPUTS.txt) are read. The S+P+T alignment of the ledger (columns outcome_SPT, span_SPT) is the alignment used. Per group:
#     - stops and paragraph marks (scorer A8 list): skipped, not counted, no evidence;
#     - a group marked unsure ('?') in the transcription: NO evidence, no n_seen (doubtful groups give no evidence);
#     - HIT (outcome_SPT = S): one context code = the key v6.2 value, read as conf P. A hit is a look-up with key v6.2, not an independent S alignment, so like
#       P96 under C1 it counts as a context but cannot make a code S on its own;
#     - SLOT: a sure group that is not a hit and stands ALONE between two hits (no other scored group, sure or unsure, in the same run) gets the clear text
#       between the two hits as a context of conf T (the 'auto' rule of zablocki_reading_v6_2/PROPOSED_VALUES.tsv, applied to valued-but-unmatched groups as well
#       as to unvalued ones, and to Nos 302/303 too). No slot evidence if: the run has two or more groups; the run lies before the first or after the last hit
#       or inside the scorer's A11 closing cut; the clear text between the hits is empty; it touches a bracketed (doubtful) clear word, which the scorer removed
#       from the stream; or it is longer than SLOTMAX normalised letters (a single group does not carry that much text: the clear copy has words the cipher lacks);
#     - any other sure group: token '?/N' (unvalued) or '?/X' (valued, not matched): seen, no value, exactly like N and X tokens of the old sources.
#  D3 hand proposals (PROPOSED_VALUES.tsv, kind hand, md5-checked against FREEZE_READING.txt): each named context enters as ONE context of conf T at its place
#     (replacing the slot there) and the two-context rule decides; alone it gives T. Entered: 643, 1023, 1377, 2073, 2082, 2213, 3372. NOT entered because they
#     rest on a doubtful group or a bracketed clear word: 651 (split with 645? unknown), 1817 ([Akerman?], 373b?). A hand context on an unsure group is dropped.
#  D4 under-letter-rule values ('~' in the reading) are never entered. Class I values: none.
#  D5 --leave <Nos>: the ledger and hand evidence of those despatches is not read at all (leave-one-out gauge; also 'all five' reproduces key v6.2).
#  D6 file names: key/key_v6_3[_<tag>].tsv, _preaudit.tsv, _evidence.tsv (every new token, one row per group), _inputs.tsv, _report.tsv, _changes.tsv.
#  D7 comparison is against the frozen key v6.2 (md5 checked), every value change of a code that is S or P in either key is listed.
#  D8 the md5 of every old input is checked against key/key_v6_2_inputs.txt: the v6.2 evidence is byte-identical or the build stops.
import re, collections, unicodedata, os, sys, glob, hashlib
tag=sys.argv[1]; args=sys.argv[2:]; noread='--noread' in args
assert noread, 'key v7 is built without reading contexts (PROTOCOL_v7_prereg section 2): give --noread'   # F2
plist='all'; mode='syll_init'; protect=0; leave=set(); outdir='key'
for i,a in enumerate(args):
    if a=='--p': plist=args[i+1]
    if a=='--mode': mode=args[i+1]
    if a=='--protect': protect=int(args[i+1])
    if a=='--leave': leave={x for x in args[i+1].split(',') if x}
    if a=='--outdir': outdir=args[i+1]
T='transcription/'; PDIR='/home/claude/zablocki_pairs/'
ADJ='/home/claude/zablocki_test_v6_2_adj/'; T93='/home/claude/zablocki_test_1793/'; RD='/home/claude/zablocki_reading_v6_2/'; T301='/home/claude/zablocki_test_301/'   # E1
NEWD=collections.OrderedDict([('108',(ADJ,'14')),('162',(ADJ,'14')),('185',(ADJ,'14')),('302',(T93,'21')),('303',(T93,'21')),('301',(T301,'14'))])   # E1
T64='/home/claude/zablocki_test_v6_4/'; V7A='/home/claude/zab_p1/v7/align/'                                                   # F1
NEW7=[x for x in open(V7A+'NOS.txt').read().split()]; assert len(NEW7)==24, NEW7
NEWD['70']=(T64,'14'); NEWD['309']=(T64,'21')
for _n in NEW7: NEWD[_n]=(V7A,'14')
V8A='/home/claude/zab_p1/v8/align/'; NEW8=[x for x in open(V8A+'NOS.txt').read().split()]; assert len(NEW8)==22, NEW8   # G1
for _n in NEW8: assert _n not in NEWD, _n; NEWD[_n]=(V8A,'14')                                                          # G1
V8SRC={'L'+x for x in NEW8}                                                                                             # G2
V7SRC={'L'+x for x in ['70','309']+NEW7}|V8SRC                                                                          # G2
H1H2={240,241,312,123,178,183,239,243,246,113,125,196}; BARNB={112,114,122,124,126,177,179,182,184,195,197,238,242,244,245,247,311,313}   # F3
OUT7={73,81,89,98,105,148,171,255}; CLOSED14=set(range(122,126))|{107,209,210,217,218,232,233}|set(range(299,306))|set(range(309,313))
assert not {int(x) for x in NEWD}&(H1H2|BARNB|OUT7), 'a refused despatch is among the ledgers'
SLOTMAX=25
HELD={119,176,205}; NEAR={118,120,175,177}                                                                                     # D1
BARSCAN=set(range(25,36))|set(range(58,69))|set(range(80,93))|set(range(134,146))|set(range(182,195))|{116,117,205,206,248,249}   # D1
PUNCT={'3373','3374','3375','3377','3378','3380','3381','3382','3371','3383'}                                                  # scorer A8
# D3: hand contexts (code, value, despatch, ledger line, pos). Rows are checked against PROPOSED_VALUES.tsv (code, kind hand, value) before use.
#     PROPOSED_VALUES.tsv writes 's100R18/9' for the third 2082 context; the ledger and CHECK_No108.tsv have 2082 at s100R18 pos 12 (after 1088 recon-): 12 is used.
HAND=[('643','ordonn-','108','s100L20',5),('2073','ample','108','s100L20',4),
      ('2082','-ance','108','s99R10',6),('2082','-ance','108','s100R10',12),('2082','-ance','108','s100R18',12),('2082','-ance','108','s100L20',6),
      ('1023','quo','185','s221R03',8),('1023','quo','185','s222L08',6),('1377','subsides','162','s179L03',11),
      ('2213','-blo-','108','s100R09',13),('2213','-blo-','162','s179R10',1),('3372','.','162','s179L02',1)]
HANDPV={'643':'ordonn-','2073':'ample','2082':'-ance','1023':'quo','1377':'subsides','2213':'-blo-','3372':'[stop]'}
HANDOUT={'651':'rests on the doubtful group 645? and an unknown split','1817':'clear word bracketed as doubtful ([Akerman?]) and the run ends in the doubtful group 373b?'}
def norm(v):
    v=unicodedata.normalize('NFD',v.lower()); v=''.join(c for c in v if unicodedata.category(c)!='Mn')
    return v.replace('-','').replace('_',' ').strip()
def norm_text(s):   # scorer A3, as zablocki_scorer/zcommon.py norm_text
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
    s=s.replace('ß','ss').replace('œ','oe').replace('æ','ae').replace('ł','l')
    return ''.join(c for c in s if c.isalnum())
subs=set()
for l in open(T+'subscripts_v2.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('scan'): continue
    s,line,pos,*_=l.rstrip('\n').split('\t'); subs.add((s,line,int(pos)))
obs=collections.defaultdict(list); stats=collections.OrderedDict(); R=[]; INPUTS=[]
md5f=lambda p: hashlib.md5(open(p,'rb').read()).hexdigest()
OLD62={}                                                                                                                       # D8
for l in open('key/key_v6_2_inputs.txt',encoding='utf8'):
    m=re.match(r'([0-9a-f]{32})  (\S+)\t',l)
    if m: OLD62[m.group(2)]=m.group(1)
def oldcheck(p):
    assert p in OLD62 and OLD62[p]==md5f(p), 'old input differs from key_v6_2_inputs.txt: '+p
OVR={('P188','14s227:R04',3):('2485','correspondance','S','corps','X'),('P188','14s227:R05',3):('247','?','X','là-dessus','X')}   # C2
def p66tail(label,pos):   # C4
    m=re.fullmatch(r'14s7:L(\d+)',label)
    return bool(m) and (int(m.group(1))>3 or (int(m.group(1))==3 and pos>=10))
def read(path,src):
    st=collections.Counter(); new=[]; oldcheck(path); INPUTS.append((src,path,md5f(path)))
    for l in open(path,encoding='utf8'):
        m=re.match(r'(\d+) (\S+) \| (.*)',l.rstrip('\n'))
        if not m: continue
        if src!='v5':
            no=int(m.group(1)); sc=re.match(r'14s(\d+)',m.group(2))
            if no in H1H2|BARNB|OUT7: sys.exit('F3 REFUSED: old source line of despatch %d (H1/H2, barred neighbour or kept out)'%no)   # F3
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
# ---- D2/D3: the five ledgers
def manifest(path):
    d={}
    for l in open(path,encoding='utf8'):
        m=re.match(r'([0-9a-f]{32})\s+\*?(\S+)',l.strip())
        if m: d[m.group(2)]=m.group(1)
    return d
def clear_stream(path):
    """the scorer's stream (zcommon.read_clear) rebuilt with a map back to the written text. Bracketed spans become \\x00 (kept in raw, absent from the stream)."""
    lines=[]
    for ln in open(path,encoding='utf8'):
        ln=ln.rstrip('\n')
        if ln.startswith('#') or not ln.strip() or ln.startswith('['): continue
        lines.append(re.sub(r'\[[^\]]*\]','\x00',ln))
    raw='\n'.join(lines); stream=[]; cmap=[]
    for i,ch in enumerate(raw):
        for c in norm_text(ch): stream.append(c); cmap.append(i)
    return ''.join(stream),cmap,raw
def slot_text(raw):
    s=re.sub(r'[=\-]\n','',raw).replace('\n',' ')
    s=re.sub(r"[^\w'’]+",'_',s,flags=re.UNICODE).strip("_'’")
    return s
EVROWS=[]; LST=collections.OrderedDict()
def read_ledger(no):
    base,unit=NEWD[no]; st=collections.Counter(); src='L'+no
    led=base+'out/No%s_ledger.tsv'%no; clr=base+'in/clear_No%s.txt'%no
    sfx='_'+no if base==T64 else ''                                                                                         # F5
    mres=manifest(base+'RESULT_MANIFEST%s.txt'%sfx); min_=manifest(base+'FREEZE_INPUTS%s.txt'%sfx)
    assert mres.get('out/No%s_ledger.tsv'%no)==md5f(led), 'ledger does not verify: '+led
    assert min_.get('in/clear_No%s.txt'%no)==md5f(clr), 'clear input does not verify: '+clr
    INPUTS.append((src+' ledger',led,md5f(led))); INPUTS.append((src+' clear',clr,md5f(clr)))
    stream,cmap,raw=clear_stream(clr)
    rows=[]; hdr=None
    for l in open(led,encoding='utf8'):
        if l.startswith('#'): continue
        p=l.rstrip('\n').split('\t')
        if hdr is None: hdr=p; assert ('key_v6_3.tsv' if no=='301' else 'key_v7.tsv' if src in V8SRC else 'key_v6_4.tsv' if src in V7SRC else 'key_v6_2.tsv') in open(led,encoding='utf8').read(400); continue   # E1, F4
        rows.append(dict(zip(hdr,p+['']*(len(hdr)-len(p)))))
    hand={(l_,p_):(c_,v_) for c_,v_,n_,l_,p_ in HAND if n_==no}
    # runs of scored (non-stop) groups between hits of the S+P+T line
    runs=[]; run=[]; prev=None; nhit=0
    for r in rows:
        if r['group'] in PUNCT or r['status'].startswith('punct'): continue
        if r['outcome_SPT']=='S':
            x,y=map(int,r['span_SPT'].split('-')); assert stream[x:y]==r['norm'], 'stream differs from the ledger at %s %s/%s'%(no,r['line'],r['pos'])
            assert prev is None or x>=prev, 'spans not monotone'
            runs.append((run,prev,x)); run=[]; prev=y; nhit+=1
        else: run.append(r)
    runs.append((run,prev,None))
    slot={}
    for run,a,b in runs:
        for r in run:
            k=(r['line'],int(r['pos']))
            if a is None or b is None: slot[k]=(None,'run before the first or after the last hit')
            elif r['a11_cut']: slot[k]=(None,'inside the A11 closing cut')
            elif len(run)>1: slot[k]=(None,'run of %d groups'%len(run))
            elif b<=a: slot[k]=(None,'no clear text between the hits')
            else:
                rw=raw[cmap[a-1]+1:cmap[b]]
                if '\x00' in rw: slot[k]=(None,'touches a bracketed (doubtful) clear word')
                elif b-a>SLOTMAX: slot[k]=(None,'clear text of %d letters, over %d'%(b-a,SLOTMAX))
                else:
                    s=slot_text(rw); assert norm_text(s)==stream[a:b], (s,stream[a:b])
                    slot[k]=(s,'')
    new=[]; seenhand=set()
    for r in rows:
        g=r['group']; line=r['line']; pos=int(r['pos']); k=(line,pos)
        m=re.fullmatch(r's0*(\d+)([LR])(\w+)',line); lab='%ss%s:%s%s'%(unit,m.group(1),m.group(2),m.group(3)); ev0='No%s:%s/%d'%(no,lab,pos)
        if unit=='14' and int(m.group(1)) in CLOSED14: sys.exit('F3 REFUSED: ledger line on a closed scan: '+ev0)              # F3
        if g in PUNCT or r['status'].startswith('punct'): st['stops and marks skipped']+=1; continue
        st['groups']+=1
        assert re.fullmatch(r'\d+[a-z]?',g), g
        if r['unsure']:
            st['unsure group left out']+=1; EVROWS.append([no,lab,pos,g,'unsure','','','no evidence: doubtful group',r['status'],r['value']])
            if k in hand: st['hand context dropped (unsure group)']+=1; seenhand.add(k)
            continue
        if k in hand:
            c_,v_=hand[k]; assert c_==g, 'hand context names code %s, ledger has %s at %s'%(c_,g,ev0)
            assert r['outcome_SPT']!='S' or norm(v_)==norm(r['value']), 'hand context on a matched group: '+ev0
            seenhand.add(k); st['hand context (T)']+=1; st['used (S/P/T)']+=1
            new.append((g,(v_,'T',ev0+'[hand]',False,src))); EVROWS.append([no,lab,pos,g,'hand',v_,'T','PROPOSED_VALUES.tsv kind hand',r['status'],r['value']]); continue
        if r['outcome_SPT']=='S':
            assert r['status'] in ('S','P','T') and r['value'], r
            st['hit (read as P)']+=1; st['used (S/P/T)']+=1
            new.append((g,(r['value'],'P',ev0+'[hit]',False,src))); EVROWS.append([no,lab,pos,g,'hit',r['value'],'P','',r['status'],r['value']]); continue
        s,why=slot[k]; valued=r['status'] in ('S','P','T')
        if s:
            st['slot (T), '+('valued in v6.2, not matched' if valued else 'no value in v6.2')]+=1; st['used (S/P/T)']+=1
            new.append((g,(s,'T',ev0+'[slot]',False,src))); EVROWS.append([no,lab,pos,g,'slot',s,'T','',r['status'],r['value']])
        else:
            conf='X' if valued else 'N'; st[conf+' left out']+=1; st['no slot: '+re.sub(r'\d+','n',why)]+=1
            new.append((g,('?',conf,ev0,False,src))); EVROWS.append([no,lab,pos,g,'none','?',conf,why,r['status'],r['value']])
    assert seenhand==set(hand), 'hand context not found in the ledger: %s'%(set(hand)-seenhand)
    for g,o in new: obs[g].append(o)
    st['hits in the ledger S+P+T line']=nhit; LST[no]=st
R.append('key v6.4 build report, tag %s, order model %s, protect %d, P folders asked: %s, ledger despatches left out: %s; reading contexts: %s; script scripts/build_v6_4.py (E1-E9 in its head)'%(tag,mode,protect,plist,','.join(sorted(leave)) or 'none','LEFT OUT (--noread)' if noread else 'read'))
read(T+'align_A_v5.txt','v5'); read(T+'align_v6_2_base.txt','v61')
for f in sorted(glob.glob(T+'v62parts/No*.txt')):
    r=read(f,'own62:'+os.path.basename(f)[:-4]); R.append('own part %s: %s'%(f,r))
R.append('P folders (FREEZE.txt check = md5 of the align file as listed in FREEZE.txt against the file on disk; and against key_v6_2_inputs.txt):')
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
    if no=='188':   # C2
        ad=d+'/ADDENDUM.md'; fa=d+'/FREEZE_ADDENDUM.txt'; lst=[m.group(1) for l in open(fa,encoding='utf8') for m in [re.match(r'([0-9a-f]{32})\s+ADDENDUM\.md',l.strip())] if m]
        assert lst==[md5f(ad)], 'P188 ADDENDUM.md does not verify'; oldcheck(ad); INPUTS.append(('P188 addendum',ad,md5f(ad))); extra='; ADDENDUM.md verifies, 2 tokens applied as X'
    r=read(al,'P'+no); R.append('  P%s: FREEZE verifies (md5 %s): %s%s'%(no,md5,r,extra))
if want:
    for no in sorted(want-{re.sub(r'\D','',os.path.basename(d)) for d in glob.glob(PDIR+'P*')}): R.append('  P%s: asked for but no folder found'%no)
R.append('token counts by old source (lines; tokens; used S/P/T; X left out; N left out; unsure group left out; malformed):')
tot=collections.Counter()
for s,st in stats.items():
    R.append('  %-22s lines %4d  tokens %5d  used %5d  X %4d  N %4d  unsure %3d  malformed %d'%(s,st['lines'],st['tokens'],st['used (S/P/T)'],st['X left out'],st['N left out'],st['unsure/odd group left out'],st['malformed token skipped'])); tot.update(st)
R.append('  %-22s lines %4d  tokens %5d  used %5d  X %4d  N %4d  unsure %3d  malformed %d'%('TOTAL old (v6.2)',tot['lines'],tot['tokens'],tot['used (S/P/T)'],tot['X left out'],tot['N left out'],tot['unsure/odd group left out'],tot['malformed token skipped']))
R.append('not in the token counts above: [del] tokens skipped %d (P66); P66 unaligned tail dropped %d tokens. Inside the counts: P96 S tokens read as P %d; P188 addendum tokens set to X %d'%(tot['[del] skipped'],tot['P66 tail dropped'],tot['P96 S read as P'],tot['addendum applied']))
assert (tot['tokens'],tot['used (S/P/T)'],tot['X left out'],tot['N left out'],tot['unsure/odd group left out'])==(13247,12710,232,291,14) or plist!='66,83,96,111,121,131,151,160,180,188,214,224,236', 'old token counts differ from FREEZE_v6_2'
# hand rows checked against the frozen proposals file
pv=RD+'PROPOSED_VALUES.tsv'; assert manifest(RD+'FREEZE_READING.txt').get('PROPOSED_VALUES.tsv')==md5f(pv), 'PROPOSED_VALUES.tsv does not verify'
PV={}
for l in open(pv,encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>4 and p[0][:1].isdigit(): PV[p[0]]=p
handcodes=sorted(c for c in PV if PV[c][3]=='hand'); assert set(handcodes)==set(HANDPV)|set(HANDOUT), handcodes
for c,v in HANDPV.items(): assert PV[c][1]==v, (c,PV[c][1])
if not (set(NEWD)-{'301'})<=leave: INPUTS.append(('hand proposals',pv,md5f(pv)))
for no in NEWD:
    if no in leave: R.append('new despatch No %s: LEFT OUT (--leave): ledger and hand contexts not read'%no); continue
    read_ledger(no)
R.append('NEW EVIDENCE by despatch (scored groups = all groups less stops and marks; used = hit + slot + hand; left out = unsure + N + X):')
ntot=collections.Counter()
for no,st in LST.items():
    sv=st['slot (T), valued in v6.2, not matched']; sn=st['slot (T), no value in v6.2']
    assert st['groups']==st['hit (read as P)']+sv+sn+st['hand context (T)']+st['unsure group left out']+st['N left out']+st['X left out']
    R.append('  No %s: scored groups %d = hit %d + slot %d (no v6.2 value %d, valued but unmatched %d) + hand %d + unsure %d + N %d + X %d; stops and marks skipped %d'%(no,st['groups'],st['hit (read as P)'],sv+sn,sn,sv,st['hand context (T)'],st['unsure group left out'],st['N left out'],st['X left out'],st['stops and marks skipped']))
    R.append('     no slot given: '+'; '.join('%s %d'%(k[9:],v) for k,v in sorted(st.items()) if k.startswith('no slot: '))+('; hand contexts dropped on an unsure group %d'%st['hand context dropped (unsure group)'] if st['hand context dropped (unsure group)'] else ''))
    ntot.update(st)
R.append('  TOTAL new: scored groups %d, used %d (hit %d, slot %d, hand %d), unsure %d, N %d, X %d'%(ntot['groups'],ntot['used (S/P/T)'],ntot['hit (read as P)'],ntot['slot (T), valued in v6.2, not matched']+ntot['slot (T), no value in v6.2'],ntot['hand context (T)'],ntot['unsure group left out'],ntot['N left out'],ntot['X left out']))
R.append('  ALL counted group tokens: old %d + new %d (unsure left out of the new count: %d) = %d; used with a value: %d + %d = %d'%(tot['tokens'],ntot['groups']-ntot['unsure group left out'],ntot['unsure group left out'],tot['tokens']+ntot['groups']-ntot['unsure group left out'],tot['used (S/P/T)'],ntot['used (S/P/T)'],tot['used (S/P/T)']+ntot['used (S/P/T)']))
R.append('hand proposals: entered as T contexts %s; not entered: %s'%(', '.join('%s=%s (%d)'%(c,v,sum(1 for h in HAND if h[0]==c and h[2] not in leave)) for c,v in HANDPV.items()),'; '.join('%s (%s)'%kv for kv in HANDOUT.items())))
# ---- E2-E5: reading contexts
def loadkey(path):
    k={}
    for l in open(path,encoding='utf8'):
        p=l.rstrip('\n').split('\t')
        if len(p)>3 and p[0][:1].isdigit(): k[p[0]]=p
    return k
K63='key/key_v6_3.tsv'; assert md5f(K63)=='6a3f58f392b2b6c63acf9ce8f2aa0b04', 'key v6.3 is not the frozen file'
KOLD=loadkey(K63)
OLD63={}                                                                                                                       # E9
for l in open('key/key_v6_3_inputs.tsv',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)==3 and re.fullmatch(r'[0-9a-f]{32}',p[0]): OLD63[p[1]]=p[0]
for s_,p_,m_ in INPUTS:
    if not (s_.startswith('L301')) and s_.split()[0] not in V7SRC: assert OLD63.get(p_)==m_, 'input differs from key_v6_3_inputs.tsv: '+p_
OLD64={}                                                                                                                       # F6
for l in open('key/key_v6_4_inputs.tsv',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)==3 and re.fullmatch(r'[0-9a-f]{32}',p[0]): OLD64[p[1]]=p[0]
for s_,p_,m_ in INPUTS:
    if s_.split()[0] not in V7SRC: assert OLD64.get(p_)==m_, 'input differs from key_v6_4_inputs.tsv: '+p_
RDIRS=[('b1','/home/claude/zab_reading_b1/','FREEZE_READING_B1.txt'),('b2','/home/claude/zab_reading_b2/','FREEZE_READING_B2.txt'),
       ('b3a','/home/claude/zab_reading_b3a/','FREEZE_READING_B3A.txt'),('b3b','/home/claude/zab_reading_b3b/','FREEZE_READING_B3B.txt')]
RTAG=re.compile(r'<([^<>|]*?)(\?+)\|([^<>]*)>'); RHAND='key/key_v6_4_reading_hand.tsv'
RITEMS=[]; RST=collections.Counter(); RNOTES={}; RBATCH={}; RDESP=collections.OrderedDict()
if not noread:
    for b,d,fz in RDIRS:
        man=manifest(d+fz)
        for f in sorted(glob.glob(d+'READING_No*.md')):
            bn=os.path.basename(f); assert man.get(bn)==md5f(f), 'reading file does not verify: '+f
            INPUTS.append(('reading '+b,f,md5f(f))); no=bn[10:-3]; txt=open(f,encoding='utf8').read()
            m=re.search(r'^## 1\. French text\n(.*?)^## 2\. ',txt,re.S|re.M); assert m, 'no French text section: '+f
            RNOTES[no]=txt[m.end():]; RBATCH[no]=b; st=collections.Counter()
            for g,q,c in RTAG.findall(m.group(1)):
                st['tags']+=1
                if c.startswith('?'): st['tag on a doubtful group: no evidence']+=1; continue
                kind='Trep' if c.startswith('T') else 'gap'; code=c[1:] if kind=='Trep' else c
                if not re.fullmatch(r'\d+[a-z]?',code) or not norm(g): st['odd tag left out']+=1; continue
                st[kind+' tag']+=1; RITEMS.append((code,g.strip(),no,b,kind+(' ??' if len(q)>1 else '')))
            RDESP[no]=st; RST.update(st)
    INPUTS.append(('reading hand list',RHAND,md5f(RHAND)))
    for l in open(RHAND,encoding='utf8'):
        if l.startswith('#') or l.startswith('code\t') or not l.strip(): continue
        c_,v_,d_,k_,b_=l.rstrip('\n').split('\t')
        assert d_ in RNOTES and re.search(r'(?<![\dA-Za-z])'+c_+r'(?![\da-z])',RNOTES[d_]), 'hand row not found in the notes of No %s: %s'%(d_,c_)
        assert k_ in ('Tnote','SPnote','lettered'); RST['hand row ('+k_+')']+=1; RITEMS.append((c_,v_,d_,RBATCH[d_],k_))
    by=collections.OrderedDict()
    for it in RITEMS: by.setdefault(it[0],[]).append(it)
    for code,L in by.items():
        ns=sorted({norm(x[1]) for x in L},key=lambda n:(len(n),n))
        repn={n:next((m for m in ns if 3<=len(m)<len(n) and n.startswith(m)),n) for n in ns}                              # E5
        surf={}
        for r_ in set(repn.values()):          # the form most despatches have (ties: the shorter, then the first in the alphabet) names the merged value
            dn=collections.Counter(); 
            for n_,d_ in {(norm(x[1]),x[2]) for x in L if repn[norm(x[1])]==r_}: dn[n_]+=1
            top_=min(dn,key=lambda n_:(-dn[n_],len(n_),n_))
            surf[r_]=sorted(collections.Counter(x[1] for x in L if norm(x[1])==top_).items(),key=lambda kv:(-kv[1],kv[0]))[0][0]
        seen=set()
        for code_,g,no,b,kind in L:
            r_=repn[norm(g)]
            if (no,r_) in seen: RST['same code, despatch and value again: not counted (E4)']+=1; continue
            seen.add((no,r_)); RST['reading contexts entered']+=1; RST['  of them '+kind.split()[0]]+=1
            if norm(g)!=norm(surf[r_]): RST['  of them merged into a shorter form (E5)']+=1
            obs[code].append((surf[r_],'T','No%s[%s %s][read]'%(no,b,kind),False,'R'+b))
            ko=KOLD.get(code)
            EVROWS.append([no,'','',code,'read',surf[r_],'T','%s %s; reader wrote "%s"'%(b,kind,g),ko[2] if ko else '',ko[1] if ko else ''])
    R.append('READING CONTEXTS (E2-E5): files read %d (b1 %d, b2 %d, b3a %d, b3b %d); tags %d = on a doubtful group, no evidence %d + odd, left out %d + gap %d + Trep %d; hand rows %d (Tnote %d, SPnote %d, lettered %d)'%(
        len(RDESP),sum(1 for v in RBATCH.values() if v=='b1'),sum(1 for v in RBATCH.values() if v=='b2'),sum(1 for v in RBATCH.values() if v=='b3a'),sum(1 for v in RBATCH.values() if v=='b3b'),
        RST['tags'],RST['tag on a doubtful group: no evidence'],RST['odd tag left out'],RST['gap tag'],RST['Trep tag'],RST['hand row (Tnote)']+RST['hand row (SPnote)']+RST['hand row (lettered)'],RST['hand row (Tnote)'],RST['hand row (SPnote)'],RST['hand row (lettered)']))
    assert RST['tags']==RST['tag on a doubtful group: no evidence']+RST['odd tag left out']+RST['gap tag']+RST['Trep tag']
    nit=len(RITEMS); assert nit==RST['gap tag']+RST['Trep tag']+RST['hand row (Tnote)']+RST['hand row (SPnote)']+RST['hand row (lettered)']
    R.append('  items %d = contexts entered %d (gap %d, Trep %d, Tnote %d, SPnote %d, lettered %d) + repeats in the same despatch not counted %d; merged with another form of the same word (E5) %d; codes with a reading context %d'%(
        nit,RST['reading contexts entered'],RST['  of them gap'],RST['  of them Trep'],RST['  of them Tnote'],RST['  of them SPnote'],RST['  of them lettered'],RST['same code, despatch and value again: not counted (E4)'],RST['  of them merged into a shorter form (E5)'],len(by)))
    assert nit==RST['reading contexts entered']+RST['same code, despatch and value again: not counted (E4)']
else: R.append('READING CONTEXTS: left out (--noread)')
isread=lambda x: x[4].startswith('R')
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
    st=('S' if top=='S' and sum(1 for x in agree if not isread(x))>=2 else 'P') if len(agree)>=2 else 'T'   # E6
    rows.append([g,agree[0][0],st,len(L),'|'.join(others),'own',srcs,ev])
num=lambda g:int(re.match(r'\d+',g).group())
rows.sort(key=lambda r:(num(r[0]),r[0]))
stem=outdir+'/key_v8' if tag=='v8' else outdir+'/key_v8_%s'%tag                                                          # F7
pre=stem+'_preaudit.tsv'; fin=stem+'.tsv'; rep=stem+'_report.tsv'; inp=stem+'_inputs.tsv'; evf=stem+'_evidence.tsv'; chf=stem+'_changes_vs_v6_3.tsv'; ch4=stem+'_changes_vs_v6_4.tsv'   # F7
for f in (pre,fin,rep,inp,evf,chf,ch4): assert not os.path.exists(f), f+' exists'
HEAD=['# Key v8 (%s), later-1789 Zablocki code (Berlin despatches 1789-1793). Built by build_v8.py (= build_v7.py with G1-G4 = build_v6_4.py with F1-F8, no reading contexts) from the key v6.3 evidence (glossed pages of ZbPop 423; ZbPop 14 against the clear copies in ZbPop 372/373) and the scorer ledgers of Nos 108, 162, 185, 301 (ZbPop 14) and 302, 303, 309 (ZbPop 21), Nos 70 and 309 (key v6.4 test ledgers) and 24 new blind pairs of 1791-1792 (ledgers with key v6.4) and 22 T3+T4 blind pairs (ledgers with key v7); no reading contexts%s%s.\n'%(tag,'' if not leave else '; LEFT OUT: No '+', '.join(sorted(leave)),'; READING CONTEXTS LEFT OUT' if noread else ''),
 '# status: S strong, P probable (both need two or more agreeing contexts), T tentative (one context or no agreement), N seen but no value. source: own = our recovery from adjacent or parallel plaintext of the time; cabinet 0; ciphertext-only 0.\n',
 '# Read by AI tools; no person has checked each group by hand. Evidence tags: [hit] = key value of the time (v6.2; v6.3 for No 301) matched in the clear copy by scorer A (read as P); [slot] = clear text between two hits, one group alone (T); [hand] = hand proposal (T); [read] = a guess made by a reader from the sentence in a despatch with no clear copy (T, one per despatch; a value that needs one to reach two contexts is P at most). n_seen counts tokens for aligned text and despatches for [read].\n']
with open(pre,'w',encoding='utf8') as f:
    f.writelines(HEAD); f.write('code\tvalue\tstatus\tn_seen\tother_values\tsource\tseen_in\tevidence\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
c=collections.Counter(r[2] for r in rows)
R.append('PRE-AUDIT codes (types) %d: S %d, P %d, T %d, N %d'%(len(rows),c['S'],c['P'],c['T'],c['N']))
# ---- alphabetical audit (unchanged)
VOW='aeiouy'
def letters(v):
    v=unicodedata.normalize('NFD',v.lower()); return ''.join(ch for ch in v if ch.isalpha() and unicodedata.category(ch)!='Mn')
def syll(k): return len(k)<=2 or (len(k)==3 and k[0] not in VOW and k[2] in VOW and (k[1] not in VOW or k[:2]=='qu'))
ABBR={'mr':'monsieur','vmte':'votremajeste','pce':'prince','pcesse':'princesse','cte':'comte','sr':'sieur'}
def skey(v,m):
    k=letters(v); k=ABBR.get(k,k)
    if m=='plain' or not k: return k
    if 'init' in m:
        k=k[0].replace('j','i').replace('v','u')+k[1:]
    else:
        if 'ij' in m: k=k.replace('j','i')
        if 'uv' in m: k=k.replace('v','u')
    if 'names' in m and not syll(k) and v.lstrip('-')[:1].isupper() and letters(v)[:1]!='':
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
    for h in HEAD: f.write(h.replace('Built by scripts/build_v6_4.py','Built and audited by scripts/build_v6_4.py'))
    f.write('# After the alphabetical audit (order model %s, protect %d): bare S/P codes on no longest alphabetical run are set to T; column audit = kept / kept(out of run, protected) / dropped(from S|P) / not_audited.\n'%(mode,protect))
    f.write('code\tvalue\tstatus\tn_seen\tother_values\tsource\tseen_in\tevidence\taudit\n')
    bset={r[0] for r in bare}
    for r in rows:
        if r[0] in drop: a='dropped(from %s)'%r[2]; r=r[:2]+['T']+r[3:]
        elif r[0] in prot: a='kept(out of run, protected)'
        elif r[0] in bset: a='kept'
        else: a='not_audited'
        f.write('\t'.join(map(str,r))+'\t'+a+'\n')
k63=loadkey(fin)
c=collections.Counter(p[2] for p in k63.values())
R.append('KEY AFTER AUDIT codes (types) %d: S %d, P %d, T %d, N %d'%(len(k63),c['S'],c['P'],c['T'],c['N']))
R.append('codes by where seen (top 12): '+', '.join('%s=%d'%kv for kv in collections.Counter(p[6] for p in k63.values()).most_common(12)))
# ---- D7 comparison with the frozen key v6.3
K62=K63
k62=KOLD; c2=collections.Counter(p[2] for p in k62.values())
srt=lambda g:(num(g),g)
R.append('AGAINST KEY v6.3 (%d codes: S %d, P %d, T %d, N %d): v6.4 has %d codes: S %d (%+d), P %d (%+d), T %d (%+d), N %d (%+d); S+P %d against %d (%+d)'%(len(k62),c2['S'],c2['P'],c2['T'],c2['N'],len(k63),c['S'],c['S']-c2['S'],c['P'],c['P']-c2['P'],c['T'],c['T']-c2['T'],c['N'],c['N']-c2['N'],c['S']+c['P'],c2['S']+c2['P'],c['S']+c['P']-c2['S']-c2['P']))
gone=sorted([g for g in k62 if g not in k63],key=srt); new=sorted([g for g in k63 if g not in k62],key=srt)
cn=collections.Counter(k63[g][2] for g in new)
R.append('still present %d, no longer present %d (%s); new codes %d (S %d, P %d, T %d, N %d; with a letter under the group %d)'%(len(k62)-len(gone),len(gone),' '.join(gone),len(new),cn['S'],cn['P'],cn['T'],cn['N'],sum(1 for g in new if not g.isdigit())))
common=[g for g in sorted(k62,key=srt) if g in k63]
tr=collections.Counter((k62[g][2],k63[g][2]) for g in common if k62[g][2]!=k63[g][2])
up=sum(v for (a,b),v in tr.items() if 'NTPS'.index(b)>'NTPS'.index(a))
R.append('status changed %d (raised %d, lowered %d): %s'%(sum(tr.values()),up,sum(tr.values())-up,', '.join('%s->%s %d'%(a,b,v) for (a,b),v in sorted(tr.items()))))
low=[g for g in common if k62[g][2] in 'SP' and k63[g][2] in 'TN']
R.append('S/P in v6.3 that are T or N in v6.4: %d: %s'%(len(low),' ; '.join('%s %s/%s -> %s/%s [%s]'%(g,k62[g][1],k62[g][2],k63[g][1],k63[g][2],k63[g][8]) for g in low)))
changed=[g for g in common if k62[g][1]!='?' and k63[g][1]!='?' and norm(k62[g][1])!=norm(k63[g][1])]
chsp=[g for g in changed if k62[g][2] in 'SP' or k63[g][2] in 'SP']
R.append('values changed from v6.3 (normalised value differs): %d, of which S or P in v6.3 or in v6.4: %d (every one listed):'%(len(changed),len(chsp)))
def agr(g,v): return sum(1 for x in obs[g] if x[1] in 'SPT' and x[0]!='?' and norm(x[0])==norm(v))
for g in chsp: R.append('  %s\tv6.3 %s/%s (%d contexts now)\t-> v6.4 %s/%s (%d contexts)\tother: %s\taudit: %s'%(g,k62[g][1],k62[g][2],agr(g,k62[g][1]),k63[g][1],k63[g][2],agr(g,k63[g][1]),k63[g][4],k63[g][8]))
R.append('values changed, T in both keys: %d: %s'%(len(changed)-len(chsp),' ; '.join('%s %s -> %s'%(g,k62[g][1],k63[g][1]) for g in changed if g not in chsp)))
valnew=[g for g in common if k62[g][1]=='?' and k63[g][1]!='?']
R.append('N in v6.3 with a value in v6.4: %d: %s'%(len(valnew),' ; '.join('%s=%s/%s'%(g,k63[g][1],k63[g][2]) for g in valnew)))
raised=[g for g in common if k62[g][2] in 'TN' and k63[g][2] in 'SP']
sh=[g for g in raised if len(norm_text(k63[g][1]))<=2]
R.append('raised to S or P from T or N: %d (value of one or two letters: %d; longer: %d); new codes that are S or P at once: %d: %s'%(len(raised),len(sh),len(raised)-len(sh),cn['S']+cn['P'],' ; '.join('%s=%s/%s'%(g,k63[g][1],k63[g][2]) for g in new if k63[g][2] in 'SP')))
onlyhit=[g for g in raised if sum(1 for x in obs[g] if norm(x[0])==norm(k63[g][1]) and x[1] in 'SPT' and not x[2].endswith(('[hit]','[slot]','[hand]','[read]')))<=1]
R.append('  of the raised codes, %d had one old agreeing context (or none) and owe the second to the new despatches'%len(onlyhit))
R.append('codes with more than one value seen: %d (S/P among them: %d)'%(sum(1 for p in k63.values() if p[4]),sum(1 for p in k63.values() if p[4] and p[2] in 'SP')))
R.append('lettered codes %d (v6.3: %d)'%(sum(1 for g in k63 if not g.isdigit()),sum(1 for g in k62 if not g.isdigit())))
R.append('hand-proposal codes in the key: '+' ; '.join('%s=%s/%s (other: %s; v6.3 %s)'%(g,k63[g][1],k63[g][2],k63[g][4] or '-',('%s/%s'%(k62[g][1],k62[g][2]) if g in k62 else 'absent')) for g in HANDPV if g in k63))
with open(chf,'w',encoding='utf8') as f:
    f.write('# every code whose value or status differs between key v6.3 and key v6.4 (%s), and every new code. change: new / status / value / value+status\n'%tag)
    f.write('code\tchange\tv6_3_value\tv6_3_status\tv6_4_value\tv6_4_status\tSP_value_change\tv6_4_other_values\tv6_4_audit\tn_seen_v6_4\tnew_evidence\n')
    for g in sorted(k63,key=srt):
        ne=' ; '.join('%s[%s/%s]'%(e,v,cf) for v,cf,e,s,src in obs[g] if src[0] in 'LR' and (src[0]=='R' or src=='L301' or src in V7SRC))
        if g not in k62: f.write('\t'.join([g,'new','','',k63[g][1],k63[g][2],'',k63[g][4],k63[g][8],k63[g][3],ne])+'\n'); continue
        vch=g in changed or (k62[g][1]=='?')!=(k63[g][1]=='?'); sch=k62[g][2]!=k63[g][2]
        if vch or sch: f.write('\t'.join([g,'+'.join(x for x,y in (('value',vch),('status',sch)) if y),k62[g][1],k62[g][2],k63[g][1],k63[g][2],'yes' if g in chsp else '',k63[g][4],k63[g][8],k63[g][3],ne])+'\n')
with open(evf,'w',encoding='utf8') as f:
    f.write('# every group of the new despatches as it entered the build (%s). kind: read (reading context, one per code, despatch and value, T) / hit (key value of the time matched by scorer A, read as P) / slot (clear text between two hits, one group alone, T) / hand (hand proposal, T) / none (seen, no value: N or X) / unsure (left out).\n'%tag)
    f.write('despatch\tline\tpos\tgroup\tkind\tvalue\tconf\tnote\tkey_v6_3_status\tkey_v6_3_value\n')
    for r in EVROWS: f.write('\t'.join(map(str,r))+'\n')
# ---- F7 comparison with the frozen key v6.4
K64='key/key_v6_4.tsv'; assert md5f(K64)=='2083dd4c017856537be5a9e5fa3a2d1c', 'key v6.4 is not the frozen file'
k64=loadkey(K64); c4=collections.Counter(p[2] for p in k64.values())
R.append('AGAINST KEY v6.4 (%d codes: S %d, P %d, T %d, N %d): v7 has %d codes: S %d (%+d), P %d (%+d), T %d (%+d), N %d (%+d); S+P %d against %d (%+d)'%(len(k64),c4['S'],c4['P'],c4['T'],c4['N'],len(k63),c['S'],c['S']-c4['S'],c['P'],c['P']-c4['P'],c['T'],c['T']-c4['T'],c['N'],c['N']-c4['N'],c['S']+c['P'],c4['S']+c4['P'],c['S']+c['P']-c4['S']-c4['P']))
gone4=sorted([g for g in k64 if g not in k63],key=srt); new4=sorted([g for g in k63 if g not in k64],key=srt)
cn4=collections.Counter(k63[g][2] for g in new4)
R.append('v6.4 codes not in v7: %d; new codes against v6.4: %d (S %d, P %d, T %d, N %d; lettered %d)'%(len(gone4),len(new4),cn4['S'],cn4['P'],cn4['T'],cn4['N'],sum(1 for g in new4 if not g.isdigit())))
common4=[g for g in sorted(k64,key=srt) if g in k63]
tr4=collections.Counter((k64[g][2],k63[g][2]) for g in common4 if k64[g][2]!=k63[g][2])
R.append('status changed against v6.4: %d: %s'%(sum(tr4.values()),', '.join('%s->%s %d'%(a,b,v) for (a,b),v in sorted(tr4.items()))))
changed4=[g for g in common4 if k64[g][1]!='?' and k63[g][1]!='?' and norm(k64[g][1])!=norm(k63[g][1])]
chsp4=[g for g in changed4 if k64[g][2] in 'SP' or k63[g][2] in 'SP']
R.append('values changed from v6.4: %d, of which S or P in v6.4 or v7: %d'%(len(changed4),len(chsp4)))
with open(ch4,'w',encoding='utf8') as f:
    f.write('# every code whose value or status differs between key v6.4 and key v7 (%s), every new code and every v6.4 code absent from v7. change: new / gone / status / value / value+status\n'%tag)
    f.write('code\tchange\tv6_4_value\tv6_4_status\tv7_value\tv7_status\tSP_value_change\tv7_other_values\tv7_audit\tn_seen_v7\tv7_new_evidence\n')
    allc=sorted(set(k64)|set(k63),key=srt)
    for g in allc:
        ne=' ; '.join('%s[%s/%s]'%(e,v,cf) for v,cf,e,s_,src in obs.get(g,[]) if src in V7SRC)
        if g not in k64: f.write('\t'.join([g,'new','','',k63[g][1],k63[g][2],'',k63[g][4],k63[g][8],k63[g][3],ne])+'\n'); continue
        if g not in k63: f.write('\t'.join([g,'gone',k64[g][1],k64[g][2],'','','','','','',''])+'\n'); continue
        vch=g in changed4 or (k64[g][1]=='?')!=(k63[g][1]=='?'); sch=k64[g][2]!=k63[g][2]
        if vch or sch: f.write('\t'.join([g,'+'.join(x for x,y in (('value',vch),('status',sch)) if y),k64[g][1],k64[g][2],k63[g][1],k63[g][2],'yes' if g in chsp4 else '',k63[g][4],k63[g][8],k63[g][3],ne])+'\n')
INPUTS.append(('compare v6.4',K64,md5f(K64))); INPUTS.append(('old inputs list (v6.4)','key/key_v6_4_inputs.tsv',md5f('key/key_v6_4_inputs.tsv'))); INPUTS.append(('base script (v6.4)','scripts/build_v6_4.py',md5f('scripts/build_v6_4.py')))
INPUTS.append(('subscripts','transcription/subscripts_v2.tsv',md5f('transcription/subscripts_v2.tsv'))); INPUTS.append(('compare','key/key_v6_3.tsv',md5f(K63))); INPUTS.append(('old inputs list (v6.3)','key/key_v6_3_inputs.tsv',md5f('key/key_v6_3_inputs.tsv'))); INPUTS.append(('base script (v6.3)','scripts/build_v6_3.py',md5f('scripts/build_v6_3.py'))); INPUTS.append(('old inputs list','key/key_v6_2_inputs.txt',md5f('key/key_v6_2_inputs.txt'))); INPUTS.append(('base script','scripts/build_v6_2_final.py',md5f('scripts/build_v6_2_final.py')))
assert md5f('scripts/build_v6_2_final.py')=='e0aad93722b63debcc882e4938e062c2' and md5f('scripts/build_v6_3.py')=='875caad0cea0d709059e1de838ca74d1'
R.append('INPUT FILES READ: %d (md5 list in %s)'%(len(INPUTS),inp))
open(inp,'w',encoding='utf8').write('# inputs read by build_v8.py for tag %s. All are read-only and were not edited.\nmd5\tpath\trole\n'%tag+''.join('%s\t%s\t%s\n'%(m_,p_,s_) for s_,p_,m_ in INPUTS))
open(rep,'w',encoding='utf8').write('report\n'+'\n'.join(R)+'\n'); print('\n'.join(R))
