# villafranca1837: the marqués de Villafranca's cipher sheet, St Petersburg, Aug 1837 (catalogue 2422)

Status: in progress (key in hand; its source in the file (alphabet on view 7, keyword as a riddle on view 6) reported by a second contributor; views 10, 11, 19
lines 14-15 and 20 transcribed and word-divided by Viktor Kvant, 150 of 222 words decoded as written; views 17-18 decoded,
not read; views 12-16 and 19 lines 1-13 not transcribed). Filed 8 Dec 2026 by the maintainer review from issue #1472 by
jeanfrrr, with the claim of PR #1473; extended 10 Dec 2026 (round 33) from PR #1711 / issue #1712 by Viktor Kvant.

## Document

Madrid, Archivo Histórico Nacional, DIVERSOS-COLECCIONES,161,N.5 (PARES 3738591): two letters of Pedro Álvarez de
Toledo, marqués de Villafranca, from St Petersburg, 12-21 Aug 1837, to the Primera Secretaría de Estado of the
pretender Carlos V; the second encloses a long sheet in cipher ("2o pliego", views about 11-20, 14-15 lines a page of
dotted single letters, each struck through by a diagonal stroke). PARES: "La segunda carta adjunta un extenso pliego en
cifra, explicando con detalle la clave usada". Images on PARES without login; none are copied here (reproduction terms
not confirmed). Catalogue entry 2422 (vetted 9 Nov 2026) has the full description.

Related: catalogue 2421, Manuel Azuares from London, same fonds (N.2), is a different system (cursive letter
substitution, targets/azuares1837/, a different cipher with its own page). The link between the two notations is untested.

## History of the work

- 9 Nov 2026, Brice Dudout (issue #363 item 1, with Claude): read by sense "with the period key, which the writer
  describes in a clear letter in the same file"; readable stretches ("la imposibilidad de que", "Nesselro[de]",
  "sería fácil convencer a la Francia"). Three pre-registered held-out tests failed (best margin 0.232 against 0.30),
  blamed on the transcription of the 1036-px views; a fourth (views 17-19) not run. No files posted; notes in his
  carlistas-1837/ folder, not in this repository. Issue closed under the open-items rule (#369 recorded the notes).
- 8 Dec 2026, jeanfrrr (issue #1472, claim PR #1473): the key and the continuous running, the defect, views 17 and 18
  transcribed and decrypted end to end. Summary below; the issue text is the source.
- 10 Dec 2026, Viktor Kvant (PR #1711, issue #1712): the riddle and alphabet of views 6-7, two RFC 3161 held-out runs
  (H2 validated), views 10, 11, 19 lines 14-15 and 20 transcribed, decoded, word-divided and translated. Section below.

## System and key (`key.tsv`, `decode.py`)

- Additive Vigenère over the writer's own 27-unit alphabet `a b c d e f g h i j k l ll m n ñ o p q r s t u v x y z`
  (ll and ñ single units; no w), which per the contributor he writes out in a clear letter of the file (view 7; not
  seen in review). Plaintext = (cipher - key) mod 27.
- Keyword **VILLAVICENCIO** (`v i ll a v i c e n c i o`, 12 units). Whether the clear letter names the keyword, or only
  the alphabet and the method, is not stated in the issue and was not checked (PARES answered 502 to the review
  session); Brice Dudout's #363 says the writer "describes" the key.
- The key runs on across line breaks and from leaf to leaf (it does not restart per line). Phases: view 17 starts at
  keyword index 10, view 18 at 4.
- The defect that stopped the held-out rounds of #363 (per the contributor): at view 17 line 11 unit 4 a joined `ll`
  was taken as one unit; read as two `l`, every later unit of the leaf comes back into step. Under the old
  assumption (key restarting at each line) one lost unit spoils one line; in fact it spoils the rest of the leaf.

## Review (maintainer round 23, 8 Dec 2026)

- `decode.py --check`: the key applied to the transcriptions gives the issue's decryptions line for line (view 17,
  366 units; view 18, 381 units). `--measure`: 366 tokens, 27 distinct, IoC 0.0445; 381 tokens, 27 distinct, IoC 0.0464.
- **Independent confirmation of the continuous key**: view 17 has 366 units and starts at phase 10; 10 + 366 = 376,
  which is 4 mod 12, exactly the phase the contributor found for view 18 by a separate search. So the two leaves are
  consecutive and the key runs on between them without a break, as the contributor says; this was not stated in the
  issue and is a check on both transcriptions' unit counts (a lost or added unit in view 17 would move it).
- The IoC claim: with the joined `ll` the best single-phase decryption of view 17 gives IoC 0.054; split, 0.077 (the
  issue: 0.0548 and 0.0740, measured before some sign changes). Reproduced in substance.
- The keyword is a Spanish surname, not a free fit: a 12-unit keyword is not a key fitted to these leaves in any
  useful sense, and the contributor's cross-leaf control (key from view 17, phase search on view 18, z = +27.86 against
  shuffled keys) is consistent with it. That control was not frozen or registered (the contributor says so), so it is
  not a held-out test under tools/holdout/; views 17 and 18 are spent for one.
- **Not read.** 24 units (`sign_changes.tsv`) were changed after decryption because the first reading gave no word;
  each is a misreading or the writer's slip, settled only by a second reader at the images, and each is a hole.
  Beyond them, both decryptions still carry letters that build no word in most lines (`qiadelmayopintvresene`,
  `kaescveyiq`, `nsblñ`, `otpausanalau`, `paciqnta`, `hacvll`, `neueralidad`). The contributor marks both leaves
  "decoded, not read" and the review agrees; no read share is given because no reading exists to measure.
- Contamination: the keyword and the first reading are Brice Dudout's (#363), whose files are not in the repository;
  the contributor credits him for the key and plaintext. No edition or study of the sheet is known (catalogue vetting
  of 9 Nov 2026).

## Round 33 (10 Dec 2026): Viktor Kvant's held-out runs and readings of views 10, 11, 19-20 (PR #1711, issue #1712)

Filed as the contributor sent it in `contributor_tydverk/` (transcription, word table, relabel audit, replay,
README with readings and translations) and `verification/` (two RFC 3161 frozen held-out runs, the 12x27 tableau
`key_v1.tsv`, the Spanish lexicon). The earlier files of this folder are unchanged.

- **The key's source in the file.** Per the contributor, view 7 writes out the 27-letter alphabet and view 6 describes the
  table ("dos alfabetos, uno orizontal y otro perpendicular como la tabla de la multiplicacion llamada Pitagorica") and
  gives the keyword only as a riddle: "el apellido del compañero mio que hacia un servicio entre el Conde de Orgaz y
  D.n José Pineda, antes de la salida del 1º de Cataluña"; VILLAVICENCIO never appears in clear. Not seen in review
  (PARES answered 429). So the keyword is the answer to a riddle in the covering letter, found by Brice Dudout (#363),
  and the key is the writer's own: method stays "read with known key".
- `contributor_tydverk/verify_replay.py`: MISMATCHES 0. `tools/holdout/check.py villafranca1837`: result valid (two
  results; order shown by RFC 3161 tokens, certificate chain not verified; cherry-picked with `-x`).
- **Held-out runs.** H1 (view 20 lines 1-6, 142 letters, phase locked from view 19 lines 14-15): 0.4507 vs best control
  0.2394, z 8.34, but under the bar (best control + 0.25 = 0.4894): not validated. H2 (view 11 lines 1-9, 228 letters,
  three blind readers 99.6-100%, phase locked from view 10): 0.4956 vs 0.1798, margin 0.316, 0/200 controls: validated,
  under the same threshold and margin as H1. The keyword was known beforehand, so these test the transcription and the
  phase rule, not the key; view 11 had been used in Brice Dudout's failed held-out rounds of 9 Nov (views 10-16).
- **Recount.** `reading_words.tsv`: 222 words, 150 decode as written, 70 read after emending letters (W_typo: the
  contributor's "scribal lookup glitches" and `[X]` blots, e.g. `hntcevirtas` read entrevistas, `nemselroze` Nesselrode,
  `egeqcfto` egército), 2 unread. Emended words are holes, so the strict count is **150 of 222 cipher words (67.6%)**:
  views 10-11 104/161 (64.6%), views 19-20 46/61 (75.4%); the PR's 220/222 counts the emended words as read. Whether
  the wrong letters are the writer's slips (as the contributor holds) or misreadings of the 1031-px views can only be
  settled at the image, as for jeanfrrr's 24 changed signs of views 17-18. The text is coherent Spanish (Nesselrode
  refuses an audience with the Emperor; Villafranca will present himself only as gentilhombre of Carlos V).
- Reading files generated in review: `contributor_tydverk/decryption_<passage>.txt`, `reading_<passage>.txt` (W_typo in
  [ ], HOLE as [...]); `translation_<passage>_en.txt` are the contributor's translations from its README.
- Phase continuity: in `contributor_tydverk/transcription.txt` each line's starting phase follows from the previous
  line's length (view 10 starts at phase 0 after the clear "cuenta de mis."), with the four slips of view 10 marked.
  Views 11-16 and 19 lines 1-13 lie between the two contributors' passages, so the phase link between view 11 and
  jeanfrrr's view 17 (phase 10) is not testable until they are transcribed.

## Round 34 (10 Dec 2026): second pass at the images (PR #1733)

- Viktor Kvant re-read the 70 emended words at the PARES images (2x-2.5x; `contributor_tydverk/relabel_checks.md`
  section 4): 9 glyphs in 8 words were misreadings and are corrected in `contributor_tydverk/transcription.txt`, and
  `smy` (word 93) is reclassified as S.M.Y. (Su Magestad Ymperial), giving their count of 159 of 222 (71.6%). The other
  61 are, in the contributor's view, Villafranca's own lookup slips and stay emended (holes either way).
  `verify_replay.py`: 0 mismatches.
- **Count kept at 150 of 222 (67.6%)** until a second reader confirms the 9 changed glyphs and the reading of `smy`, as
  for jeanfrrr's 24 re-read signs: the re-read is the first transcriber's, with the decode in view. "The scans confirm
  the 61 are the writer's slips" is the same reader's judgement and does not change the count.
- Not done since round 33: views 12-16 and view 19 lines 1-13, which close the sheet and test the phase link to
  view 17.

## Outcome so far

Method: read with known key (the writer's 27-unit alphabet and Pythagorean table, view 7 and view 6, and the keyword
answering the riddle of view 6, per #363 and #1711). Class: read in part over views 10-11 and 19-20 (150 of 222 words
strictly, 67.6%); views 17-18 decoded, not read; views 12-16 and 19 lines 1-13 untranscribed. Key: recovered for the
sheet; phases known for views 10, 11, 17, 18, 19 (lines 14-15) and 20. No write-up until the sheet is transcribed and
the emended letters are checked at the images.

## Remaining gaps

- Views 12-16 and view 19 lines 1-13 - blocker: workable; not transcribed; key and running rule known.
- The 70 emended words of views 10-11, 19-20 (9 glyphs in 8 words re-read and changed by the contributor in round 34, `smy` read S.M.Y.) and the 24 re-read signs of views 17-18 (`sign_changes.tsv`) - blocker: workable; a second reader at the PARES images (1031-1049 px; the archive's higher-resolution scans would help).
- The 2 unread words (view 10 line 10, view 19 lines 14-15) and one unit of view 18 line 10 - blocker: illegible; blots and a heavy pencil slash.
- View 6 riddle and view 7 alphabet - blocker: workable; reported by Viktor Kvant, not seen in review (PARES 429/502 to the review sessions).
- The link with the Azuares notation (N.2) - blocker: workable; not attempted.

## Escalation

- [x] siblings: N.2 (Azuares) is another system; N.1 (Alcudia, alcudia1837) the same family with another key and a 25-letter alphabet.
- [x] clear-pages: views 6-7 (the table, the alphabet and the riddle for the keyword), per Viktor Kvant (#1711).
- [x] known-keys: the period key (VILLAVICENCIO over the writer's alphabet) applies.
- [ ] print: no edition found in the vetting; the Carlist diplomatic literature on Villafranca's mission not searched.
- [n/a] key-rebuild: the key is complete; what is missing is transcription.
- [ ] retry: views 10-11, 17-20 to be reread at the images for the emended letters, and decrypted again.

## Transcription doubts

- the 24 changed signs (sign_changes.tsv, views 17-18) - read: the adopted sign; checked: decode only (re-read by the contributor on the enlarged view, not by a second reader); the pairs confused most often are n/ll/ñ and g/q.
- ll (view 17 line 11 unit 4) - read: l l (two units); checked: decode (IoC and the phase continuity into view 18); not seen on the image in review.
- ? (view 18 line 10) - read: no value; checked: image (contributor), decode; a blot.
- the 70 W_typo words of views 10-11, 19-20 (`contributor_tydverk/reading_words.tsv`, column note) - read: the sign as transcribed, emended in the reading; checked: decode, independent transcription (two or three blind readers, 97.1-100% by letter, `contributor_tydverk/relabel_checks.md`); not checked at the image in review.
- [X] blots (view 10, six; view 20 line 7) - read: one unit each, no value; checked: image (contributor), decode (the phase advances by one).

## Files

- `transcription_v17.txt`, `transcription_v18.txt`: the contributor's transcriptions with the changed signs applied.
- `decryption_v17.txt`, `decryption_v18.txt`: the key's unedited output.
- `reading_jeanfrrr.md`: the contributor's word division and translation, kept as theirs.
- `sign_changes.tsv`: the 24 changed signs. `key.tsv`, `decode.py`.
- Not delivered with the issue (announced for a later posting): the 746 glyph crops, labels, the glyph classifier,
  the language-model decoder and ESTADO_PIPELINE.md with the negative results.
- Round 33 (Viktor Kvant, PR #1711): `contributor_tydverk/` (transcription.txt, reading_words.tsv, relabel_checks.md, verify_replay.py, README.md; review-generated decryption_*, reading_*, translation_*_en.txt) and `verification/` (H1, H2 manifests, RFC 3161 tokens, protocols, results, key_v1.tsv, lexicon_es_v1.txt).
