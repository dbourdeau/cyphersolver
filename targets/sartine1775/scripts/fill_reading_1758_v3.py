"""The 1758 reading with key_v3 (key/values_after_1762.tsv): exact substitutions on reading_1758.md, each listed and
asserted to occur once. Usage, from targets/sartine1775:
python3 -I scripts/fill_reading_1758_v3.py reading_1758.md reading_1758_v3.md"""
import sys
src, out = sys.argv[1:3]
SUBS = [  # (old, new, why)
    ("Decoded with `key/key_v2.tsv` (the merged key plus the values added after the 1758 test, `key/values_after_1758.tsv`);\n"
     "decode in `decryption/decode_1758_by_line.txt`.",
     "Decoded with `key/key_v3.tsv` (the merged key plus the values added after the 1758 test, `key/values_after_1758.tsv`,\n"
     "and the values from Choiseul's 1762 cipher and its period decipherment, `key/values_after_1762.tsv`); decode in\n"
     "`decryption/decode_1758_by_line_v3.txt`. Version of 12 Dec 2026 (v3); the v2 reading is `reading_1758.md`.", "header"),
    ("| f75r.10 | le [373][91]rd et les mo[?]f[s] (?) | the ... and the motives (?) |",
     "| f75r.10 | le hasard (p) et les mo[?]f[s] (?) | the hazard and the motives (?) |", "373 = ha (1762), 91 = sa (probable)"),
    ("| f75v.9 | plus lo[?] et vous faire [?] mérite (p) |", "| f75v.9 | plus lo[?] et vous faire [?] mérite |",
     "232 = mer, now witnessed (1762 méritoit)"),
    ("| f75v.12 | n[?] it [?] et [?] [?] [?] [119] [?] | (faded) |",
     "| f75v.12 | n[?] it [?] et [?] [?] [?] crainte [?] | (faded) ... fear ... |", "119 = crainte"),
    ("| f75v.17 | [?]t trop (p) embarrassant et risqueux |", "| f75v.17 | [?]t trop embarrassant et risqueux |",
     "599 = trop, now sure (1762 trop gro-ssière)"),
    ("| f75v.7 | cas [?] su[r] me de ce [?] [?] |", "| f75v.7 | cas [?] u (?) me de ce [?] [?] |",
     "567 = u, not su: the group gives u alone; the v2 su[r] goes; still doubtful"),
    ("| f76r.4 | [635] au Dey pour en [543]ire avec lui; | ... to the Dey, to ... it with him; |",
     "| f76r.4 | [635] au Dey pour en convenir avec lui; | ... to the Dey, to agree on it with him; |", "543 = conven"),
    ("| f76r.10 | [?] [?] [?] ne [345]se pas que | ... does not think (?) that |",
     "| f76r.10 | [?] [?] [?] ne pense pas que | ... do(es) not think that |", "345 = pen, with the figure 4 as in 1762"),
    ("| f77v.7 | semblable; que je suis bien encore. Vous | similar; that I am still well [disposed?]. I |",
     "| f77v.7 | semblable; que je veux bien encore vous | similar; that I am still willing to |",
     "567 = u: je u-eux = je veux (u for v)"),
    ("| f77v.8 | autoriser à [437]r de celle- | [can] authorise you to use (?) this one |",
     "| f77v.8 | autoriser à [437]r de celle- | authorise you to [use?] this one |", "follows f77v.7"),
    ("| f77v.10 | [159] pressé pour ne pouv[oir] absolument | ... pressed, so as not to be able absolutely |",
     "| f77v.10 | assez pressé pour ne pouv[oir] absolument | pressed enough not to be able absolutely |", "159 = assez"),
    ("| f78r.4 | votre part, qu'à [un] su[r] point, afin que vous ne pour- | your side, only to a certain point, so that you cannot |",
     "| f78r.4 | votre part, qu'au point afin que vous ne pour- | your side, only up to the point that you cannot |",
     "567 = u: qu'a-u point"),
    ("| f77r.5 | [?] que pour les articles précédens. |", "| f77r.5 | [?] que pour les articles précédens. (p) |",
     "591 = ons is graded probable; v2 left this word unmarked"),
    ("| f91r.2 | serai (p) bien aise de [565] | shall be very glad to [know?] |",
     "| f91r.2 | serois bien aise de [565] | should be very glad to [know?] |", "530 = ois (1762 j'étois)"),
    ("| f91r.3 | l'impression (?) que peut avoir faite |", "| f91r.3 | l'impression que peut avoir faite |",
     "387 = im (1762)"),
    ("*Signed Massiac.* \"l'impression\" reads with 387 = peu where the 1775 letters give 387 = peu three times; here the\n"
     "text wants \"im\" (see NOTES).",
     "*Signed Massiac.* \"l'impression\" reads with 387 = im, the value the 1762 period decipherment gives twice (impunément,\n"
     "imaginera); v2 had 387 = peu and recorded the conflict here.", "387 = im"),
]
t = open(src, encoding='utf-8').read()
for a, b, _ in SUBS:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.replace('# The 1758 cipher runs (22PO/A/4), line by line: French reading and English',
              '# The 1758 cipher runs (22PO/A/4), line by line: French reading and English (v3, key_v3)', 1)
open(out, 'w', encoding='utf-8', newline='\n').write(t)
print('substitutions done:', len(SUBS), file=sys.stderr)
