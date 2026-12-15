#!/usr/bin/env python3
"""make_build_v7.py: writes build_v7.py from the frozen build_v6_4.py by fixed text replacements (each must apply exactly once).
The build RULE (two-context rule, S/P/T/N, E6 'P at most', slot rule, alphabetical audit syll_init protect 4) is not touched.
Run: python3 -I make_build_v7.py <build_v6_4.py> <out build_v7.py>"""
import sys, hashlib
src, out = sys.argv[1:3]
s = open(src, encoding='utf-8').read()
assert hashlib.md5(s.encode('utf-8')).hexdigest() == hashlib.md5(open(src, 'rb').read()).hexdigest()
HEAD = '''# build_v7.py: key v7 of the later Zablocki code (System A). Written 4 Dec 2026 by an AI agent from build_v6_4.py by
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
'''
reps = [
 ("tag=sys.argv[1]; args=sys.argv[2:]; noread='--noread' in args",
  "tag=sys.argv[1]; args=sys.argv[2:]; noread='--noread' in args\nassert noread, 'key v7 is built without reading contexts (PROTOCOL_v7_prereg section 2): give --noread'   # F2"),
 ("NEWD=collections.OrderedDict([('108',(ADJ,'14')),('162',(ADJ,'14')),('185',(ADJ,'14')),('302',(T93,'21')),('303',(T93,'21')),('301',(T301,'14'))])   # E1",
  "NEWD=collections.OrderedDict([('108',(ADJ,'14')),('162',(ADJ,'14')),('185',(ADJ,'14')),('302',(T93,'21')),('303',(T93,'21')),('301',(T301,'14'))])   # E1\n"
  "T64='/home/claude/zablocki_test_v6_4/'; V7A='/home/claude/zab_p1/v7/align/'                                                   # F1\n"
  "NEW7=[x for x in open(V7A+'NOS.txt').read().split()]; assert len(NEW7)==24, NEW7\n"
  "NEWD['70']=(T64,'14'); NEWD['309']=(T64,'21')\n"
  "for _n in NEW7: NEWD[_n]=(V7A,'14')\n"
  "V7SRC={'L'+x for x in ['70','309']+NEW7}\n"
  "H1H2={240,241,312,123,178,183,239,243,246,113,125,196}; BARNB={112,114,122,124,126,177,179,182,184,195,197,238,242,244,245,247,311,313}   # F3\n"
  "OUT7={73,81,89,98,105,148,171,255}; CLOSED14=set(range(122,126))|{107,209,210,217,218,232,233}|set(range(299,306))|set(range(309,313))\n"
  "assert not {int(x) for x in NEWD}&(H1H2|BARNB|OUT7), 'a refused despatch is among the ledgers'"),
 ("            if no in HELD|NEAR or (sc and int(sc.group(1)) in BARSCAN): return",
  "            if no in H1H2|BARNB|OUT7: sys.exit('F3 REFUSED: old source line of despatch %d (H1/H2, barred neighbour or kept out)'%no)   # F3\n"
  "            if no in HELD|NEAR or (sc and int(sc.group(1)) in BARSCAN): return"),
 ("    mres=manifest(base+'RESULT_MANIFEST.txt'); min_=manifest(base+'FREEZE_INPUTS.txt')",
  "    sfx='_'+no if base==T64 else ''                                                                                         # F5\n"
  "    mres=manifest(base+'RESULT_MANIFEST%s.txt'%sfx); min_=manifest(base+'FREEZE_INPUTS%s.txt'%sfx)"),
 ("        if hdr is None: hdr=p; assert ('key_v6_3.tsv' if no=='301' else 'key_v6_2.tsv') in open(led,encoding='utf8').read(400); continue   # E1",
  "        if hdr is None: hdr=p; assert ('key_v6_3.tsv' if no=='301' else 'key_v6_4.tsv' if src in V7SRC else 'key_v6_2.tsv') in open(led,encoding='utf8').read(400); continue   # E1, F4"),
 ("        if g in PUNCT or r['status'].startswith('punct'): st['stops and marks skipped']+=1; continue\n        st['groups']+=1",
  "        if unit=='14' and int(m.group(1)) in CLOSED14: sys.exit('F3 REFUSED: ledger line on a closed scan: '+ev0)              # F3\n"
  "        if g in PUNCT or r['status'].startswith('punct'): st['stops and marks skipped']+=1; continue\n        st['groups']+=1"),
 ("    if not (s_.startswith('L301')): assert OLD63.get(p_)==m_, 'input differs from key_v6_3_inputs.tsv: '+p_",
  "    if not (s_.startswith('L301')) and s_.split()[0] not in V7SRC: assert OLD63.get(p_)==m_, 'input differs from key_v6_3_inputs.tsv: '+p_\n"
  "OLD64={}                                                                                                                       # F6\n"
  "for l in open('key/key_v6_4_inputs.tsv',encoding='utf8'):\n"
  "    p=l.rstrip('\\n').split('\\t')\n"
  "    if len(p)==3 and re.fullmatch(r'[0-9a-f]{32}',p[0]): OLD64[p[1]]=p[0]\n"
  "for s_,p_,m_ in INPUTS:\n"
  "    if s_.split()[0] not in V7SRC: assert OLD64.get(p_)==m_, 'input differs from key_v6_4_inputs.tsv: '+p_"),
 ("stem=outdir+'/key_v6_4' if tag=='v6_4' else outdir+'/key_v6_4_%s'%tag",
  "stem=outdir+'/key_v7' if tag=='v7' else outdir+'/key_v7_%s'%tag                                                          # F7"),
 ("rep=stem+'_report.tsv'; inp=stem+'_inputs.tsv'; evf=stem+'_evidence.tsv'; chf=stem+'_changes.tsv'",
  "rep=stem+'_report.tsv'; inp=stem+'_inputs.tsv'; evf=stem+'_evidence.tsv'; chf=stem+'_changes_vs_v6_3.tsv'; ch4=stem+'_changes_vs_v6_4.tsv'   # F7"),
 ("for f in (pre,fin,rep,inp,evf,chf): assert", "for f in (pre,fin,rep,inp,evf,chf,ch4): assert"),
 ("HEAD=['# Key v6.4 (%s), later-1789 Zablocki code (Berlin despatches 1789-1793). Built by scripts/build_v6_4.py from the key v6.3 evidence",
  "HEAD=['# Key v7 (%s), later-1789 Zablocki code (Berlin despatches 1789-1793). Built by build_v7.py (= build_v6_4.py with F1-F8, no reading contexts) from the key v6.3 evidence"),
 ("and 302, 303 (ZbPop 21), plus reading contexts from 39 pieces of 1792 read without a clear copy%s%s.\\n'",
  "and 302, 303, 309 (ZbPop 21), Nos 70 and 309 (key v6.4 test ledgers) and 24 new blind pairs of 1791-1792 (ledgers with key v6.4); no reading contexts%s%s.\\n'"),
 ("(src[0]=='R' or src=='L301'))", "(src[0]=='R' or src=='L301' or src in V7SRC))"),
]
for a, b in reps:
    n = s.count(a)
    assert n == 1, (n, a[:80])
    s = s.replace(a, b)
# F7: comparison against the frozen key v6.4, appended before the input list is written
anchor = "INPUTS.append(('subscripts','transcription/subscripts_v2.tsv'"
assert s.count(anchor) == 1
CMP = r'''# ---- F7 comparison with the frozen key v6.4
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
'''
s = s.replace(anchor, CMP + anchor)
s = s.replace("open(inp,'w',encoding='utf8').write('# inputs read by scripts/build_v6_4.py", "open(inp,'w',encoding='utf8').write('# inputs read by build_v7.py")
open(out, 'w', encoding='utf-8').write(HEAD + s)
print('written', out)
