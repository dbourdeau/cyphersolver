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
- a / r: fused in the transcription (code `w`); 18 cases chosen by sense (8 r, 10 a). 6 r checked on the blind plate (below).
- h (`H`, 6 cases): matched to the key by shape after the key was read; 4 checked on the plate.
- l12b first sign (`A`): fragile; could be the key's w (arrow) or u (arrow with a cross-bar). On the plate: picked as A (the key's f).
- l03b last sign (`p`): fragile, pi or A. On the plate: picked as pi (m).
- l01 second sign (`u`): read as the key's null h (not on the plate).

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

## Review
`reading_review` = **B** (1 Dec 2026, independent Claude agent that had not made the reading): decode.py reproduces the decryption; the reading follows it word for word; independent count 14/17 cipher words sure (17/17 by sense). Reserves in profile.json.

## Credits
LAV NRW, Abteilung Rheinland, Jülich-Berg II (AA 0031) Nr. 4978, 1938 and 2041 — images supplied on order (R2 2026/4980), not reproduced.
Transcription, key identification and reading: Brice Dudout with Claude Opus 5.5 agents, 1 Dec 2026. Blind shape plate answered
by Brice Dudout, 1 Dec 2026.
