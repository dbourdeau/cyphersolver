# Two Pancho Villa telegrams, March and June 1914

**Status:** in progress. Both telegrams are read in part, and the gaps are still workable from online scans. Next step: transcribe the two-digit groups of the 1914 sibling telegrams in the same fonds, CEHM CMXV.35.3433.1-2 (Guadalajara to the Governor of Chihuahua, 27 Jul 1914) and CMXV.35.3492.2-3 (Ciudad Juárez to González Garza, 24 Aug 1914), from the CEHM visor images, and test the March and June keys on them, aiming to fix groups 33, 37, 69 and 99. Catalogue 1462 covers additional telegrams that remain open.

Ashton Allen reconstructed and applied the key with OpenAI Codex and Python. This filing uses the revised [contributor evidence](https://github.com/ashtonwallen/pancho-villa-telegram-decipherment/tree/0dc067a460fc66a9e36eb6c796ab7a4ba86d4779) and the [project review](https://github.com/dbourdeau/cyphersolver/issues/845). The CEHM manuscript images are linked.

## March 3, CEHM CMXV.31.3092.3-6

Villa tells Federico Gonzalez Garza what to say and record about Gustav Bauch. The text records Villa's instructions. It does not establish what happened to Bauch. The numeral replay covers 86 positions and supports 17 of 18 cipher-bearing words with contextual 69=CH, or 16 of 18 with that group open. The manuscript has DA in a place that provisionally reads d[e]. The March-fitted key gives a consistency check because the March text supplied some values.

[CEHM record](https://www.cehm.org.mx/Buscador/FichaCompleta/13105?tipo=A) | [Front](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/31/3092/3-6/CMXV.31.3092.3-6.0001.jpg) | [Spanish](march-reading.md) | [English](march-translation.md)

## June 15, CEHM CMXV.34.3344.1

The reverse pencil reading supplies the starting values. The preferred 99=C agrees with pencilled DICHO and leaves CHAO incomplete. The alternative 99=CH gives CHAO and DICHHO. The key assigns 49 of 51 groups. Seven of ten cipher-bearing words are sure with 99=C and six of ten across both values. The pencil supplies the end of the word for campaign. The wholly supplied connecting words in brackets fall outside the count.

[CEHM record](https://www.cehm.org.mx/Buscador/FichaBasica/13195?Tipo=A) | [Front](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/34/3344/1/CMXV.34.3344.1.0001.jpg) | [Reverse](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/34/3344/1/CMXV.34.3344.1.0002.jpg) | [Spanish](june-reading.md) | [English](june-translation.md)

## Transcription doubts

- March first numeral of the date is overwritten. The reply supports March 3. Both occurrences of 16 in the first run are visible. The first DA remains literal in the replay.
- March 69=CH rests on the contextual Bauch identification and remains provisional.
- June 33 and 37 remain unresolved. The proposed surname and the competing values for 99 are shown in the contributor evidence.

## Replay

Join the group values in [key.tsv](key.tsv) in written order, preserving unassigned groups as brackets. A dash marks an unavailable assignment in that key state. The March and June assignments are shown in separate columns. The [contributor evidence](https://github.com/ashtonwallen/pancho-villa-telegram-decipherment/tree/0dc067a460fc66a9e36eb6c796ab7a4ba86d4779) files the alternative June result and the evidence behind each assignment.

## Key grid (Seth McIntyre, issue #2813, 20 Dec 2026)

Seth McIntyre, with Claude Fable 5.2, proposed that both telegrams use one fixed grid: the 30-letter Spanish alphabet in order in 3 rows of 10, row (tens) digits 1/6/9 = a b c ch d e f g h i, 2/5/8 = j k l ll m n ñ o p q, 3 = r rr s t u v w x y z, column (units) digits in the order 6 3 1 9 4 2 8 5 0 7. The grid is in `grid_mcintyre.tsv`, with each cell compared with `key.tsv`.

- Round-18 review (20 Dec 2026): of the 41 groups with a value in `key.tsv`, the grid agrees with 40; the one that differs is 87 (grid q, `key.tsv` p), which he reads as a clerk's slip for p in ACOMPAÑE. The grid gives the two unassigned June groups as 33 = rr and 37 = z (TERRAZAS), and 69 = 99 = ch (CHAO). Replayed on our own transcriptions (86 + 51 groups) it gives ASUNTODABAUCHE / ESEINDIVIDUOFUE / LIBERTADEN / SABESUPARADERO / OFICIAL / SIONYLIBERTADDE / INDIVIDUOPOR (March, unchanged) and CHAOACOMQAÑEAUD / CAMPAÑTERRAZAS / PELIGRO / VENGADICHHOGENERAL (June). The grid is structural: three alphabetical rows and one column order, with no free choice for each group.
- Residue under the grid: the first DA of March (16 = a where 12 = e is wanted), Q for P (87) in ACOMPAÑE, and DICHHO (99 = ch where the reverse pencil has "dicho"). By the read bar these stay holes until Daniel decides how to count them. The letters j, k, w, x are unattested, and tens digits 4, 7 and 0 never occur.
- He also decodes a sibling, CEHM CMXV.33.3231.2-2 (15 groups, 66-51-67-22-15-63-85-22-17-29-96-11-25-24-85 = AL ING BONILLA COMO), with the grid unchanged. Not yet checked on the image; not filed here.
- Not yet applied: `key.tsv`, the literal and reading files and the counts above still give the state of 22 Nov 2026. Adopting the grid would change the June reading (CHAO, TERRAZAS) and the class. That is for Daniel (round-18 rule: no class change without him).

## Remaining gaps

- March group 69 (CH) and the first DA - blocker: workable; McIntyre's grid (above) gives 69 = ch structurally, not from context; the first DA stays a slip (16 for 12). Not yet adopted in `key.tsv`.
- June groups 33 and 37 (unassigned) and 99 (C or CH) - blocker: workable; McIntyre's grid gives 33 = rr, 37 = z and 99 = ch (TERRAZAS, CHAO), checked against the transcriptions in round 18; not yet adopted. 87 = q is a slip for p and DICHHO a slip under the grid.
- Sibling CMXV.33.3231.2-2 (15 groups, decoded by McIntyre with the grid) - blocker: workable; image check and transcription here owed.

## Escalation

- [ ] siblings: CEHM CMXV.35.3433.1-2 (27 Jul 1914, 0001.jpg, about 130 two-digit groups with clear words between) and CMXV.35.3492.2-3 (24 Aug 1914, about 70 groups, ticked as if checked at the time) are online at visor.cehm.org.mx in a two-digit system like this one. Not transcribed (26 Nov 2026). A glance at the first line of 3433.1-2 with the June values gave no Spanish, so the key may differ by telegram; that was not a test. CMXV.35.3464.1 (2 Aug 1914, to Carbajal) is a plain-word code telegram, not this system; McIntyre read it in part (issue #2813; 20 sure and 12 doubtful code words, 4 unread; the transcription matches the CEHM image and the 32 pairs keep alphabetical order), recorded in catalogue 1462, not filed here.
- [ ] clear-pages: the pencil reading on the June reverse is used; the March reply cited under Transcription doubts not yet checked for more plaintext.
- [ ] known-keys: CMXV.16.1557.1 holds 21 manuscript keys (1911, including a División del Norte alphabet; catalogue 1462 status), not compared with key.tsv. McIntyre notes that its image 2 is a printed 3 x 10 form of the same kind with other digits (rows 3,1,7 / 8,9,2 / 6,4,5; columns 4 9 3 7 8 0 2 6 1 5).
- [x] key-rebuild (20 Dec 2026): McIntyre's full grid (`grid_mcintyre.tsv`), checked against `key.tsv` and the transcriptions; not yet adopted.
- [ ] print: not searched.
- [ ] key-rebuild: not done beyond the contributor's key.
- [ ] retry: waits on the steps above.
