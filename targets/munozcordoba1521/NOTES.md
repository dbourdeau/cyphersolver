# munozcordoba1521: Pedro Muñoz de Córdoba to the Duke of Arcos, April 1521, with a letter from Burgos in the same key

Status: **read**
Key state: recovered
Method: key recovered based on adjacent plaintext.

Catalogue: 7099 (D.133) and 7100 (D.164). D.131, with one cipher line that the recipient explained himself, belongs to them. The new reading has file names with `_ortega`; the transcription, key, reading, tests and registered plans of December 2026 by Brice Dudout keep their names and places (`ciphertext.txt`, `key.tsv`, `reading.md`, `measurement/`, `scripts/`).

- D.133, Pedro Muñoz de Córdoba, April 1521, AHNOB, OSUNA,C.1635,D.133 (PARES 5608534, images 16-18): 268 of 277 cipher words, read
- D.164, a letter from Burgos in another hand, AHNOB, OSUNA,C.1635,D.164 (PARES 5612014, image 7): 21 of 22 cipher words, read

289 of 299 cipher words (96.7%), 1170 signs. A word with a supplied, corrected or doubtful letter is a hole.

## The key

`key_ortega.tsv`, 22 signs (two for r). The older list had one name for signs that differ: its q was m, g and h, its b1 was n and l, its 7 was s and q. That is why the older key stayed in part.

## D.131

AHNOB, OSUNA,C.1635,D.131 (PARES 5608534, image 6). One line, "dixome q por q tenia v.s. ay a esos cavalleros", in the words of the recipient. It is the source of the key and is not counted.

## Dates and names

The date line of D.133 seems to say 9 April ("nueve de abril"), but the letter speaks twice of the 15th; not settled. The signature of D.164 looks like "Velasco de Temiño", not verified. The place Tordesillas is the contributor's.

## Checked in the review (31 December 2026)

The table was applied to the new copy: the letters are the contributor's in all four pages. Seven words of D.133 have a sign that he marks as doubtful, and two have a letter that does not fit (*lo dexasen* for *no*, *le guerra* for *la*); in D.164 *sa quexado* stands for *se*. `python decode.py` applies `key_ortega.tsv` to `transcription_ortega.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the PARES images, the test with shuffled tables, and Danvila's edition. No person has checked the signs or the reading.

## Transcription doubts

- *lo dexasen entrar* (image 18, line 3) - read: [n]o; checked: image (contributor), decode, transcription (Brice Dudout has "no"); evidence: n and l differ by one bar
- *ge podido*, *almirante*, *gracias*, *pa*, *camarero*, *mi*, *sobre* - read: as given, holes; checked: image (contributor), decode

## Remaining gaps

- ten words with a doubtful or a wrong letter - blocker: illegible; small signs crossed by long strokes
- date line of D.133 and signature of D.164 - blocker: workable; a second look at the images

## Escalation

- [x] siblings: D.131 and D.164; views 1 to 22 of D.165-193 looked through in December 2026
- [x] clear-pages: the gloss on D.131
- [n/a] known-keys: the key is complete
- [ ] print: Danvila, Memorial Histórico Español 35-40, not searched
- [x] key-rebuild: 22 signs
- [x] retry: every sign was put through the key again in the review

## Credit

Carlos Ortega (coforfe), with an AI agent: new transcription, full key, reading and translation. Issue [#5737](https://github.com/dbourdeau/cyphersolver/issues/5737).

## Earlier record

The notes of 10 December 2026 on the first key, kept as written. "Decoded, not read" and "not validated" there refer to that key.

Status then: in progress (10 Dec 2026, round 33): decoded, not read; key NOT validated. Nothing here claims a decipherment.

Contributed by Brice Dudout (GitHub @bdudout), PR #1687, 10 Dec 2026; the work was done by AI agents (Claude Opus 5.5, Claude Sonnet 5.5) run by him.

### Documents
- AHNOB OSUNA,C.1635,D.133 (PARES 5608534, images 16-18; dateline and signature "P° Muñoz de Córdoba" on image 19, "… de abril de 1521"): about 25 cipher lines.
- OSUNA,C.1635,D.131 (same PARES unit, image 06): one cipher line whose first half is glossed between the lines by the recipient ("dixome q̃ por q̃ temia v.s. y a esos cavalleros"). This gloss was the crib.
- OSUNA,C.1635,D.164 (PARES 5612014, image 07; catalogue 7100): two lines of short cipher groups in the same sign set, inside plain text; not read (signs outside the key). Image 08 repeats the signs of image 07 and has no cipher of its own.
- No image is included (PARES images, private study copies).

### System
Simple substitution of letters with homophones and ambiguous values, word division kept. 29 distinct codes counting the X variants (about 25 regular signs) made of vertical strokes (struck once, twice or not: + ‡ tt ttt ii), disguised letters (f, S, o, I struck, q, 3, 6, b-forms), a looped 8 (two variants) and a barred circle ø. Inventory frozen before transcription (MC1-1012), amended once for ø (RB-1012, timestamped).

### Method
1. Shape inventory, then shape plates for Brice Dudout (MC1, MC2, MC3: 12-19 questions each, images of single signs, two controls per plate, all controls passed). **Brice Dudout's answers on MC2 (an "other shape" answer on the p of *por*) led to the barred circle ø, then confirmed on MC3: ø = p, distinct from the plain circle o = t.** A blind model re-read of 50 round signs (no key, no words) agreed: barred 16/17 where p is expected, plain 22/22 where t is expected.
2. Two independent blind transcriptions (T1, T2, Claude Opus), sign agreement 0.77-0.93 per image; T1 arbitrated by the plates into V3 (ciphertext.txt).
3. Key from the crib on the D.131 gloss (dixome, temia, por, esos), then frequencies and context (key.tsv, with the origin of each value).

### Tests (records in measurement/, RFC 3161 DigiCert timestamps)
- **MC1 (pre-registered, the only held-out test): FAIL.** Held-out lines D.133 image 17 y>=880, sealed before reading. T1: S = 0.522 against a best control of 0.304; T2: S = 0.607 against 0.393 (200 permuted-value controls, median 0.04). Bar: S >= 0.85 and >= best control + 0.30. Above all 200 permuted controls, but not a validation. That portion is burned.
- Key V2 then V3 frozen (PREREG-V2-1012, AVENANT-AV3-1012) with a period lexicon (Castilian 1496-1525 outside Osuna: Danvila MHE 36, Gayangos 1875, our readings of 1520-22) and split words allowed at group edges. **On the training text only, V3 scores 0.841 (best control 0.516): this is a calibration, not a validation.**
- No new held-out portion: the 22 first views of OSUNA,C.1635,D.165-193 (PARES 5612340) were screened under sealed rules; the only cipher (view 34039926) does not show the inventory's shapes even at full resolution (AVENANT-AV4, QUALIF-V15-PLEIN) and was set aside. Views 23-66 remain to be harvested.
- Reproduce: `cd scripts; python3 measure.py ../measurement/mc1_heldout/T1_RESERVE.txt ../measurement/mc1_heldout/T2_RESERVE.txt` (MC1) and `KEYF=KEY-V3-GELEE-1012.tsv COUPE=1 python3 measure_v3.py ../ciphertext.txt` (calibration); `python3 dec_v3.py ../ciphertext.txt` gives decryption.txt.

### Reading
reading.md: 263 words, 169 sure (64.3%), 14 probable, 5 restored, 75 unresolved; 9 of 40 lines without a hole. Readable stretches: "y la venida del condestable tengo por dudosa", "otro dixo que esperavan su venida", "dezir que no dexasen entrar al {cardenal}", "estavan apercebidos para yr ‹…› Torre Lobaton", "don Iuan de {Figueroa} esta en {Palenc[i]a}"; in the burned held-out lines, "cada dia vienen aqui correos de la duquesa". Context fits the Comunidades of spring 1521 (Torrelobatón was taken by the comuneros in late February 1521), but this is consistency, not proof; {cardenal} is a conjecture from context.

### Files in French
The records in measurement/ are in French and kept byte-identical for their RFC 3161 timestamps; paths in them (and in MESURE-MC1-1012.out) refer to the project's original layout. Sign names keep their French labels because the scripts read them: [clair] = plain text; X(ovale haut barre) = high oval with a bar; X(grand S fleuronne) = large flourished S (paragraph mark?); X(p a longue haste) = p with a long stem; X(p barre) = barred p; X(o enroule) = curled o; X(a ouvert) = open a; X(4) = 4-like sign. The lexicon is shipped built (scripts/lexique-v3/lexique_corpus_1500_1530.txt); its source texts are not in the repository (build_corpus.py documents them).

### Open problems
- The value of q (t, or g?): "te podido aver" where "he podido" is expected; repeated "te".
- 6 6 in *condestable* (b b where b l is expected); several X signs (grand S, curled o, 4-like sign, open a) without value.
- A new held-out portion of at least 250 signs from the same hand (rest of D.165-193, or other Arcos bundles of 1520-21), sealed, two blind transcriptions, one measurement.
- An independent human transcription of the cipher lines.

Credits: Brice Dudout (shape plates MC1-MC3, the barred circle ø = p, rules of the protocol). AI agents (Claude Opus 5.5, Claude Sonnet 5.5) transcribed, measured and wrote this up. The recipient's gloss of 1521 on D.131 gave the crib.

### Maintainer review (round 33, 10 Dec 2026)
- Files read: NOTES, profile, key.tsv, reading.md, translation.md, the MC1 records. `scripts/measure.py` re-run on the two
  shipped held-out transcriptions: T1 S = 0.522 (best control 0.304), T2 S = 0.607 (0.393), FAIL, as recorded.
- reading.md recounted: 40 lines, 263 words, 75 unresolved, about 15 probable and 5 restored, the rest sure (169-172
  depending on how abbreviations such as q[ue] are classed). The sure words are on the text the key was built from
  (the crib line D.131 and D.133 images 16-18), except the burned held-out lines; so the 64% is not evidence for the key.
- The key is fitted to the text it is scored on (V3 0.841 on its own training text); the only held-out test failed, though
  well above every control. Outcome: not read; the key method (from the recipient's interlinear gloss, adjacent
  plaintext) is kept, with key "partial".
- Not checked here: the transcription against the PARES images, the RFC 3161 tokens, the lexicon build.
- Prior art: catalogue 7099 vetting of 8 Dec 2026 (no edition, DECODE, Tomokiyo or Lasry hit); no earlier target.

### Remaining gaps
- Validation of the key - blocker: workable; views 23-66 of OSUNA,C.1635,D.165-193 and other Arcos bundles of 1520-21 not yet screened for a new held-out portion of this hand.
- Value of q (t or g), "6 6" in *condestable*, the X signs (grand S, curled o, 4-like sign, open a) - blocker: workable; more text of the hand.
- Independent transcription - blocker: workable; the PARES images are online; only one model transcription, arbitrated by shape plates.
- D.164 (catalogue 7100), two lines in the same sign set - blocker: workable; signs outside the key.
- 75 unresolved and 20 probable or restored words of reading.md - blocker: workable; depend on the three gaps above.

### Escalation
- [x] siblings: D.131 (crib line) and D.164 (catalogue 7100) found with the same sign set; D.165-193 views 1-22 screened.
- [x] clear pages: the recipient's interlinear gloss on D.131 used as the crib.
- [ ] known-keys: no key of Muñoz de Córdoba or of the Arcos correspondence of 1520-21 searched for in DECODE, the Osuna fonds or print.
- [ ] print: no edition of the Arcos correspondence of the Comunidades (Danvila, MHE 35-40) checked for this letter.
- [ ] retry: a new held-out portion of 250+ signs, sealed, two blind transcriptions, one measurement.

### Transcription doubts
- ø vs o (barred and plain circle; D.133 throughout) - read: ø = p, o = t; checked: image (contributor's shape plates MC2/MC3 answered by Brice Dudout), decode, transcription (blind model re-read of 50 round signs: 16/17 and 22/22).
- small signs crossed by long strokes (+, ‡, tt, ttt, ii; D.133 images 16-18) - read: as in ciphertext.txt (V3); checked: transcription (two blind model transcriptions, sign agreement 0.77-0.93 per image), shape plates; not compared with the images here.
- X signs (grand S, curled o, 4-like sign, open a; D.133, D.164) - read: no value; checked: image (contributor), transcription.
