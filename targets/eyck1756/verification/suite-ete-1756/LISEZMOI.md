# Letters of the summer of 1756: protocol, copies, measure

Same method as the parent folder. Hashes are local: nobody outside can check the order of events from them.
Order: GEL-A protocol and key, before the images were opened in full size; GEL-B copies, before the measure; GEL-C the faster program; GEL-D result, before the clear text was shared out. `MESURE-S1-k2.txt` is the result that counts.
In the GEL files, `../outils/` is the folder of programs: `mesure2.py` stands in `../outils/` here too, `mesure2c.py` and `pose.c` in `outils/`. The names `copies/`, `mesure/` are those of this folder; `travail/PE1`, `PE2` and `RE` were the folders of the three agents, whose instructions are `../consignes/decoupe-commun.md` followed by `decoupe-B.md`, and `consignes/lecture-ete.md`.
`mesure/E-*.txt` are the copies with the three upside-down lines of image 226 named alike (12 to 14). `mesure/cle-finale.tsv` is the key after sharing out, the source of `key.tsv`.
To replay: `cc -O2 -shared -o pose.dylib outils/pose.c`, then `POSE=./pose.dylib python3 outils/mesure2c.py mesure/cle-publiee-mesure.tsv mesure/E-n1.txt mesure/E-n2.txt mesure/E-k2.txt mesure/toutes.txt`, with `commun.py` of `../outils/` beside it.
The hash of `AMENDEMENT-2.md` in GEL-B is that of its first paragraph only; the second, on the faster program, came later, still before any score, and GEL-C has the hash of the whole.
