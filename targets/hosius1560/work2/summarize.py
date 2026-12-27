"""Write RESULTS.md from out/*.json."""
import json, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for f in sorted(glob.glob(os.path.join(HERE, 'out', '*.json'))):
    r = json.load(open(f, encoding='utf-8'))
    if isinstance(r, list) or 'real' not in r: continue
    rows.append(r)

def fmt(x): return 'no placement' if x <= -1e8 else f'{x:.3f}'

out = ['# hosius1560 work2: swarm results (26 December 2026)', '',
       'Scores are the final objective per figure (n-gram log-prob + 2.0 per letter, minus N x KL from Latin letter',
       'frequencies, minus 3 per triple repeat), so real and control runs of one row are comparable; rows are not',
       'comparable with each other. "beats" = real above every one of the 5 shuffled-figure controls. "ppl" = plain',
       'per-letter n-gram score of the real output (real Latin about -1.5 to -2.0, nonsense below -2.5).', '',
       '| run | real | 5 controls | beats | margin | ppl | output (start) |', '|---|---|---|---|---|---|---|']
for r in rows:
    txt = r.get('text', '')[:70].replace('|', '/')
    ctrl = ', '.join(fmt(c) for c in r['controls'])
    m = r['margin'] if r['real'] > -1e8 and min(r['controls']) > -1e8 else 'n/a'
    out.append(f"| {r['run']} | {fmt(r['real'])} | {ctrl} | {'yes' if r['beats'] else 'no'} | {m} | {r.get('plain_per_letter', '')} | {txt} |")
mp = os.path.join(HERE, 'out', 'meister_enum.json')
if os.path.exists(mp):
    L = json.load(open(mp))
    out += ['', '## Meister vowel-headed column design: exhaustive coverage test (meister_enum.py)', '',
            f'{len(L)} configurations (view x null x orientation x 1 or 2 columns per group), 200 shuffles each.',
            'Coverage = pair tokens falling on letter cells, best over every column choice, group order and start.', '',
            '| view | null | orient | cols/group | pairs | real | ctrl median | ctrl max | p(ctrl>=real) |', '|---|---|---|---|---|---|---|---|---|']
    for r in sorted(L, key=lambda r: r['p_ge'])[:12]:
        out.append(f"| {r['view']} | {r['null']} | {r['orient']} | {r['cols_per_group']} | {r['pairs']} | {r['real']} | {r['ctrl_median']} | {r['ctrl_max']} | {r['p_ge']} |")
open(os.path.join(HERE, 'RESULTS.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))

CONCL = """
## What the runs show (26 December 2026)

- Nothing reads as Latin or Italian sentences. The best-looking outputs are strings of word fragments
  (e.g. b1_flexcol_bare_n6 ".s.eali.ussumego.sedho.minec.olumfacta...", b3_poly_bare_zl "ositquidstuprimiciaemego...").
  Free searches of this size make such fragments from shuffled figures too.
- The degenerate optimum is gone: with the length-neutral score, the Latin frequency prior and the repeat penalty no
  run collapses into 'iiii'/'xxxx'.
- Several runs beat their 5 shuffled controls by small margins (0.015-0.058 per figure). None of them holds:
  - reseeding the same search loses the margin (flexcol nom null 6: +0.037 at seed 1560, -0.069 at seed 2;
    poly nom la-letters: +0.020, then -0.026 and -0.002; flexcol nom null 6 Italian +0.015, then -0.049;
    flexcol nom without singles +0.049, then -0.117; poly bare x0y0 -0.055, then -0.083 and -0.037, block control -0.007);
  - block-shuffled controls (blocks of 4 figures, keeping short repeats such as 2830 and 630) take away the bareT margin
    (+0.017/+0.020 against figure shuffles, -0.044 against block shuffles) and cut poly nom to +0.015-0.016;
  - where the margin survives a reseed (poly nom Italian: +0.052 and +0.058) the two outputs are different nonsense
    ("iaerzbis ltacauanoconsipr ..." and "rsonabge dranslatichteuac ..."). A key that is right gives the same text
    each time. The margin comes from the repeats in the real figures (628301 x2, 2830 x3, 630 x5): shuffling
    destroys them, and a fitted key scores the repeated stretch twice.
- Meister vowel-headed column design (exhaustive coverage, meister_enum.py): the lowest p-values (groups view,
  null 0) come from the repeated pairs alone: those configurations are just as extreme on the "best 21/42 cells of
  any kind" statistic (p 0.000-0.005), and relative to it the Meister cells add nothing (p_diff 0.04-0.9). The one
  Meister-specific p of 0.01 (groups, null 6, tu, 2 columns per group) is the best of 48 configurations, which is
  what chance gives. No evidence for the design.
- Cribs (poly: zeros skipped; pairhom: null 6 or 0, nom runs): no crib beats its controls reproducibly. 'rex' (pairhom null 6)
  beat them at seed 1560 (+0.026) and lost at seed 2 (-0.031); 'calix' (poly, bare string) beat them by +0.043 at seed 1560, then -0.028 and +0.009 at seeds 2 and 3, each
  time with a different nonsense text; 'pater' (poly) beat them by +0.001 with nonsense output ("ernei.usre.coniusutabaterui..."). 'maximilianus', 'communione' and (pairhom) several
  long cribs have no consistent placement at all.
- Verdict: no decipherment. The searches with controls give no signal for any of the systems tried; with
  119-157 figures and the tokenisation unknown, a negative result does not rule the systems out.
"""
open(os.path.join(HERE, 'RESULTS.md'), 'a', encoding='utf-8').write(CONCL)
