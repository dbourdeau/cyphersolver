"""Write key/KEY.tsv: key v6.4 (key/v6_4/key_v6_4.tsv, frozen 3 Dec 2026 12:28Z) with one column added, guess_flag,
for every S or P value: how far it rests on readers' guesses ([read] contexts, made by AI readers from decodes of the
1792 despatches that have no clear copy). Nothing else in a row is changed.
    python3 -I scripts/make_key_tsv.py        (run from the target folder)
guess_flag: aligned = no reading context among the agreeing ones; aligned+guess = a reading agrees, two aligned
contexts stand without it; ONE-ALIGNED+GUESS = one aligned context plus readings; GUESS-ONLY = readings only.
The last two (11 + 129 = 140) are not values recovered from a clear text: treat them as proposals (grade I)."""
import re, unicodedata, collections
SRC = 'key/v6_4/key_v6_4.tsv'; DST = 'key/KEY.tsv'
def norm(v):
    v = unicodedata.normalize('NFD', v.lower()); v = ''.join(c for c in v if unicodedata.category(c) != 'Mn')
    return v.replace('-', '').replace('_', ' ').strip()
EV = re.compile(r'(.*?)\[([^\[\]]*)/([SPTNX?])\]$')
out = []; cnt = collections.Counter()
for l in open(SRC, encoding='utf8'):
    l = l.rstrip('\n'); p = l.split('\t')
    if l.startswith('#'): out.append(l); continue
    if p[0] == 'code': out.append(l + '\tguess_flag'); continue
    flag = ''
    if len(p) > 7 and p[2] in ('S', 'P'):
        ra = al = 0
        for e in p[7].split(' ; '):
            m = EV.match(e.strip())
            if not m: continue
            src, v, c = m.groups()
            if c not in 'SPT' or v == '?' or norm(v) != norm(p[1]): continue
            if src.endswith('[read]'): ra += 1
            else: al += 1
        flag = 'aligned' if ra == 0 else 'aligned+guess' if al >= 2 else 'ONE-ALIGNED+GUESS' if al == 1 else 'GUESS-ONLY'
        cnt[flag] += 1
    out.append(l + '\t' + flag)
hdr = ['# KEY.tsv = key v6.4 with the column guess_flag added by scripts/make_key_tsv.py (4 Dec 2026). Counts of S/P values: ' +
       ', '.join('%s %d' % kv for kv in sorted(cnt.items())) + ' (total %d).' % sum(cnt.values()),
       '# GUESS-ONLY and ONE-ALIGNED+GUESS values rest on AI readers\' guesses from the 1792 decodes, not on a clear text: they are proposals, not recovered values. Status S/P/T/N maps to the project grades as S -> C, P -> C (two agreeing contexts), T -> M, guess-flagged P -> I.']
open(DST, 'w', encoding='utf8').write('\n'.join(hdr + out) + '\n')
print(dict(cnt), sum(cnt.values()))
