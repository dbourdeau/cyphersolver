# Paris, BnF Arabe 2562, ff. 54r-55v (catalogue 2562)

Status: read in part (key partial; contributed by impossiblebearclaw, PR #1299, integrated 5 Dec 2026)

Recipe leaves (al-Tibb) with cipher words inside clear Arabic text. No key on the leaves, no gloss.
Images: Gallica btv1b100375395 f56 (ff. 54v-55r opening), f57; full 3418 px via openapi.bnf.fr IIIF (curl works).
`img/` is git-ignored working material.

## 30 Nov 2026 look at f56 at 1750 px (f. 54v and 55r cipher runs)

- The cipher runs are legible at this size. The sign set is small: numeral-like shapes 0 (dot or small circle), 1 (bar),
  5 (loop), 7 (V), 8, 2, 4, 9, plus several heh/ayn-like loop forms. Looks like a numeral-and-letter substitution, not
  a code with many symbols.
- The clear text around the cipher is routine recipe language: coriander ("al-kuzbara al-khadra"), "until its essence
  comes out", "grind it", "fenugreek (?)", "make into pills (aqras)", "two dirhams", "put water on it", "leave it in the sun
  five days", closing "wa-s-salam". The cipher stands where the operative words and materia medica names would be.
- A run like 10-5-7-1-0 recurs on f. 54v (lines 2 and 8) and 5-7-0-5-4 on f. 55r: candidate repeated word, not yet counted.

## 30 Nov 2026, second pass (line strips at 1500 px)

- The hand is Maghribi (fa with one dot below). The cipher signs look like Maghribi/ghubar numerals: V = 7, a
  ayn-like form = 4, a circle/loop = 5, lambda-shaped = 8, bar = 1, dot or ring = 0. So this is probably a numeral
  substitution (digits standing for letters or words), not an invented alphabet. Not proven.
- Clear text read on f. 54v: kuzbara khadra (green coriander); "until its khassa comes out"; "al-finiq al-yabis, grind it";
  "al-kuhl ... bi-hadha"; "make into pills (aqras)". The cipher stands where drug names and verbs would be.
- A plain abjad reading of the digit strings (1=a, 5=h, 7=z, 8=h, 10=y) gave non-words on the one run tried
  (8 10 1 5 7 10), so a straight abjad value is not the key.

## 30 Nov 2026, third pass (3x strips of f. 54v, native-resolution scan)

- The cipher runs mix digit-like signs (0 ring, 1 bar, 5 loop, 7 V, 8 lambda, 2, 4) with ordinary-looking Arabic letter
  forms (sad, mim, ayn, fa, ha, ha with dot) inside the same run. So it is not a pure numeral cipher; the signs come in
  two families. Letter-shaped signs may be homophones or nulls, or the letters may be plain Arabic abbreviations.
- Line ending on f. 54v, clear: "... fi waqtihi wa-sa'atihi thumma" ("in its time and its hour, then"); the run before it
  ends "... 1 0 ... 8 ..." right after a letter group. The preceding clear text is about timing and pills, so the run
  likely gives a quantity or ingredient.
- No sign-by-sign transcription is in the repo yet (cipher_tokens.txt not created). No frequency table. No reading.

## Fourth pass: structure

- On f. 54v the cipher stands in ingredient-list slots: "wa-min <cipher> ... dirhamayn" (and "<cipher> dirhamayn"), i.e.
  ciphered drug names with clear quantities and clear plain-drug names (barfan, bakhlan) beside them. That points to a
  nomenclator or substitution for materia medica names, not for running text.
- `cipher_tokens.txt` holds a rough, partly uncertain transcription of f. 54v only. Not safe to count from.
- Why no reading: about 30 cipher words in all, signs from two families, no gloss, no key. A solve needs a second
  copy of the recipes in clear (another Arabic tibb miscellany with the same recipe) to crib the drug names.

## Fifth pass: correction and genre

- Folio labels: Gallica f56 is the opening with f. 54r on the left; f57 is the opening with ff. 54v and 55r. The earlier
  passes above that read "f. 54v" were reading f. 54r (f56, left page). cipher_tokens.txt is therefore f. 54r.
- f57 carries long clear passages on spirits and natural forces (ruhaniyyat, clouds, thunder, fire), so the leaves are
  partly occult/talismanic recipe text, not only eye medicine. Cipher words stand in the operative slots
  (ingredients, names, quantities), several per line in the bottom lines of each page.
- f57 transcription not started. Still no reading.

## Sixth pass: f57 bottom of left page (f. 54v)

- Clear text in the last lines: "...yakun dhalika bara'a (it will be a cure), wa-l-kalam ... sifa [cipher heading]; wa-yu'khadh
  [cipher] ... wa-'aqir qarha (pellitory) wa-fum..." So a recipe heading "sifa" is followed by a cipher word, a clear verb
  "take", more cipher, then a drug name in clear. Cipher words are drug names or doses; clear drug names appear beside them.
- Cipher signs on this page are the same two families (ring/loop/V/bar digits and sad/mim/ayn/fa/ha letter forms).
- Still no sign-by-sign transcription of f57 and no reading.

## Seventh pass: f. 55r (f57, right-hand page) and the top of f. 54v

- f. 55r clear text: "... fa-innahu yubqa li-waqtihi wa-sa'atihi ... [cipher] wa-hiya min a'zam al-ruqa [cipher]"
  ("and it is among the greatest of the incantations/charms"). So the leaves are a ruqa/talisman text: the ciphered
  words are probably the operative names or formulae of the charm, not only drugs. Run-shapes such as 7 5 7 5 (f. 54v, top
  line, left of "55" in the folio number) alternate two signs and look like numerals or a letter-square, not prose.
- Consequence: a drug-name crib from another medical text is unlikely to work. A parallel in a ruqa/awfaq manual
  (Shams al-ma'arif type) is the better route, if one exists.
- Still no reading; transcription of f57 not finished.

## Eighth pass: ghubar/abjad test

- Tested a ghubar reading (digit shape = letter of the same abjad value: 1 alif, 2 ba, 4 dal, 5 ha, 7 zayn, 8 ha, 9 ta,
  10 ya) on the runs read so far (8 10 1 5 7 10; 10 5 7 1 10; 5 7 5 7; 7 5 7 5; 5 7 10 5 4; 10 1 5 7 1 0), forward and
  reversed. All give non-words (e.g. h-y-a-h-z-y). Negative result; the runs are too uncertain for this to rule the
  hypothesis out, only to show it does not fall out directly.

## 5 Dec 2026, contributed reading (PR #1299, impossiblebearclaw, with Gemini agents)

Files in `impossiblebearclaw/`: `transcription_v3.txt` (47 cipher runs, 355 signs), `key.tsv` (27 symbols: 19 anchored on the
first leaf, 8 rare ones open), `unedited_decode.txt`, `reading.md` (bracketed reading with English lines), the sign map,
the v2 to v3 diff and `verify_2891.py`. The key was built from the recipes of the first leaf (f. 54r to f. 54v line 5)
aligned to a verbatim parallel in Dawud al-Antaki, Tadhkirat uli al-albab, fasl fi al-maraqid (method: key recovered
based on plaintext from external sources). Folio labels corrected: f56 left = f. 54r, f57 right = f. 54v, f57 left = f. 55r,
f58 right = f. 55v. The earlier passes above (digits as numerals, abjad ruled out) stand as our own look; the contributor's
key shows the signs are a mixed numeral, letter and digraph substitution with polyphonic signs.

Review of 5 Dec 2026 (Claude, for the maintainer):
- `unedited_decode.txt` rebuilds line for line from `key.tsv` and `transcription_v3.txt` (64 of 64 lines, own script;
  sha256 d8d01d00e48e9b580182c3f66832a6cb9fa23ba65684e8b3040f396dfee4e49b). `verify_2891.py` was not run.
- Counts: the contributor first gave 38 of 58 cipher words (65.5%) as sure, and then conceded that polyphone and
  sister-letter choices are holes under the 19 Nov rule: **24 of 58 (41.4%)** is the count that stands, taken from the
  contributor, not re-derived. 69 of 355 signs belong to a polyphone set. Class: **read in part**, key partial.
- The p values (0.0001 to 0.0014) come from a language model that includes the al-Antaki text the key was built from:
  they are not an independent test. An al-Antaki-free run exists only in the PR text; no held-out test was frozen
  before the measurement (tools/holdout); no person has checked the signs against the images.
- Read as Arabic, the first leaf makes sense (marqad al-banj, al-zibl al-ratb, "three days until its property comes out",
  colocynth tablets, "whoever eats one of it falls to the ground at that hour"), as do the second-leaf recipes (opium,
  white sesame, willow water). The ruqya passage and the invocation are partly clear text and partly bracketed.
  Reading review grade B (model).

## Remaining gaps

- The 8 open signs (9, D, E, H, L, M, R, T): about 45 of the 355 signs between them, 3 (D, L, T) to 10 (E) occurrences each; no parallel text covers the words where they stand - blocker: no-key-material; only a second text of these recipes would give them a value
- Polyphonic choices (7 = d/s/z, 2 = t/th, S = d/s, FH = j/h/kh), about 69 of 355 signs, in words with no parallel - blocker: no-key-material; only a second text or a gloss would decide
- The ruqya passage (ff. 54v-55r) and the invocation: cipher words with no parallel outside the recipes - blocker: no-key-material; read only by the key from the first leaf
- f. 54v line 3 and f. 54r lines 16-18: a sign clipped at the margin, the lines stay partly open - blocker: illegible; no other image of the leaf
- No held-out test frozen and published before measuring, no language model without the al-Antaki text run in the repository, no person's check of the signs against the images, no second blind transcription - blocker: open-codes; all four are workable here or by the contributor, and the stated p values rest on a model that contains the source of the key

## Escalation

- [x] siblings: the other leaves of the miscellany (f52-f55 and f59-f62) carry clear text only, by the contributor's context sweep, not rechecked here; the volume has no DECODE record (catalogue 2891: "Not on DECODE")
- [x] clear-pages: none; no clear copy of the recipes is on the leaves
- [x] known-keys: none exists for this volume; no key of the series was found
- [x] print: al-Antaki's Tadhkira (OpenITI, fasl fi al-maraqid) is the printed parallel and was used; Ibn al-Baytar and Ibn Sina's Qanun were searched for the open slots without a hit; Tomokiyo and Lasry were not re-searched here
- [x] key-rebuild: key built from the first leaf aligned to the al-Antaki parallel (19 signs anchored, 8 open)
- [n/a] retry: the key is anchored on the first leaf only and the open signs have no parallel to retry against; a held-out test on the second leaf and the ruqya passage comes first

## Transcription doubts

Source of the checks: the contributor's AI agents audited transcription v3 against 3x line strips and a 4x plate (`impossiblebearclaw/v2_to_v3_diff.tsv`, 32 lines changed from v2 to v3, `SIGN-MAP-v3.tsv`). The v2 and v3 passes are by the same agents, so no independent transcription exists, and no person has checked a sign on the image. The mechanical decode was rebuilt line for line from the transcription here, which checks the key's application, not the signs.

- 5 / 5t / N (empty circle, pointed teardrop, dotted circle; f. 54r lines 1, 2, 3, 7, 14, 16-18, f. 54v lines 1, 6, 7, 9, 11, f. 55r lines 1, 2, 6, f. 55v line 10) - read: b / h or ta marbuta / n; checked: image (contributor's 3x strips and 4x plate), decode; v2 had merged them and 5d and 5H; the split is the contributor's and unconfirmed by a second reader
- FM, HM, FH, EM (cursive digraphs) - read: w, kh, j/h/kh, w; checked: image (contributor), decode; v2 had split each into two signs (F+M, H+M, E+M); the joins are the contributor's judgement, FM versus FH on f. 55r line 16 rests on a descending mim hook
- 7 against 4 (f. 54r line 9, first cipher word) - read: 7 (d/s/z); checked: image (contributor), decode, transcription v2 (read 1); the same sign as on line 1 by the contributor's comparison
- 8L against 6 (f. 54r line 16, two signs; f. 55v line 10) - read: 8L (q); checked: image (contributor), decode, transcription v2 (read 6); v3 reads a looped 8
- 9 (f. 54v line 3, clipped at the margin) - read: 9 (open); checked: image (contributor), decode; clipped, so the sign and the words round it stay open
- f. 54r lines 16-18 and f. 54v line 3 (application and heading words) - read: as transcribed, partly open; checked: image (contributor, partly clipped), decode; the words do not build, so the signs there are not confirmed by the reading either
- 8 open signs 9, D, E, H, L, M, R, T - read: as transcribed; checked: image (contributor), decode; the reading gives them no value, so a misread sign here cannot be seen from the decode
