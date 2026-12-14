# Review request to Brice Dudout: the LJS 51 readings of 1-2 Dec 2026

Asked by Daniel Bourdeau on 2 Dec 2026. Four results landed in two days, each from a model session and none yet read
by a second person. What would help most is an attempt to break them. Each item gives the claim, where the evidence
is, and the point we think is weakest.

## 1. 30v.7 (f. 30v l.7-13 and f. 4r l.1-2): deciphered, then confirmed by the compiler's solution

- Claim: 94 signs = الشيخ من وسط نجد لا من الاكناف وفي الفواحش مفنن كامل الاوصاف يرى دخول جهنم ان حوى الارداف ويدعي
  انها من جملة الالطاف. The 81 signs of f. 30v were read from the clear line of 30v l.5 (15 signs) after twelve
  ayn-like signs were re-read as five shapes; the last 13 signs and the compiler's own solution were then found on
  f. 4r, and the solution equals the reading.
- Evidence: `../solve_30v/REPORT.md`, `../solve_30v/verify.py`, `../keys_eye/30v.7.json`.
- Your work it meets: `codicology/` J23 (the catchword of 30v says the cipher ran on) and `f30v7b/` (pre-registered
  attempt, measured as a failure). Does the catchword match the first sign of 4r l.1 on your images?
- Weakest points: the sign re-read was made after the candidate text was known (one blind grouping by a separate
  agent is the only check apart from the solution); the join 30v→4r is a join of text, with no look at the quires.

## 2. 3v.12 is the first part of 49r.1 (f. 3v l.12-13 → f. 49r l.1-4)

- Claim: the 28 signs of 3v l.12-13 take هتفن ضحى على بان بسلع سواجع كم سلين, the first eight words of the verses on
  49r l.6-7, with the sign values of 49r.1; one cipher of 70 signs. F. 49 followed f. 3.
- Evidence: `../solve_30v/REPORT.md` (section "3v.12 is the first part of 49r.1"), `../keys_eye/3v.12+49r.1.json`
  (the joint key, 70 signs); page `docs/ljs51-cipher-3v-12-49r-1.html`.
- Your work it meets: J01 (2v→3r continuous), J07 (48v→49r a break) and the signature "the third" on 49r.
- Weakest points: read by eye on one crop; the second reader was a model, matching shapes blind; one sign stands for both ب and ي.

## 3. 12v.8 and 12v.11: read from an outside text (1 Dec)

- Claim: the two ciphers al-ʿAlāʾī "solved and wrote nothing on" are the two-verse epigram of ʿAbd al-Ṣamad ibn
  al-Muʿadhdhal on Yaḥyā ibn Aktham, found by a tolerant isomorph search of a verse corpus.
- Evidence: `../solve_12v/REPORT.md`; pages `docs/ljs51-cipher-12v-8.html`, `docs/ljs51-cipher-12v-11.html`.
- Weakest points: the verse is taken from aldiwan.net through the Ashaar dataset and not checked against a printed
  edition; in 12v.8 one sign is alif once and lam once; the 34th sign of 12v.11 was found at the gutter after the
  verse was known.

## 4. 1r.2, verse 1 (1 Dec)

- Claim: verse 1 of the cipher on the damaged first leaf (40 of 76 signs) is read from the later reader's red
  letters and the sign shapes. Verse 2 is not read.
- Evidence: `../reading_1r.2.md`, `../solve_1r2/`; page `docs/ljs51-cipher-1r-2.html`.
- Weakest points: four signs of verse 1 take their letter from the word, not from a legible red letter.

## Not read

98v.10 was tried on 2 Dec and stays open (`../solve_30v/REPORT.md`, section "98v.10"). The matching stain on 98v and
99r dates their facing each other, not the order of the text; your J12 has the join as continuous probable.

## What is published

The pages for 30v.7 and 3v.12 + 49r.1 went live on 2 Dec 2026, before this review, on Daniel Bourdeau's decision, and
catalogue 3943 and 3941 are out of the catalogue. The pages say that no person has checked the readings. Anything this
review finds wrong will be corrected on them.
