# villafranca1837: the marqués de Villafranca's cipher sheet, St Petersburg, Aug 1837 (catalogue 2422)

Status: in progress (key in hand; views 17 and 18 transcribed and decrypted, decoded, not read; views 11-16 and 19-20
not transcribed). Filed 8 Dec 2026 by the maintainer review from issue #1472 by jeanfrrr, with the claim of PR #1473.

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

## Outcome so far

Method: read with known key (the period key, described by the writer in the same file, per #363 and #1472; the
keyword's source not checked here). Class: not read. Key: recovered for the sheet (alphabet, keyword, running rule);
phases known for views 17 and 18. No write-up until a leaf reads.

## Remaining gaps

- Views 11-16 and 19-20 - blocker: not-attempted; not transcribed. The phase of each follows from the units before
  it if the leaves are consecutive (view 17's start, phase 10, is the check).
- The 24 re-read signs of views 17-18 (`sign_changes.tsv`) - blocker: illegible; 1036-1049 px PARES views with
  blots and show-through; a second reader at the images, or the archive's higher-resolution scans, must settle each.
- One unit of view 18 line 10 with no readable value (`?`) - blocker: illegible.
- The clear letter on view 7: whether it gives the keyword or only the alphabet - blocker: not-attempted (PARES
  unreachable from the review session).
- The link with the Azuares notation (N.2) - blocker: not-attempted.

## Escalation

- [ ] siblings: N.2 (Azuares) is another system; the covering letters of N.5 (views 1-10) not reread in review.
- [ ] clear-pages: view 7 (the alphabet) to be read for the keyword and the explanation of the key.
- [x] known-keys: the period key (VILLAVICENCIO over the writer's alphabet) applies.
- [ ] print: no edition found in the vetting; the Carlist diplomatic literature on Villafranca's mission not searched.
- [n/a] key-rebuild: the key is complete; what is missing is transcription.
- [ ] retry: views 17-18 to be reread at the images by a second reader for the 24 changed signs, and decrypted again.

## Transcription doubts

- the 24 changed signs (sign_changes.tsv, views 17-18) - read: the adopted sign; checked: decode only (re-read by the contributor on the enlarged view, not by a second reader); the pairs confused most often are n/ll/ñ and g/q.
- ll (view 17 line 11 unit 4) - read: l l (two units); checked: decode (IoC and the phase continuity into view 18); not seen on the image in review.
- ? (view 18 line 10) - read: no value; checked: image (contributor), decode; a blot.

## Files

- `transcription_v17.txt`, `transcription_v18.txt`: the contributor's transcriptions with the changed signs applied.
- `decryption_v17.txt`, `decryption_v18.txt`: the key's unedited output.
- `reading_jeanfrrr.md`: the contributor's word division and translation, kept as theirs.
- `sign_changes.tsv`: the 24 changed signs. `key.tsv`, `decode.py`.
- Not delivered with the issue (announced for a later posting): the 746 glyph crops, labels, the glyph classifier,
  the language-model decoder and ESTADO_PIPELINE.md with the negative results.
