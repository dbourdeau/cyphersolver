"""apply_c.py: apply the blind calls of rule c mechanically (kirchmann_fix_2026-12-20, Claude Opus 5.5, 20 Dec 2026).

Run from output/kirchmann_fix_2026-12-20/:  python3 -I scripts/apply_c.py WORKTREE_TARGET_DIR
Inputs: base/ (reverted, scripts/make_base.py), private/PLACES_private.tsv, settle/S1/SETTLER_S1.tsv, settle/S2/SETTLER_S2.tsv,
settle/S3/SETTLER_S3.tsv + settle/PLACES_S3.tsv + t0068/0068R_merged.tsv (0068R), settle/T/CALLS_T.tsv (third reader and
second blind calls), ../review_kirchmann_places_2026-12-20/RESULT.tsv (SETTLED places), the target's reading/CHECKS_*.tsv.
Outputs: settled/<page>_final.tsv (every page of base/ plus 0068R), settled/APPLIED_c.tsv (one row per place),
settled/CHECKS_N1.tsv, settled/CHECKS_jan1717.tsv, settled/CHECKS_k2.tsv.
Rules (freeze/SETTLE_RULE_2026-12-20c.md):
- choose: settled when confidence is sure or likely and the value is one of the options, or when sure of a third value;
  else the place keeps its options (open).
- the checker's three places (0087L x204/x404; 0110R 464/484 twice): settled only when the settler's call and the
  second blind call (settle/T) are both sure or likely and give the same value.
- look: 'slip' if the value read is the transcribed value; 'misread' if it is another definite value one digit away
  (same strike): the transcription takes the value read and the check row is dropped (the word counts only if the key
  gives it from that value); 'slip' with note 'undecided' if braces hold the transcribed value and a one-digit
  alternative; else 'other' (the row is dropped, the word is a hole).
- the review's SETTLED places (0089L P3, P5) are applied as stated there; its SPLIT places (P2, L02, L18, L19, L21) are
  settled when the third reader (settle/T) is sure or likely and agrees with an earlier blind call's definite value.
"""
import csv, shutil, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent; TGT = Path(sys.argv[1])
B, O = H / 'base', H / 'settled'; O.mkdir(exist_ok=True)
def rows(p): return list(csv.DictReader((l for l in open(p, encoding='utf-8') if not l.startswith('#')), delimiter='\t'))
def opts(t): return t[1:-1].split('|') if t.startswith('{') else [t]
def onedig(a, b): return a.startswith('x') == b.startswith('x') and len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1
def definite(v): return v and '{' not in v and '?' not in v

pages = {}
def load(p, src):
    R = rows(src); pages[p] = (list(R[0].keys()), R, {r['run_no']: r['numbers'].split() for r in R})
for f in sorted(B.glob('*_final.tsv')): load(f.name[:-10], f)
load('0068R', H / 't0068' / '0068R_merged.tsv')

calls = {}
for f in ('settle/S1/SETTLER_S1.tsv', 'settle/S2/SETTLER_S2.tsv', 'settle/S3/SETTLER_S3.tsv'):
    if (H / f).exists():
        for r in rows(H / f): calls[r['id'].strip()] = r
T = {r['id'].strip(): r for r in rows(H / 'settle/T/CALLS_T.tsv')} if (H / 'settle/T/CALLS_T.tsv').exists() else {}
places = rows(H / 'private/PLACES_private.tsv') + [dict(r, origin='0068R doubtful after the merge of two blind readings') for r in rows(H / 'settle/PLACES_S3.tsv')]
THIRD = {}   # third blind call where the settler and the second call disagree (settle/S4)
if (H / 'settle/S4/CALL_P172b.tsv').exists():
    for r in rows(H / 'settle/S4/CALL_P172b.tsv'): THIRD['P172'] = (r['value'].strip(), r['confidence'].strip())
CHECKER = {('0087L', '4', '56'): 'T08', ('0110R', '2', '151'): 'T06', ('0110R', '4', '25'): 'T07'}
log = []; looks = {}
for pl in places:
    pid, p, run, gi = pl['id'], pl['page'], pl['run'], int(pl['group_index'])
    toks = pages[p][2][run]; cur = toks[gi]; c = calls.get(pid)
    if c is None: log.append((pid, p, run, gi, pl['mode'], pl['options'], '', '', cur, 'no call')); continue
    v, conf = c['value'].strip(), c['confidence'].strip()
    if pl['mode'] == 'look':
        if v == cur: verdict, val, note = 'slip', '', 'written as transcribed'
        elif definite(v) and onedig(v, cur) and conf in ('sure', 'likely'):
            verdict, val, note = 'misread', v, 'written as the one-digit alternative: the token is replaced by the value read and no slip allowance is kept'
            toks[gi] = v
        elif v.startswith('{') and cur in opts(v) and any(onedig(o, cur) for o in opts(v) if o != cur): verdict, val, note = 'slip', '', 'undecided'
        else: verdict, val, note = 'other', '', 'neither the transcribed value nor a one-digit alternative'
        looks[(p, run, str(gi))] = (verdict, val, note, pid, v, conf)
        log.append((pid, p, run, gi, 'look', '', v, conf, cur, verdict + (' ' + val if val else ''))); continue
    op = opts(pl['options']); key = (p, run, str(gi))
    if key in CHECKER:
        t = T.get(CHECKER[key], {}); tv, tc = t.get('value', '').strip(), t.get('confidence', '').strip()
        ok = conf in ('sure', 'likely') and tc in ('sure', 'likely') and v == tv and definite(v)
        third = THIRD.get(pid)
        if not ok and third and third[1] in ('sure', 'likely') and definite(third[0]) and (
                (third[0] == v and conf in ('sure', 'likely')) or (third[0] == tv and tc in ('sure', 'likely'))):
            ok, v, tv = True, third[0], third[0] + f' (third blind call {third[0]} {third[1]}; calls {c["value"].strip()} / {t.get("value", "").strip()})'
        new = v if ok else pl['options']; res = f'settled (second blind call {CHECKER[key]} {tv} {tc})' if ok else f'open (second blind call {CHECKER[key]}: {tv or "none"} {tc})'
    elif conf in ('sure', 'likely') and v in op and definite(v): new, res = v, 'settled'
    elif conf == 'sure' and definite(v) and v not in op: new, res = v, 'settled (third value, sure)'
    else: new, res = (cur if '{' in cur else pl['options']), f'open: {conf}' + (f', {c.get("ink", "").strip()}' if c.get('ink') else '')
    toks[gi] = new
    log.append((pid, p, run, gi, 'choose', pl['options'], v, conf, new, res))

# the review of the eleven places (output/review_kirchmann_places_2026-12-20)
REV = '../review_kirchmann_places_2026-12-20/RESULT.tsv'
rev = {r['place']: r for r in rows(H / REV)}
for place, (p, run, gi, val) in {'P3': ('0089L', '1', 20, 'x203'), 'P5': ('0089L', '2', 7, 'x218')}.items():
    assert rev[place]['class'] == 'SETTLED'
    toks = pages[p][2][run]; was = toks[gi]; toks[gi] = val
    log.append((place, p, run, gi, 'review', '', rev[place]['my_call'] + ' / ' + rev[place]['helper_call'], 'both blind', val, f'settled by the review (was {was})'))
# SPLIT places: third reader T01-T05 against the earlier definite blind calls
SPLIT = {'P2': ('T01', '0089L', '1', 6, ['x219'], None),            # helper: struck; reviewer cannot tell
         'L02': ('T02', '0053L', '4', 24, ['x219', 'x214'], 'k2'),  # k2 look x219; review helper 2 1 4 (reviewer not blind)
         'L18': ('T03', '0058L', '1', 163, ['x244'], 'k2'),         # reviewer 2 4 4; helper and k2 look not definite
         'L19': ('T04', '0058L', '5', 17, ['x202'], 'k2'),          # review helper 2 0 2
         'L21': ('T05', '0110R', '2', 41, ['x208', 'x268'], 'k2')}  # reviewer 2 0 8; helper 2 6 8
ck2 = rows(TGT / 'reading/CHECKS_k2.tsv'); k2hdr = list(ck2[0].keys())
for place, (tid, p, run, gi, earlier, kind) in SPLIT.items():
    t = T.get(tid, {}); tv, tc = t.get('value', '').strip(), t.get('confidence', '').strip()
    ok = tc in ('sure', 'likely') and definite(tv) and tv in earlier
    if kind is None:
        if ok: pages[p][2][run][gi] = tv
        log.append((place, p, run, gi, 'review split', '', tv, tc, tv if ok else pages[p][2][run][gi], 'settled by third reader' if ok else 'open (third reader does not agree with an earlier definite call)'))
        continue
    row = [r for r in ck2 if (r['page'], r['run'], r['group']) == (p, run, str(gi))][0]
    cur = pages[p][2][run][gi]
    if ok:
        if tv == cur: row.update(verdict='slip', value='', note=f'written as transcribed (third reader {tid}, rule c)')
        elif tv == rev[place]['word_needs'].strip(): row.update(verdict='misread', value=tv, note=f'written as the value the word needs (third reader {tid}, rule c)')
        else: row.update(verdict='other', value='', note=f'third value {tv} (third reader {tid}, rule c)')
    log.append((place, p, run, gi, 'review split', '', tv, tc, row['verdict'] + ' ' + row['value'], 'settled by third reader' if ok else 'open (third reader does not agree with an earlier definite call)'))

for f in sorted(B.glob('*.tsv')):
    if not f.name.endswith('_final.tsv'): shutil.copy2(f, O / f.name)
for p, (hdr, R, runs) in pages.items():
    with open(O / f'{p}_final.tsv', 'w', encoding='utf-8') as f:
        f.write('\t'.join(hdr) + '\n')
        for r in R:
            r = dict(r, numbers=' '.join(runs[r['run_no']])); f.write('\t'.join(r.get(h, '') or '' for h in hdr) + '\n')
# checks
def write_checks(name, rws, hdr):
    with open(O / name, 'w', encoding='utf-8') as f:
        f.write('\t'.join(hdr) + '\n')
        for r in rws: f.write('\t'.join(str(r.get(h, '') or '') for h in hdr) + '\n')
for name in ('CHECKS_N1.tsv', 'CHECKS_jan1717.tsv'):
    R = rows(TGT / 'reading' / name); hdr = list(R[0].keys()); out = []
    for r in R:
        k = (r['page'], r['run'], r['group'])
        if k == ('0059R', '5', '10'): continue   # the lead agent's 18 Dec 'misread' x241: the group is now a choose place (rule c)
        if k in looks:
            verdict, val, note, pid, v, conf = looks[k]
            if verdict in ('other', 'misread'): continue   # misread: the transcription now carries the value read (no slip allowance)
            r = dict(r, verdict=verdict, value=val)
            for h in ('seen', 'note'):
                if h in r: r[h] = f'blind look {pid} (rule c): read {v}, {conf}; {note}'
        out.append(r)
    write_checks(name, out, hdr)
write_checks('CHECKS_k2.tsv', ck2, k2hdr)
with open(O / 'APPLIED_c.tsv', 'w', encoding='utf-8') as f:
    f.write('id\tpage\trun\tgroup\tmode\toptions\tcall\tconfidence\tresult_value\tresult\n')
    for x in log: f.write('\t'.join(map(str, x)) + '\n')
from collections import Counter
print(Counter(x[-1].split(' ')[0].split(':')[0] for x in log))
