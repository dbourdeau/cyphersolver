"""The 26 June 1775 reading with key_v3 (values from Choiseul's 1762 cipher and its period decipherment,
evidence/choiseul1762/; key/values_after_1762.tsv). Exact substitutions on reading_fr_v2.md, each listed and each
asserted to occur the stated number of times; then the validation file (one row per cipher token) is rebuilt with the
key_v3 values. The '(p)' marks of v2 are removed here; scripts/count_words.py --mark puts them back for the groups
graded probable in key_v3 (scripts/run_1762.sh).
Most substitutions are Craig Vander Galien's (evidence/choiseul1762/edits.tsv, PR #1889); the ones marked 'v3' differ
from his or are new, for the reason given.
Usage, from targets/sartine1775:
python3 -I scripts/fill_reading_v3.py reading_fr_v2.md validation_v2.tsv key/key_v2.tsv key/key_v3.tsv out_reading.md out_validation.tsv"""
import sys
src, val, k2, k3, outr, outv = sys.argv[1:7]
SUBS = [  # (old, new, count, note)
    ("[677] [521]e", "[677] [bli]e", 1, "521 = bli; the group before is unread"),
    ("[522] même", "moy même", 1, "522 = moy"),
    ("[304]s [119] qu'il", "[304]s craint{e} qu'il", 1, "119 = crainte, with a stroke under it; ending doubtful"),
    ("princip[482]\nfi{ci}ers", "princip[…]\nofficier", 1, "482 551 264 122 = officier as in 1762; no final s"),
    ("[672]ement", "secrètement", 1, "672 = secret"),
    ("son [672],", "son secret,", 1, "672 = secret"),
    ("[497] de vous", "impossible de vous", 1, "497 = impossible"),
    ("pénétra[403]", "pénétrable", 1, "403 = ble"),
    ("[482]fifroer (?)", "officier", 1, "482 551 264 122 = officier, the 1762 period text for the same four groups"),
    ("[655] Sans", "Ainsi, sans", 1, "655 = ainsi"),
    ("de [119] de les [160]e (?) par", "de crainte de les voir éventés par", 1,
     "v3: 119 crainte, 160 voir, 125 = vent (not veng): e-vent-és is complete"),
    ("[543]ves", "convenves (?)", 1, "543 = conven; the ending ve-s is left as written"),
    ("s'a[500]roit", "s'agiroit", 1, "500 = gi"),
    ("[373] [91]r d'eux", "hasardeux", 1, "v3: 373 = ha (1762), 91 = sa (probable, ours): ha-sa-r-d-eux, one word"),
    ("éta[521]ssement", "établissement", 1, "521 = bli"),
    ("plausible [403]", "plausible", 1, "v3: pla-u-si-ble with 567 = u and 403 = ble; the old [403] counted the ending twice"),
    ("On suppose [496]", "On suppose ici", 1, "496 = ici"),
    ("naître [159]", "naître assez", 1, "159 = assez"),
    ("af[642]ts", "affûts", 1, "642 = fu"),
    ("l[358]isiers (?)", "l·nuisiers (?)", 1, "358 = nu; the first group gives l, not me-"),
    ("[358]merotes (?)", "numérotés (?)", 1, "358 = nu; nu-me-ro-tes-es, doubt kept"),
    ("vous a[522]", "vous à moy", 1, "522 = moy"),
    ("un [319] grand", "un aussi grand", 1, "319 = aussi"),
    ("recon[358]", "reconnu", 1, "358 = nu"),
    ("une [119] déplacée", "une crainte déplacée", 1, "119 = crainte"),
    ("liaisons [672]es", "liaisons secrètes", 1, "672 = secret"),
    ("[655] M. Vous", "Ainsi, M. Vous", 1, "655 = ainsi"),
    ("[655] M.,", "Ainsi, M.,", 1, "655 = ainsi"),
    ("éta[521]s.", "établis.", 1, "521 = bli"),
    ("ordres [37]s", "ordres particulier{e}s", 1, "37 = particuliere, a stroke under the group; ending open"),
    ("em[ployée] (?) [345] le", "employée pen[dant] le", 1,
     "v3: 645 9 9 = employ-e-e; 345 = pen (written with a figure 4 in 1762 and 1758; here without one); dant supplied"),
    ("peu pénétrable", "impénétrable", 1, "387 = im"),
    ("peu prudent", "imprudent", 1, "387 = im"),
    ("peu prévus", "imprévus", 1, "387 = im"),
    # header
    ("Word-divided from the decode in `decryption/decode_by_line_v2.txt` (key `key/key_v2.tsv`",
     "Word-divided from the decode in `decryption/decode_by_line_v3.txt` (key `key/key_v3.tsv`", 1, "header"),
    ("rests on a value graded probable (`key/key_v2.tsv`)", "rests on a value graded probable (`key/key_v3.tsv`)", 1, "header"),
    ("  293 293 are replaced by \"chercher\" (293 = cher).\n",
     "  293 293 are replaced by \"chercher\" (293 = cher).\n"
     "- Version of 12 Dec 2026 (v3): groups read with the values of Choiseul's 1762 cipher and its period decipherment\n"
     "  (`key/values_after_1762.tsv`, `evidence/choiseul1762/`; listed in `scripts/fill_reading_v3.py`): 387 = im\n"
     "  (impénétrable, imprudent, imprévus), 125 = vent, 567 = u, and 29 values new to the key.\n", 1, "header"),
]
t = open(src, encoding='utf-8').read().replace(' (p)', '')
for a, b, n, _ in SUBS:
    c = t.count(a)
    assert c == n, (a, c)
    t = t.replace(a, b)
open(outr, 'w', encoding='utf-8', newline='\n').write(t)

def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        f = l.rstrip('\n').split('\t'); d[f[0]] = f[1]
    return d
v2, v3 = load(k2), load(k3)
out = []
for l in open(val, encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        out.append(l.replace('key/key_v2.tsv', 'key/key_v3.tsv')); continue
    g, v = l.rstrip('\n').split('\t')[:2]
    if g in v3 and (v == '?' or v == v2.get(g)) and v3[g] != v:
        v = v3[g]          # tokens shortened by a mark ([x]) or nulls keep their row
    out.append(f'{g}\t{v}\n')
open(outv, 'w', encoding='utf-8', newline='\n').writelines(out)
print('substitutions done:', len(SUBS), file=sys.stderr)
