# munozcordoba1521 — Pedro Muñoz de Córdoba to the Duke of Arcos, 1521 (catalogue 7099; 7100 same sign set)

**Status: decoded, read in part by hand, key NOT validated.** Nothing here claims a decipherment.

## Documents
- AHNOB OSUNA,C.1635,D.133 (PARES 5608534, images 16-18; dateline and signature "P° Muñoz de Córdoba" on image 19, "… de abril de 1521"): about 25 cipher lines.
- OSUNA,C.1635,D.131 (same PARES unit, image 06): one cipher line whose first half is glossed between the lines by the recipient ("dixome q̃ por q̃ temia v.s. y a esos cavalleros"). This gloss was the crib.
- OSUNA,C.1635,D.164 (PARES 5612014, image 07; catalogue 7100): two lines of short cipher groups in the same sign set, inside plain text; not read (signs outside the key). Image 08 repeats the signs of image 07 and has no cipher of its own.
- No image is included (PARES images, private study copies).

## System
Simple substitution of letters with homophones and ambiguous values, word division kept. 29 distinct codes counting the X variants (about 25 regular signs) made of vertical strokes (struck once, twice or not: + ‡ tt ttt ii), disguised letters (f, S, o, I struck, q, 3, 6, b-forms), a looped 8 (two variants) and a barred circle ø. Inventory frozen before transcription (MC1-1012), amended once for ø (RB-1012, timestamped).

## Method
1. Shape inventory, then shape plates for Brice Dudout (MC1, MC2, MC3: 12-19 questions each, images of single signs, two controls per plate, all controls passed). **Brice Dudout's answers on MC2 (an "other shape" answer on the p of *por*) led to the barred circle ø, then confirmed on MC3: ø = p, distinct from the plain circle o = t.** A blind model re-read of 50 round signs (no key, no words) agreed: barred 16/17 where p is expected, plain 22/22 where t is expected.
2. Two independent blind transcriptions (T1, T2, Claude Opus), sign agreement 0.77-0.93 per image; T1 arbitrated by the plates into V3 (ciphertext.txt).
3. Key from the crib on the D.131 gloss (dixome, temia, por, esos), then frequencies and context (key.tsv, with the origin of each value).

## Tests (records in measurement/, RFC 3161 DigiCert timestamps)
- **MC1 (pre-registered, the only held-out test): FAIL.** Held-out lines D.133 image 17 y>=880, sealed before reading. T1: S = 0.522 against a best control of 0.304; T2: S = 0.607 against 0.393 (200 permuted-value controls, median 0.04). Bar: S >= 0.85 and >= best control + 0.30. Above all 200 permuted controls, but not a validation. That portion is burned.
- Key V2 then V3 frozen (PREREG-V2-1012, AVENANT-AV3-1012) with a period lexicon (Castilian 1496-1525 outside Osuna: Danvila MHE 36, Gayangos 1875, our readings of 1520-22) and split words allowed at group edges. **On the training text only, V3 scores 0.841 (best control 0.516): this is a calibration, not a validation.**
- No new held-out portion: the 22 first views of OSUNA,C.1635,D.165-193 (PARES 5612340) were screened under sealed rules; the only cipher (view 34039926) does not show the inventory's shapes even at full resolution (AVENANT-AV4, QUALIF-V15-PLEIN) and was set aside. Views 23-66 remain to be harvested.
- Reproduce: `cd scripts; python3 measure.py ../measurement/mc1_heldout/T1_RESERVE.txt ../measurement/mc1_heldout/T2_RESERVE.txt` (MC1) and `KEYF=KEY-V3-GELEE-1012.tsv COUPE=1 python3 measure_v3.py ../ciphertext.txt` (calibration); `python3 dec_v3.py ../ciphertext.txt` gives decryption.txt.

## Reading
reading.md: 263 words, 169 sure (64.3%), 14 probable, 5 restored, 75 unresolved; 9 of 40 lines without a hole. Readable stretches: "y la venida del condestable tengo por dudosa", "otro dixo que esperavan su venida", "dezir que no dexasen entrar al {cardenal}", "estavan apercebidos para yr ‹…› Torre Lobaton", "don Iuan de {Figueroa} esta en {Palenc[i]a}"; in the burned held-out lines, "cada dia vienen aqui correos de la duquesa". Context fits the Comunidades of spring 1521 (Torrelobatón was taken by the comuneros in late February 1521), but this is consistency, not proof; {cardenal} is a conjecture from context.

## Files in French
The records in measurement/ are in French and kept byte-identical for their RFC 3161 timestamps; paths in them (and in MESURE-MC1-1012.out) refer to the project's original layout. Sign names keep their French labels because the scripts read them: [clair] = plain text; X(ovale haut barre) = high oval with a bar; X(grand S fleuronne) = large flourished S (paragraph mark?); X(p a longue haste) = p with a long stem; X(p barre) = barred p; X(o enroule) = curled o; X(a ouvert) = open a; X(4) = 4-like sign. The lexicon is shipped built (scripts/lexique-v3/lexique_corpus_1500_1530.txt); its source texts are not in the repository (build_corpus.py documents them).

## Open problems
- The value of q (t, or g?): "te podido aver" where "he podido" is expected; repeated "te".
- 6 6 in *condestable* (b b where b l is expected); several X signs (grand S, curled o, 4-like sign, open a) without value.
- A new held-out portion of at least 250 signs from the same hand (rest of D.165-193, or other Arcos bundles of 1520-21), sealed, two blind transcriptions, one measurement.
- An independent human transcription of the cipher lines.

Credits: Brice Dudout (shape plates MC1-MC3, the barred circle ø = p, rules of the protocol). AI agents (Claude Opus 5.5, Claude Sonnet 5.5) transcribed, measured and wrote this up. The recipient's gloss of 1521 on D.131 gave the crib.
