# Builds key-provenance.tsv: for every value of the Kassel code that we used, what it rests on (Team CIARA, for #3666).
# Claude Code (Claude Opus 5.5), 25 Dec 2026. Run from this folder: python make_package.py
# Inputs, all in this folder: letters/*_numbers.txt (our transcriptions of the thirteen coded letters),
# align/manual-values.tsv (values read by hand from the ministry's decipherments) and reading/alphabet-values.tsv
# (values set or corrected with the help of the code book's alphabetical order). In our working copy the same script also
# copied the letters into letters/ from our working folders; here they are already in place, so that step is left out.
# The rest is unchanged, and it writes the same key-provenance.tsv byte for byte.
import re, collections, pathlib
OUT = pathlib.Path(__file__).resolve().parent
L = [  # code, date, scans (numbers / decipherment), NA 2.01.08 inv./scan
 ('K21','1808-01-21','273/165r-166l','273/166-167'),
 ('No7','1808-05-09','273/258r-259l','273/259r'),
 ('M26','1808-05-26','273/274r','273/275r'),
 ('O03','1808-10-03','273/424r','273/420r'),
 ('O04','1808-10-04','273/413r','273/415r'),
 ('O22','1808-10-22','273/436r-437l','273/437r'),
 ('O24','1808-10-24','273/446r','273/447r'),
 ('J12','1809-01-12','274/22r','274/20-21'),
 ('A06','1809-04-06','274/116r','274/117r'),
 ('J10','1809-07-10','274/270r','274/269'),
 ('J24','1809-07-24','274/285r','274/286r'),
 ('A25','1809-08-25','274/309r','274/310'),
 ('N03','1809-11-03','274/433r','274/431'),
]
occ = collections.defaultdict(collections.Counter); counts = {}; doubt = {}
for code, date, s1, s2 in L:
    src = OUT / 'letters' / f'{code}_{date}_numbers.txt'
    toks = re.findall(r'\d+\??', ' '.join(l for l in open(src, encoding='utf-8') if not l.startswith('#')))
    counts[code] = len(toks); doubt[code] = [t for t in toks if t.endswith('?')]
    for t in toks:
        if not t.endswith('?'): occ[int(t)][code] += 1   # doubtful readings (marked ?) are left out of the occurrence counts
# values read from the decipherments: last row for a number wins (the file's own rule)
V = {}
for l in open(OUT / 'align' / 'manual-values.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    n, v, c, w = (l.rstrip('\n').split('\t') + ['', '', ''])[:4]
    V[int(n)] = dict(value=v, kind={'s':'D','l':'D','g':'Dg'}[c], conf=c, where=w)
# values set or corrected with the help of the alphabetical order (they override the rows above for the same number); slips are left out of the key
for l in open(OUT / 'reading' / 'alphabet-values.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    n, v, k, w = (l.rstrip('\n').split('\t') + ['', '', ''])[:4]
    if k == 'slip': continue
    V[int(n)] = dict(value=v, kind={'cut':'Dc','read':'D','slot':'O','sense':'S','stop':'P'}[k], conf=k, where=w)
REST = {'D':'decipherment', 'Dg':'decipherment, placement uncertain (not counted as read)', 'Dc':'decipherment for the letters; the cut between groups set by the alphabetical order',
        'O':'ALPHABETICAL ORDER and sense; no decipherment gives it (grade I, a hole in our count)', 'S':'SENSE only; no decipherment gives it (a hole in our count)',
        'P':'ALPHABETICAL ORDER: last number before a new letter section, seen only at sentence breaks and ends; carries no word'}
with open(OUT / 'key-provenance.tsv', 'w', encoding='utf-8') as f:
    f.write('# Every value of the Kassel code that we used, and what it rests on. Built 25 Dec 2026 by make_package.py from align/manual-values.tsv and reading/alphabet-values.tsv (Team CIARA; Claude Code, Claude Opus 5.5; no human check).\n')
    f.write('# class: D = read from a decipherment of 1808-1809 (where = letter codes and the word); Dg = placed in a decipherment but the placement is uncertain (not counted); Dc = letters read from a decipherment, cut between groups set by the order;\n')
    f.write('#        O = from the ALPHABETICAL ORDER of the code book plus the sense, NOT from any decipherment; S = from the sense only; P = a stop carrying no word, by the order.\n')
    f.write('# Letter codes: K21 No7 M26 O03 O04 O22 O24 J12 A06 J10 J24 A25 N03 are the thirteen Kassel letters (see README); A6 = Van Spaen\'s annex no. 6 of 15 Jan 1808 (inv. 281, decipherment on scan 87), not a Kassel letter.\n')
    f.write('# in_kassel_letters = how often the number occurs in the thirteen number transcriptions here, sure readings only (0 = it occurs only in the Van Spaen texts, or only as a doubtful reading marked ?).\n')
    f.write('number\tvalue\tclass\trests_on\tconf_or_kind\twhere_read_or_evidence\tin_kassel_letters\n')
    for n in sorted(V):
        r = V[n]; o = occ.get(n, {})
        f.write(f"{n}\t{r['value']}\t{r['kind']}\t{REST[r['kind']]}\t{r['conf']}\t{r['where']}\t{sum(o.values())}{' (' + ', '.join(f'{k} {c}' for k, c in sorted(o.items())) + ')' if o else ''}\n")
cls = collections.Counter(r['kind'] for r in V.values())
print('groups per letter:', counts, 'total', sum(counts.values()))
print('doubtful (?):', sum(len(v) for v in doubt.values()), {k: v for k, v in doubt.items() if v})
print('values:', len(V), dict(cls))
print('order or sense values that also occur in a Kassel letter:', [(n, V[n]['value'], V[n]['kind']) for n in sorted(V) if V[n]['kind'] in ('O','S') and n in occ])
