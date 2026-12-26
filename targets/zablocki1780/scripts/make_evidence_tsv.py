# Build key_v9_6_evidence.tsv from the frozen key v9.6 (byte-identical file left untouched).
# Usage: python3 -I make_evidence_tsv.py KEY_v9_6.tsv KEY_v8.tsv OUT.tsv
# AI work (Claude Opus 5.5) for Malcolm McBratney, 25 Dec 2026; no person has checked it by hand. MIT licence.
import sys, re, collections
def load(f):
    d = {}; order = []
    for l in open(f, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        t = l.rstrip('\n').split('\t')
        if t[0] == 'code': continue
        d[t[0]] = t; order.append(t[0])
    return d, order
k, order = load(sys.argv[1]); v8, _ = load(sys.argv[2])
POS = re.compile(r'^(?:No(\w+):)?(\d+)s(\d+):(\S+?)((?:\[(?:hit|slot|hand|read|underlined)\])*)\[([^\]]*)/([A-Z])\]$')
out = ['\t'.join(['code', 'value', 'status', 'n_seen', 'n_letters', 'other_values', 'source', 'audit', 'since_v8', 'evidence'])]
unparsed = 0
for c in order:
    t = k[c]
    code, val, st, n, other, src, seen, ev, aud = t[:9]
    letters = sorted(set(x for x in seen.split('+') if x), key=lambda s: (not s[0].isalpha(), s))
    grades = collections.Counter(); tags = collections.Counter(); notes = []
    for seg in [s.strip() for s in ev.split(' ; ') if s.strip()]:
        m = POS.match(seg)
        if not m: notes.append(seg); unparsed += 1; continue
        for tg in re.findall(r'\[(\w+)\]', m.group(5)): tags[tg] += 1
        grades[m.group(7)] += 1
    nctx = sum(grades.values())
    parts = ['%d context%s' % (nctx, '' if nctx == 1 else 's')]
    if nctx:
        parts.append('grades ' + ', '.join('%s %d' % (g, grades[g]) for g in 'SPTNX' if grades[g]))
    if tags: parts.append('tags ' + ', '.join('%s %d' % (g, tags[g]) for g in sorted(tags)))
    if letters: parts.append('seen in ' + ' '.join(letters))
    if notes: parts.append('notes: ' + ' | '.join(notes))
    if c not in v8: s8 = 'new since v8'
    elif (v8[c][1], v8[c][2]) != (val, st): s8 = 'changed (v8: %s/%s)' % (v8[c][1], v8[c][2])
    else: s8 = 'as v8'
    out.append('\t'.join([code, val, st, n, str(len(letters)), other, src, aud, s8, '; '.join(parts)]))
hdr = ['# Zablocki key v9.6 (later Berlin code, 1789-1793), released 25 Dec 2026. Derived by make_evidence_tsv.py from key_v9_6.tsv (frozen 2026-12-20T10:15:48Z, SHA-256 0e6d9dd81e2c4c75c7ef5d400d6876ace81318bf797efd339611cea926d8e178); the frozen file is filed beside it unchanged.',
       '# status: S strong, P probable (two or more agreeing contexts), T tentative (one context or no agreement), N seen, no value. evidence: counts of the contexts in the frozen evidence column by grade (S/P/T/N/X as recorded there) and tag ([hit], [slot], [hand], [read]); letters as in seen_in; notes = the rule notes of later key rounds.',
       '# since_v8: compared with key/v8/key_v8.tsv. AI work; no person has checked it by hand. Text CC BY 4.0, Malcolm McBratney; source AGAD Warszawa, Zbior Popielow.']
open(sys.argv[3], 'w', encoding='utf-8').write('\n'.join(hdr + out) + '\n')
print('rows', len(out) - 1, 'segments not position-shaped (kept as notes):', unparsed)
c8 = collections.Counter(l.split('\t')[8].split(' (')[0] for l in out[1:]); print(dict(c8))
