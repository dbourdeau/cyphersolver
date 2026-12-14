# brandenburg1600: postscript of Elector Joachim Friedrich of Brandenburg, partly in cipher (LAV NRW Rheinland, Jülich-Berg II 4978)

## Documents
- **Jülich-Berg II (AA 0031) Nr. 4978** (catalogue id 608): one sheet, recto = German postscript of 19 lines with 17 words in
  cipher, signed "Jo: Friderich Churfürst: m: pp:" (Joachim Friedrich, Elector of Brandenburg 1598–1608); verso = a modern pencil
  regest only. Finding aid: "Postskript eines zum Teil chiffrierten Schreibens, um 1600". No date ("Dat. etc."); internal bounds give
  1598 or 1603 (see texts/ps4978_reading.md). Addressee: "Oheim und Schwager", not named; a prince about to marry in France, with
  councillors at the Diet in Regensburg. Kept in the Jülich-Berg files, but the text does not prove the Duke of Jülich was the addressee.
- **Jülich-Berg II 1938**: a bundle of cipher keys, 19 views. Bl. 13 (view 0014) is the key used here.
- **Jülich-Berg II 2041**: 6 views; not a sign key (see Finding aid corrections). Not used for the reading.
Images: LAV NRW, order R2 2026/4980 (paid), private study copies; **not reproduced** in this folder.

## Earlier work (anteriority)
catalogue.json id 608: prior art "open (checked 26 Oct 2026)", "Finding aid as quoted. Not digitised." No targets/ folder. Two web
searches (1 Dec 2026): no edition or decipherment of this postscript or of the Cleves keys found.

## Finding aid corrections
- **1938 is not "Chiffrenschlüssel 1594–1605"**: it holds keys of the Cleves-Jülich chancery of the **1530s–1540s**. The only explicit
  date is **27 March 1537** (Bl. 2, nomenclator naming Pope, King of France, Queen Mary, Johann and Wilhelm Dukes of Cleves,
  Granvelle); the nomenclators name the Guelders war, Ferdinand, Denmark, Vergerio as nuncio, the "protestierende Stände". No sheet
  names Brandenburg or carries a date 1594–1605.
- **2041 is an index of a numerical code of c. 1609–1614** (nomenclator 1–400 with an alphabet in numbers: 33 Brandenburg, 49 Kayser,
  207 Landstände, 275 Türken…), from the Jülich succession years; it has no signs in common with 4978.
- Bl. 13 of 1938 (simple alphabet, duplices, nulls; undated, no nomenclator) nevertheless fits 4978: 17 of its 19 sign types. So an
  old Cleves alphabet was still used, or copied, for this Brandenburg postscript c. 1600.

## System and key (`key.tsv`)
Simple substitution, one sign per letter (no homophones met), word division kept, colons for abbreviation (Kei: Mat:), one null.
Key = 1938 Bl. 13. Values from the key sheet, except h (two struck staves = the key's struck m, matched by shape) and the null.

## Method (pre-registered)
Transcription of 4978 frozen first (blind to the keys); keys inventoried and transcribed; key choice pre-registered (coverage of
sign types: Bl. 13 17/19, others ≤ 9; date and correspondents not discriminating); one scripted pass; then the reading. Frozen files
and hashes are in the contributor's working folder (not in this PR).

## Files
- `key.tsv` — the key as applied, with sources.
- `decode.py` — `python decode.py texts/ps4978_signs.txt > texts/ps4978_decryption.txt` (reproducible, unedited output).
- `texts/ps4978_signs.txt`, `texts/ps4978_decryption.txt`, `texts/ps4978_reading.md`.

## Transcription doubts
- a / r (code `w`, 18 cases) - read: 8 r, 10 a, chosen by sense; checked: image, decode; the frozen transcription fused the two signs, so decode.py prints (a|r); 6 r checked on the blind plate (all long bar), one a (in "lande") was a hidden control and passed; the 2 r of the repeated Franckreich and the other a were not plated.
- h (`H`, 6 cases) - read: the key's h (struck m); checked: image, decode; matched to the key by shape after the key was read, 4 confirmed on the blind plate (ehelich end, Franckreich line 3, anheim, solchs); the first h of ehelich and the h of Franckreich on line 8 were not plated and stay probable.
- l12b first sign (`A`) - read: "w" of "wir" by sense; checked: image, decode; fragile, the key's w (arrow) or u (arrow with a cross-bar); on the plate it was picked as A (the key's f), so the letters give "fir" and "wir" stays probable by sense.
- l03b last sign (`p`) - read: m (pi) in "anheim"; checked: image, decode; fragile, pi or A; picked as pi on the blind plate: sure.
- l01 second sign (`u`) - read: the key's null h (the key lists h among the nulls); checked: image, decode; not on the plate; a null, so no letter depends on it.

## Blind shape plate brandebourg-0112 (rule written and hashed 1 Dec 2026, 13:01 CET, before the thumbnails and the answers)
Rule (contributor's working folder, `planche-0112/REGLE-SELECTION.md`, sha256 82d85797f730842df92c8d5c74dfabbc63a57498f3fa7ed74ea78086120d2474;
spec sha256 747d6aa0...; v2 at 13:04 CET, before any answer: one example of the m option, crossed by a slash, removed; spec-v2 2fcb9d53...).
- Targets (12, the doubtful signs of the reading, cap 12): the 6 probable r that carry a word (beilager, Franckreich L3 x2,
  Fürstentumb, Niderlanden, wir), excluding the 2 r of the repeated Franckreich (used as examples of the long bar); 4 of the 6 h
  (ehelich end, Franckreich L3, anheim, solchs), excluding the repeated Franckreich and the first h of ehelich (joined, not
  boxable); the 2 fragile signs (first of "wir", last of "anheim").
- Options = shapes cut from the key sheet (Bl. 13) and from 4978 outside the targets: short-barred pi (a) / long-barred pi (r) / pi (m);
  struck M (h) / the key's duplex tt / the key's null; A (f) / arrow with a cross-bar (u) / plain arrow (w); pi (m) / A (f) / struck
  psi (p); plus "none / other shape", "illegible", "not a sign". One boxed sign per question, neighbours blurred, no value shown.
- Hidden controls (3): a of "lande", f of "Franckreich" (L3, first sign), m of "Mat:" after "Kei:".
- Scoring fixed in advance: 2 controls missed = plate not used; 1 missed = only confirming answers count; effects written in
  advance (r/h/m confirmed = sure; first of "wir" = A gives "fir", "wir" stays probable by sense); frozen files never changed;
  one measurement only.
- Answers: Brice Dudout, 1 Dec 2026 13:47 CET (answers file sha256 10afedf974c2e8c16e746dbb6e53d92cf5f68e9737b93811959e09b3527505da).
  **Controls 3/3.** 12 targets counted: 6 r = long bar, 4 h = struck M, last of "anheim" = pi: all 11 as read; first of "wir" =
  A (the key's f): as transcribed, against the reading's w, so "wir" stays probable by sense. No text answer, no remark.
- Effect on the counts (signs): before 94 sure / 14 probable / 2 fragile / 1 null; after 105 sure / 5 probable / 0 restored /
  0 unresolved / 1 null. Cipher words: sure 14/17 after (all 17 read by sense, before and after).
- Limits: the checker is the contributor of the reading (project member), not independent; a model (Claude) wrote the rule, cut the
  thumbnails, built the sheet and scored the answers. The targets are doubtful signs (diagnostic, not a sample). It checks shapes,
  not the key or the reading.

## Remaining gaps
- The whole text - blocker: too-short; the cipher is about 110 letters (17 words, 111 signs), read in full (17/17 words by
  sense, 14/17 sure, letter signs 105/110 sure), but under the 300-letter bar of the README, so the 95 % rule cannot apply and the
  class is a partial reading explained. No other text in this key is known: 4978 is one sheet, and 1938 and 2041 hold keys only.
- Three probable words: e{h}elich (first h), F{r}anck{r}eic{h} on page line 8, {w}ir on page line 12 - blocker: illegible; the
  first h of ehelich is joined to the sign before it and could not be boxed; the r, r and h of the repeated Franckreich were the
  plate's own examples of the long bar, so not plated; the first sign of "wir" was picked on the blind plate as the key's f
  (A with a bar), so "fir" by the letters and "wir" by sense only (the same formula is in clear on line 1). One measurement only:
  no second plate on the same targets.
- a / r choices - blocker: illegible; the two signs (short-barred pi = a, long-barred pi = r) are fused in the frozen
  transcription (code `w`), so decode.py prints (a|r) and all 18 cases were chosen by sense: 8 r, 10 a. On the blind plate the
  6 r that carry a word were all picked as the long bar (now sure); the other 2 r (repeated Franckreich, above) stay probable;
  the 10 a were not plated one by one (one a, in "lande", was a hidden control and was picked as the short bar). Only the
  photographs of the paid order exist; no better image.
- Date and addressee - blocker: needs-physical-access; the postscript ends "Dat. etc.": the date was in the main letter, which is
  not in file 4978. Internal bounds give 1598 or 1603 (signed "Churfürst", so after 8 Jan 1598; Turkish war in Hungary still on,
  so before Nov 1606; the addressee's councillors at an Imperial Diet in Regensburg, 1597/98 or 1603). The addressee, "Oheim und
  Schwager", a prince with lands, a principality and councillors at the Diet, about to marry in France, is not named; the file
  does not prove the Duke of Jülich (the 1599 Johann Wilhelm hypothesis is weakened: wedding not in France, no Diet in 1599).
  Only the main letter, or the chancery's registers of Brandenburg or Jülich-Berg, can name him and date the piece.

## Escalation
- [x] siblings: the file is one sheet (verso: a modern pencil regest only); the two key files named in the finding aid opened
  in full (1938, 19 views; 2041, 6 views).
- [x] clear-pages: no contemporary decipherment on 4978 or in 1938 / 2041; the clear text of the postscript is the context, not
  a decipherment.
- [x] known-keys: every key sheet of 1938 inventoried and transcribed, the key chosen by a pre-registered rule (sign-type
  coverage: Bl. 13 17 of 19, the others 9 or fewer); 2041 is a numerical code with no sign in common with 4978.
- [x] print: two web searches (1 Dec 2026): no edition or decipherment of this postscript or of the Cleves keys found.
- [n/a] key-rebuild: the key sheet Bl. 13 gives every value used except h (matched by shape to the key's struck m) and one
  null; every cipher word reads, so there is nothing left to rebuild.
- [x] retry: the doubtful signs (6 r, 4 h, 2 fragile signs) retried on the blind shape plate brandebourg-0112 (controls 3/3);
  results above and under "Blind shape plate".

## Review
`reading_review` = **B** (1 Dec 2026, independent Claude agent that had not made the reading): decode.py reproduces the decryption; the reading follows it word for word; independent count 14/17 cipher words sure (17/17 by sense). Reserves in profile.json.

## Credits
LAV NRW, Abteilung Rheinland, Jülich-Berg II (AA 0031) Nr. 4978, 1938 and 2041 — images supplied on order (R2 2026/4980), not reproduced.
Transcription, key identification and reading: Brice Dudout with Claude Opus 5.5 agents, 1 Dec 2026. Blind shape plate answered
by Brice Dudout, 1 Dec 2026.
