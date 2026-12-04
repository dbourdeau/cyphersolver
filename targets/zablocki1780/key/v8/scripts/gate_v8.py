#!/usr/bin/env python3
"""gate_v8.py (4 Dec 2026): V8 gate counts. Read-only. Reads the six spent H1 scorer A ledgers (key v7) with classify()
of zab_p1/scripts/miss_table.py (as miss_h1.py does) and the 22 frozen T3+T4 blind CIPHER files (no clear file is read).
Fixable classes as MISS_TABLE.md (v1.0): unseen bare, unseen lettered (both), T right, T wrong, wrong P.
Not fixable by more pairs alone: wrong S, doubt, null/mark. Coverage: does each missed code occur as a sure group in T3+T4 ciphers?"""
import re, collections, glob, json
V='/home/claude/zab_p1/h1/results/verification/'
src=open('/home/claude/zab_p1/scripts/miss_table.py',encoding='utf-8').read()
ns={}; exec(src.split('TESTS = [')[0], ns)
exec(src[src.index('CLASSES = '):src.index('def classify')]+'def classify'+src.split('def classify')[1].split('\n\n\n')[0], ns)
key=ns['read_key'](V+'key_v7.tsv')
FIX=['UNSEEN_BARE','UNSEEN_LETTERED_base_in_key','UNSEEN_LETTERED_base_unseen','T_RIGHT','T_WRONG','P_WRONG']
NOT=['S_WRONG','DOUBT','MARK']
# T3+T4 sure groups
cov=collections.Counter()
for f in glob.glob('/home/claude/zab_p1/returns_T34/CIPHER_No*.txt'):
    for l in open(f,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        toks=re.sub(r'\{[^}]*\}',' ',l).split()[1:]
        for t in toks:
            t=t.lstrip('^~')
            if '?' in t: continue
            m=re.fullmatch(r'(\d+)(?:_([a-z]+))?',t)
            if m: cov[m.group(1)+(m.group(2) or '')]+=1
out={}; tot=collections.Counter(); covtot=collections.Counter()
for n in (240,241,312,123,178,183):
    rows=ns['read_ledger'](V+f'scorerA_No{n}/No{n}_ledger.tsv')
    c=collections.Counter(); cc=collections.Counter(); codes=collections.defaultdict(set)
    for r in rows:
        k=ns['classify'](r,key); c[k]+=1
        g=ns['norm'](r['group'])
        if k in FIX+['S_WRONG']:
            codes[k].add(g)
            if cov.get(g): cc[k]+=1
    scored=sum(v for k,v in c.items() if k in ns['CLASSES'])
    out[n]=dict(counts={k:c.get(k,0) for k in ns['CLASSES']},scored=scored,
                fix=sum(c.get(k,0) for k in FIX),notfix=sum(c.get(k,0) for k in NOT),
                in_T34={k:cc.get(k,0) for k in FIX+['S_WRONG']})
    tot.update({k:c.get(k,0) for k in ns['CLASSES']}); covtot.update(cc)
out['total']=dict(counts=dict(tot),in_T34=dict(covtot),T34_distinct_sure_codes=len(cov),T34_sure_tokens=sum(cov.values()))
print(json.dumps(out,indent=1))
