# Le Matin, Petite correspondance, the L. 13 notices of 13 December 1895 and 13 January 1896 (catalogue 9659, 9660)

Status: read (2026-12-14). Key: reversed alphabet (Atbash): a<->z, b<->y, ... m<->n; word division kept. Origin of the key: recovered here from the ciphertext (see How the key was found).

Source: *Le Matin* (Paris), page 4, *Petite correspondance* column, Gallica facsimiles (views f4 fetched from
openapi.bnf.fr IIIF). Images: Source gallica.bnf.fr / BnF (not included here).

| catalogue | date | Gallica | cipher words | sure | probable | unresolved |
|---|---|---|---|---|---|---|
| 9659 | 1895-12-13 | [bpt6k556518s](https://gallica.bnf.fr/ark:/12148/bpt6k556518s) f4 | 18 | 17 | 1 | 0 |
| 9660 | 1896-01-13 | [bpt6k556560g](https://gallica.bnf.fr/ark:/12148/bpt6k556560g) f4 | 19 | 18 | 1 | 0 |

Total: 37 cipher words; 35 sure + 2 probable of 37 cipher words, 0 unresolved; share read 1.0.

## Notices

### 9659, 1895-12-13

As printed: L. 13. [[Elfh]] [[zeva]] [[ov]] [[nvroo]] [[wv]] [[nlm]] [[xlvfi]], [[nlm]] / [[zrnw]] ; [[vg]] [[glfgv]] [[nz]] [[qlrv]] [[vhg]] [[wzmh]] [[elgiv]] [[xsviv]] / [[gvmwi]].

Reading: L. 13. **Vous avez le meill[eur] de mon cœur, mon {aimé} ; et toute ma joie est dans votre chère tendr[esse].**

English: L. 13. You have the best of my heart, my beloved; and all my joy is in your dear tenderness.

### 9660, 1896-01-13

As printed: L. 13. [[qv]] [[mv]] [[hzrh]] [[hr]] [[mlh]] [[wvfc]] [[ervh]] / [[hvilmg]] [[glfq]]. [[hvkzi]] ; [[mzrh]] [[gf]] [[zh]] [[nz]] / [[kofh]] [[rmgrnv]] [[vg]]·[[hlfxrvfhv]] [[gvmwi]].

Reading: L. 13. **Je ne sais si nos deux vies seront touj[ours] sépar[ées] ; {mais} tu as ma plus intime et soucieuse tendr[esse].**

English: L. 13. I do not know whether our two lives will always be kept apart; but you have my most intimate and anxious tenderness.

## Notes

- How the key was found: in the 13 Dec notice the group nlm occurs twice, and the five-letter xlvfi follows the two-letter wv; trying the reversed alphabet on the short groups gave ov = le, wv = de, nlm = mon, Elfh = Vous, and the rest of both notices then read with no change. No plaintext and no existing key was used.
- Abbreviations, not cipher faults: meill (meilleur), touj (toujours), separ (séparées) and tendr (tendresse, in both notices) are cut in the cipher itself, as telegraphic French in this column often is; the cut endings are shown as [restored] letters and the words counted as sure.
- Probable: mzrh gives nais; mais would be nzrh (m for n, the neighbouring letter of the reversed alphabet). zrnw gives aimd; aimé (with é rendered by the plain e = cipher v) would be zrnv; one letter differs (w for v), counted probable.

## Checks

- Two independent transcriptions from the facsimile (this session; a second agent working blind from the same images), compared letter by letter. Doubts: h/b in vhg, c/e in wvfc, i/l in hvilmg and glfq, fi ligature in xlvfi; the dot after the drop cap L on 13 Jan 1896 is the full stop of 'L.'. None changes a reading.
- `python decrypt.py`: the key reproduces every key-output column (no mismatch).
- Witness (lexique_fr without inflected or elided forms): the cipher words under all 26 Caesar shifts give at most 8 % lexicon words, against 65 % for the reversed alphabet.
- Hostile re-read: separate agent, 14 Dec 2026: no transcription or decryption error in 37 words; {aimé} and {mais} (one letter each) accepted; drop-cap 'L.' and target-specific witness asked for, both applied.

## Prior art

Catalogue vetting (Dec 2026) found no reading in DECODE, Cryptiana, Lasry's keys, HistoCrypt or Cryptologia. HistoCrypt 2024 (Müller and co-authors) covers *Le Figaro*, not *Le Matin*. No open PR or issue on these notices (checked 14 Dec 2026).
