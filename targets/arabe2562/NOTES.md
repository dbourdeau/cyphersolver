# Paris, BnF Arabe 2562, ff. 54r-55v (catalogue 2562)

Status: in progress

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

## Not done / open

- No full transcription of the cipher runs yet (about 10 runs on f. 54v, 4 on f. 55r, f. 54r not transcribed).
- No frequency or index-of-coincidence run; no word hypothesis tested; no reading.
- Next: transcribe every run sign by sign from the 3418 px scan into `cipher_tokens.txt`, count signs, test whether the
  digits are abjad values or arbitrary letters, then crib on "dirham", "ma'" (water), "yawm" and the drug names near
  clear words.

## Remaining gaps

Whole cipher unread. No outside blocker: the scans are online and readable. Work remains to be done, not blocked.

## Escalation

Siblings/clear pages: other recipe leaves in the same miscellany not yet checked. Known keys: none matched yet.
Print/key rebuild: not attempted. Retry: transcription first.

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
