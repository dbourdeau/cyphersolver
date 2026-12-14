"""Fill groups of reading_fr.md that the values added after the 1758 test now read (exact substitutions, each listed),
then mark with (p) the words resting on probable values. Usage:
python3 -I fill_reading.py reading_fr.md validation.tsv values_after_1758.tsv out_reading.md out_validation.tsv"""
import sys, re, subprocess
src, val, new, outr, outv = sys.argv[1:6]
SUBS = [  # (old, new, group) -- every occurrence must be found exactly the stated number of times
    ("soupçon[424]", "soupçonner", 1),
    ("être [385]\nréservé", "être très\nréservé", 1),
    ("a en [416]e", "a en vue", 2),
    ("contre aux [416]es", "contre aux vues", 1),
    ("[385][308]ble", "très considérable", 1),
    ("forts de [20] à borner", "forts de manière à borner", 1),
    ("f[627]tes (flûtes?)", "flûtes", 1),
    ("peu pré[416]s", "peu prévus", 1),
    ("déta[293]", "détacher", 1),
    ("j'ai [627] vous procurer", "j'ai voulu (?) vous procurer", 1),
    ("D'une [20] ou d'autres", "D'une manière ou d'autres", 1),
    ("avec [28] Barbaresques", "avec les Barbaresques", 1),
    ("si la [134] venoit", "si la proposition venoit", 1),
    ("refus[599] décidé", "refus trop décidé", 1),
    ("des [416]es des Espagnols", "des vues des Espagnols", 1),
    ("pour songer (?) à mettre", "pour chercher à mettre", 1),
    ("ne devons songer qu'à", "ne devons chercher qu'à", 1),
    (' (the group read 361 = le could be 341 = s: "Caste…n"; see NOTES)', ' (?)', 1),
    ("Word-divided from the decode in `decryption/decode_by_line.txt` (key `key/key.tsv`, all sources",
     "Word-divided from the decode in `decryption/decode_by_line_v2.txt` (key `key/key_v2.tsv`, all sources", 1),
    ("in the settled transcription.\n",
     "in the settled transcription.\n"
     "- `(p)` after a word = the word rests on a value graded probable (`key/key_v2.tsv`); it counts as a hole.\n"
     '- Paragraph 6, "Ca{le}te[442]n (?)": the group read 361 = le could be 341 = s ("Caste…n"); see NOTES.\n'
     "- Version of 10 Dec 2026: groups read with the values added after the 1758 held-out test are filled in\n"
     "  (`key/values_after_1758.tsv`; listed in `scripts/fill_reading.py`), and the two \"songer\" restorations of\n"
     "  293 293 are replaced by \"chercher\" (293 = cher).\n", 1),
]
t = open(src, encoding='utf-8').read()
for a, b, n in SUBS:
    c = t.count(a)
    assert c == n, (a, c)
    t = t.replace(a, b)
open(outr, 'w', encoding='utf-8').write(t)
newv = {}
for l in open(new, encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    g, v = l.split('\t')[:2]; newv[g] = v
out = []
for l in open(val, encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        out.append(l.replace('key/key.tsv', 'key/key_v2.tsv')); continue
    g, v = l.rstrip('\n').split('\t')[:2]
    if v == '?' and g in newv: v = newv[g]
    out.append(f'{g}\t{v}\n')
open(outv, 'w', encoding='utf-8').writelines(out)
print('substitutions done:', len(SUBS))
