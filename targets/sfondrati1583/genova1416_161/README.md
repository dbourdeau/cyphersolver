# genova1416_161: Pedro de Mendoza to Philip II, Genoa, 1 December 1582 (AGS Estado 1416, nos. 160 and 161)

Part of `targets/sfondrati1583` (same key, Cg.12). Only new files are added here; the profile and the other files of the parent folder are untouched, and their update is left to the maintainers.

No. 161 is a duplicate of no. 160 with three paragraphs in cipher. No. 160 has the same paragraphs in ordinary writing, except nine short cipher passages that were struck out, with the words written above them at the time. So the message has a clear copy of its own time: this folder reads no. 161 beside it and uses the pair to test the published key and to give values to code words.

Origen de los datos: Ministerio de Cultura (PARES). No image, crop or strip is in this folder, only transcriptions.

## Document
Archivo General de Simancas, Estado, leg. 1416, no. 160 (PARES 3578849, 4 images) and no. 161 (PARES 6713921, 4 images); sender, addressee and date from PARES and from the letters. Images about 995 x 1425 px, saved from the PARES viewer in Brice Dudout's browser. Cipher of no. 161: 17 lines (image 1), 26 + 2 lines (images 2 and 3), 8 lines (image 3). The last image of each is the address.

## Result
- **Test** (`PROTOCOL.md`, hashed before any copy; `MEASURE.txt`; one run). Reserved part: the middle paragraph, 28 lines, 560 signs against 339 clear words, neither decoded nor compared before the key was frozen. Agreement in letters **0.904**; best of 200 shuffled keys 0.375, margin 0.529. Rule (at least 0.85, and best control + 0.30): met. The key tested is the published one + published letter rules and code words + 21 rows learnt on the other two paragraphs. Published key alone, unchanged: 0.750; with the published rules and code words, nothing from these letters: 0.878.
- **Count** (`COUNT.txt`, `words.tsv`). No. 161, words of the message in cipher: **642 of 655 (98.0 %)** by rule #4889 (a clear copy of the same message counts); 573 sure, 68 probable, 1 restored, 13 not counted. **Strict, with nothing learnt from these letters: 539 of 655 (82.2 %)**. No. 161 also has 11 cipher words that are not in no. 160; with all of them as not read, 642 of 663 (96.8 %).
- No. 160: 53 of the 57 words above its struck cipher (92.9 %), so for that piece "read in part".

## Copies
Cipher: two blind AI copies from strips cut at different heights agree on 1096 of 1207 signs (90.8 %: 91 to 94 % on no. 161, 72 % on the struck passages of no. 160). A third blind reader settled the 84 other places on the image. Clear text of no. 160: two other AI copyists, who did not see no. 161; they differ in about a dozen places (accents apart), and a third settled them or left `[?]`. All final copies were hashed before decoding.

## The two letters compared
Of no. 161's words, three of no. 160 have no sign (*quanto*, *de*, *y*), and five are variants (*sus*, *designios*, *mis*, *precedentes*, *o lo de aqui*). No. 161 adds *ellos*, *que*, *bien*, *le* and "yo usare diligencia en el negocio y". The struck passages of no. 160 give the same words, mostly by the same signs, as no. 161 (61 of 102 as copied; most of the rest are copying doubts under the long stroke), with a homophone in *dice* (16e in one, the letter a + e in the other).

## For the key
`key-additions.tsv` was frozen before the test; `key-after-measure.tsv` was seen after it and has no test. Values are proposals; none is added to `key.tsv`.
- Two places: go *hermano*, hi *hombre*, 28= *cuenta*, 92= *Flandres*, 58=| *duca-* (in *ducado*; 58= is *Duque*).
- One place, given by the clear: vil *resolucion*, be *fuerça*, pim *verdad*, to *ministro*, 37= *designio* (written digssino), nem *turco*, 49= *dios*, 47= *diligencia*, 29= *cuidado*, gil *particular*, cim *Señoria*, lim *tiempo*, bum *seguridad*, ru *marques*, Ji *importancia*, 79= underlined *execucion* (not 79 *carta*), 78= *estado*.
- Syllables: 30 = *gl* (*yglesia*, in both letters; `olivares1585` had proposed it); 35 = *vr* (35+ in *deurian*), which fits the series 32 pl, 33 pr, 34 tr, where the published key has *y*; bare 9 = *c* in *succeder*.
- Already published and confirmed by the clear: rum, 51, ful, 95, xa, hol, yu, 48=, 58=, com, dul, hil, sa, 99=, cel, co, 23=, 62, 79, 53, jim, the stem 60, and the next-letter rule for a, c, e, n, o, r, v, y.
- Several of these signs are open or only proposed in `../genova1582` (hi, 48^=, bum, be^ twice, go, 28=, cim:, lim: nine words). We have not recounted that letter.

## Transcription doubts
- 160 image 1 L02 the number 11; L04 *hermano* (abbreviated, looks like ser^no^) and *Aumena* (no. 161 spells *umena*); 160 image 3 L01 *que* and *dizes* (no. 161 spells *que dice que*) - read: as in the copy, marked [?]; not counted
- the sign before *muy*, 161 image 1 L08 (copied {e or 2e): *nouedad* in no. 160; the only word counted as restored
- 161 image 2 L06, L08, L17: a sign copied as 4 stands for p (*pudieran*, *pues*, *passiones*); probably the letter q, p by the next-letter rule; the copy was not changed

## Remaining gaps
- the 13 words not counted: 5 doubtful in the copy of no. 160, 5 variants, 3 without a sign (`exceptions.tsv`)

## Limits
- Copyists, third readers and translator are all Claude models. No person has checked the copies, the count or the translation.
- Deviations: most copyists did only a partial second look, not the full second pass asked for; the copyists of the struck passages could see traces of the words above; the third reader of those passages had seen no. 161, and says so for the last two places of c9; the words not matching the clear were classed by hand by the author of the protocol (`exceptions.tsv`), who had opened both letters at reading size beforehand, as the protocol says; a decoder quirk kept from the earlier letters gives 5 with a dot below as *jo* and not *im* (one place, *Imperial*), left as it was in the test.
- The protocol calls "probable" a difference of one sign; a few of the 68 have two (for instance *passiones*).
- Hashes were made on one machine, with no outside time stamp.
- Not consulted: DECODE, CODOIN, Devos (1950). No claim is made about earlier editions. In this repository nos. 160 and 161 were only in the PARES sweep lists.
- Persons (Guise, his brother, La Valette, the Marquis of Finale, Assan Aga) are named as in the letter; no identification was checked elsewhere.

## Sources and credits
tttzqw (the Cg.12 key, `targets/sfondrati1583`); Satoshi Tomokiyo (next-letter rule, Cryptiana); coforfe (#5498) and CraigVG (#5493) for code words; `genova1418`, `sfondrato1582`, `olivares1585` and `genova1582` in this repository. Work by Brice Dudout with Claude agents, 31 December 2026.

## Files and SHA-256
`words.tsv`: every word with its signs, what the key gives without (K1) and with (K3) these letters. `copies/`: b1 to b4 = no. 161, c = the nine struck passages of no. 160. `clear/`: no. 160, images 1 to 3. The protocol, the copies and `key-additions.tsv` have the hashes they had when frozen.

```
8e20114e456128ca6e96b5662a712a3c766c907c7fb8d520a6fe7faa508c19d8  COUNT.txt
7da0e22c476007dcae5cac1c152ea78f141ae4586b021634bdf668793b8a2549  MEASURE.txt
5940a0ae6c8eb16c9861bcad5ccca4aa716b86442fcf46c10e4cda1fdd4906e0  PROTOCOL.md
b6cb22fe9d469ee24db592fdf4cbb5a2a29e3f89982b32729fcc901dbe0e9fbe  clear/1.txt
3b8d80407c7f0fe81145c2c44da27714580878ae9b8084f936455b8334ce134f  clear/2.txt
ee0c8e706183ba970ce36cb67d4f139bc67d5f120ea4af138ebd871ef08b9d50  clear/3.txt
e1bf45c3ce1101bcc75945b1a23742b3d0615e586772c898484723ac70de4eff  copies/b1.txt
952ae69ef96d889271a983350a3972f4831db0e051651b93e4ccb91f49fad581  copies/b2.txt
d174b5a9cb608e91100663ecfff375242316aff25dc7f9258b5263f9151a0303  copies/b3.txt
275c7a6fa1987b097280f48356ee44c67f1a77b52603600259bf4ec874c902a5  copies/b4.txt
f7f25bfb245d57116b91f425fff6a5d71d992449f7e7df57b68f82a5b2861114  copies/c.txt
d3bc3428e0a6f2a8d2861d7587e8a43d5e26528bad5636fea73e9764f1804b1d  exceptions.tsv
1ed1e6c351bd229edb0114b76d57d45b5956a694695d02488ee6f2c029c8407b  key-additions.tsv
a0580fa9da795789285a8999d51938616277cea4da58fbc9145710db00d1d91e  key-after-measure.tsv
64c9bcf089c7b5759ec728588d4eda1a8e95efa6d9757ac7e718533132ad0322  key-published-codes.tsv
08976b59f0367a913548a7dbda05aacb8ab5bb80bdea6bf4170dd313d85b59ce  reading.md
2e6d374be1fed127799fe46cf1e0fde7d48506aba8f160f86c2d9c48a38aad60  translation.md
db0498f6d7b53bc89c5e0640f081b08fef93ce5c1ac30a4423ec538f10c5ff79  words.tsv
```
