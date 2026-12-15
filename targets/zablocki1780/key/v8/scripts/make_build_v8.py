#!/usr/bin/env python3
"""make_build_v8.py: writes build_v8.py from the frozen build_v7.py (md5 14b478d10688dc214df1faad00b31453) by fixed text
replacements (each must apply exactly once). INPUT CHANGES ONLY: the build rule (two-context rule, S/P/T/N, E6 'P at most',
slot rule, alphabetical audit, --noread) is not touched. Run: python3 -I make_build_v8.py <build_v7.py> <out build_v8.py>"""
import sys, hashlib
src, out = sys.argv[1:3]
raw = open(src, 'rb').read(); assert hashlib.md5(raw).hexdigest() == '14b478d10688dc214df1faad00b31453', 'not the frozen build_v7.py'
s = raw.decode('utf-8')
HEAD = '''# build_v8.py: key v8 of the later Zablocki code (System A). Written 4 Dec 2026 by an AI agent from the frozen build_v7.py by
#   /home/claude/zab_p1/v8/scripts/make_build_v8.py (fixed text replacements, inputs only; the rule is unchanged). Not checked by a person. PRIVATE.
#   python3 -I -B build_v8.py v8 --p 66,83,96,111,121,131,151,160,180,188,214,224,236 --mode syll_init --protect 4 --noread [--leave ...] [--outdir DIR]
# NEW in v8 (G1-G4); everything below is build_v7.py, with only the lines marked G changed:
#  G1 inputs = every key v7 input unchanged + the 22 T3+T4 blind pairs (stamp manifest 38222b5c...), numbered despatch only
#     (cut_clear.py v1.0), aligned by scorer A with key v7 as anchor (/home/claude/zab_p1/v8/align, NOS.txt). Gate: V8_GATE_v1.0_4Dec2026.md.
#     The H1 ledgers (240 241 312 123 178 183) are NOT entered: F3 still refuses them, and all H1/H2/neighbour bars stay.
#  G2 F4: a T3+T4 ledger's key line must name key_v7.tsv. The new ledgers join V7SRC (no old-input md5 check; listed as new evidence).
#  G3 outputs <outdir>/key_v8[_<tag>]*.tsv (file suffixes as v7).
#  G4 regression: '--leave <the 22> --noread' must reproduce the rows of the frozen key_v7.tsv (md5 b06def0a...).
'''
reps = [
 ("V7SRC={'L'+x for x in ['70','309']+NEW7}",
  "V8A='/home/claude/zab_p1/v8/align/'; NEW8=[x for x in open(V8A+'NOS.txt').read().split()]; assert len(NEW8)==22, NEW8   # G1\n"
  "for _n in NEW8: assert _n not in NEWD, _n; NEWD[_n]=(V8A,'14')                                                          # G1\n"
  "V8SRC={'L'+x for x in NEW8}                                                                                             # G2\n"
  "V7SRC={'L'+x for x in ['70','309']+NEW7}|V8SRC                                                                          # G2"),
 ("assert ('key_v6_3.tsv' if no=='301' else 'key_v6_4.tsv' if src in V7SRC else 'key_v6_2.tsv')",
  "assert ('key_v6_3.tsv' if no=='301' else 'key_v7.tsv' if src in V8SRC else 'key_v6_4.tsv' if src in V7SRC else 'key_v6_2.tsv')"),
 ("stem=outdir+'/key_v7' if tag=='v7' else outdir+'/key_v7_%s'%tag",
  "stem=outdir+'/key_v8' if tag=='v8' else outdir+'/key_v8_%s'%tag"),
 ("HEAD=['# Key v7 (%s)", "HEAD=['# Key v8 (%s)"),
 ("and 24 new blind pairs of 1791-1792 (ledgers with key v6.4)",
  "and 24 new blind pairs of 1791-1792 (ledgers with key v6.4) and 22 T3+T4 blind pairs (ledgers with key v7)"),
 ("Built by build_v7.py (= build_v6_4.py with F1-F8, no reading contexts)",
  "Built by build_v8.py (= build_v7.py with G1-G4 = build_v6_4.py with F1-F8, no reading contexts)"),
 ("'# inputs read by build_v7.py for tag", "'# inputs read by build_v8.py for tag"),
]
for a, b in reps:
    n = s.count(a); assert n == 1, (n, a[:80]); s = s.replace(a, b)
open(out, 'w', encoding='utf-8').write(HEAD + s)
print('written', out)
