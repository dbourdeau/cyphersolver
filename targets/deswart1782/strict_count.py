"""Strict read-bar count for R1036 and R1040 part 2 (20 Dec 2026).

README Conventions (19 Nov 2026): only sure words count; a word whose value was inferred from context is a hole.
The readings mark unvalued codes, supplied and partly carried words already (v10_relabel measure). They do not mark
groups whose key value was taken from context rather than read in R1038 (decode_1765.py: R1036_INFERRED, R1040_B19
and the part of R1036_SEPT30 fixed by alphabetical place). This script counts, per document, the least number of words
those groups touch: one word per run of consecutive context-valued groups (a syllable run joins into one word), and
only where the group carries a value in the decode (an unvalued group is already a hole in the reading).

    python strict_count.py
"""
import csv, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / 'research' / 'reading_audit'))
import v10_relabel as v

KEY_SOURCE = {r['code']: r['status'] for r in csv.DictReader(open(ROOT / 'R1038_key_parsed.tsv', encoding='utf-8'), delimiter='\t')}
# R1036_SEPT30 entries read on the R1038 scans (word left of its code, NOTES 30 Sept 2026) or read there with a high
# reading (b19); the rest of R1036_SEPT30 was fixed by the entry's alphabetical place and its contexts (grade I).
SEPT30_SCAN = {'54^"', '314^"', '941^_', '47^_', '52^o', '71^"', '191'}
# 20 Dec 2026: context values checked on the R1038 scans (R1038_scan_readings.tsv, rows dated 2026-12-20). Confirmed
# there, so read from the key: 743 dat (p7 = image 5436, top block; DECODE "dak?"), 28^_ ig (p8 = 5437, row of 951 and
# 104^_ ig), 922 de Hertog van (p8, legible). Contradicted by the key, so holes until the readings are redone with the
# key's word: 715 gemeld (p7, row 715 between 714 gemeen and 716; the context value was "beid"), 39 deszelfs (p5 = 5434,
# row of 962 deszelfs, between 38 and 40 desir/dev; the context value was "hun"). The rest were not legible enough.
SCAN_CONFIRMED = {'743', '28^_', '922'}
def inferred(code):
    if code in SCAN_CONFIRMED: return False
    s = KEY_SOURCE.get(code, '')
    if s.startswith('contextual inference') or s.startswith('context value b19'): return True
    if s.startswith('corrected 30 Sept') and code not in SEPT30_SCAN: return True
    return False

def runs(tsv):
    rows = list(csv.DictReader(open(ROOT / tsv, encoding='utf-8'), delimiter='\t'))
    n, prev, codes = 0, False, {}
    for r in rows:
        f = inferred(r['code']) and r['plaintext'] and not r['plaintext'].startswith('[')
        if f:
            codes[r['code']] = codes.get(r['code'], 0) + 1
            if not prev: n += 1
        prev = f
    return n, sum(codes.values()), codes, len(rows)

prof = json.load(open(ROOT / 'profile.json', encoding='utf-8'))
out = {}
for t in prof['outcome']['texts']:
    m = v.measure_detail('deswart1782', t)
    tsv = 'R1036_tokens.tsv' if t['doc'] == 'R1036' else 'R1040_second_key_tokens.tsv'
    nr, ng, codes, groups = runs(tsv)
    words, holes = m['words'], m['holes'] + m['doubtful']
    cw = words + m['holes']
    strict_holes = holes + nr
    out[t['doc']] = dict(file=m['file'], split=m['split'], groups=groups, cipher_words=cw, v10_holes=holes,
                         inferred_groups=ng, inferred_words=nr, strict_holes=strict_holes,
                         strict_read=cw - strict_holes, strict_share=round(1 - strict_holes / cw, 3))
    print(t['doc'], json.dumps(out[t['doc']]))
    print('   inferred codes used:', ', '.join(f'{c} x{k}' for c, k in sorted(codes.items(), key=lambda x: -x[1])))
tot_w = sum(o['cipher_words'] for o in out.values()); tot_h = sum(o['strict_holes'] for o in out.values())
print('both documents (read parts):', tot_w - tot_h, 'of', tot_w, round(1 - tot_h / tot_w, 3))
