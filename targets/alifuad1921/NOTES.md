# alifuad1921: key B of the Ankara embassy letter cipher, Moscow 1921 (Polish intercepts, CAW I.301.8.658)

Status: decoded, not read (key recovered; 148 of 463 cipher words, 32%, read with nothing supplied, holes in most
sentences; not reviewed by a reader of Ottoman Turkish). Method: **key recovered from ciphertext-only**. Catalogue:
**7003** (and four sheets of the same report that are not in the catalogue). Relabelled on 12 Dec 2026 by the
maintainers from "read in part" to "decoded, not read"; the counts are unchanged.

## What the documents are

Ali Fuad Pasha (Ali Fuat Cebesoy), ambassador of the Grand National Assembly government of Ankara in Moscow, reported
to Ankara on his delegation's talks with Chicherin and with Stalin, People's Commissar of Nationalities, of 22-24
February 1921 (before the Treaty of Moscow of 16 March 1921). The report, numbered 4992 and signed in clear "tureckij
posol w moskwe ali fuad", went by radio in parts, each with a running word count. Polish radio intelligence copied
parts of it between 25 and 31 March 1921; the reception sheets are in the Central Military Archive
(CAW-WBH I.301.8.658, official PDFs preserved by the Internet Archive).

The five key-B sheets and how they map to the catalogue:

| document | CAW I.301.8.658 | Polish docket | running counts | catalogue | groups (measured) |
|---|---|---|---|---|---|
| B-0325 | part 1, PDF pp. 51, 53 | 25 Mar 1921 00:07 | 1150-1550 | not catalogued (new) | 426 |
| B-0327 | part 1, PDF pp. 66-74 | 27 Mar 1921 03:33 | 2400-3500 | not catalogued (new) | 1033 |
| 7003 | part 3, PDF pp. 63-69 (fols. 341-347; L.dz. 3839) | 26 Mar 1921 02:10 | 2750-3500 | **7003** | 797 |
| B-0330 | part 1, PDF pp. 29, 31 | 30 Mar 1921 22:58 | 3500-4000 | not catalogued (new) | 495 |
| B-0331 | part 1, PDF pp. 32-38 | 31 Mar 1921 01:47 | 4300-5300 (end, signature) | not catalogued (new) | 968 |

- **7003 is a second reception of the same text as 658/1 pp. 66-74** (B-0327), copied a day earlier (26 March; B-0327
  on 27 March), not a separate telegram: the two group streams align over 2750-3500 (1167 aligned positions, 637 with a full group in both copies, 496 of them equal; collation_B-0327_7003.tsv). The catalogue entry calls it a "Sevastopol cipher-office radiogram
  no. 53" in Russian; it is Ottoman Turkish, the embassy's report. The call signs on the sheets are TPS/TPZ and ASA.
- B-0325, B-0327, B-0330 and B-0331 are not in the catalogue or in `research/leads.json`; they are offered here as new
  documents of the same report. Counts 1-1150, 1550-2400 and 4000-4300 were not found in parts 1-3 of file 658.
- The same embassy traffic has two more keys recovered in the same work as **candidates**, not in this folder: key A
  (telegram 285 of 11 March 1921 = catalogue 6915, and telegrams of 24 and 27 March and 11-12 April) and key D
  (catalogue 6912 and 6913, 5 July 1921). They will follow in their own folders when vetted (one key, one folder). Craig
  Vander Galien posted the key A candidate on 28 December 2026 in
  [#1978](https://github.com/dbourdeau/cyphersolver/pull/1978), where yrasool had posted transcriptions of 6915 and of
  PDF pp. 18, 20, 22, 61 and 63 of part 1 (CC BY 4.0). It is still a candidate: every sheet was used in making it.
  In the same thread (28 December 2026) yrasool reports a blind fit that gives the same letter as the table for 74 to 85% of the groups of a
  telegram left out, and proposes 348 = ظ, which the table has no group for (*منتظر* in no. 2582, *ظننده‌یم* in no. 2244): probable, not yet
  confirmed by Craig. A blind fit of key D (6913, 6912) did not read.
  Also on 28 December 2026 yrasool posted a transcription of PDF pp. 74, 123 and 124 of part 1, made without the table in view (CC BY 4.0). The
  review applied the table to it: p. 74, 82 of 88 full groups have a value; p. 123, 135 of 152; p. 124 (tapes 9-11), 43 of 49. The review also
  found that these tapes of p. 124 are a second reception of the end of p. 123, not a further part: 36 of their 50 groups stand in the same order in
  groups 88-130 of p. 123 (at most 19 in 300 shuffles). So the numbers 2239 (p. 123) and 2326 (p. 124) are probably times of reception, like 0146
  on p. 74. No sheet of key A outside Craig's set is known yet. On 29 December 2026 yrasool offered to prepare the key A
  folder, `alifuad1921a` (catalogue 6915); the table goes in once Craig agrees to a licence.

## The system

A letter cipher over the Ottoman Turkish alphabet (Arabic script) in three-digit groups, digits 1-9 (0 does not
occur): one group per letter; two or three groups for the commonest letters (ا, ی, و, ن); **four groups for the word
divider** (127, 591, 625, 452); one group for the lam-alif ligature (لا, 739) and one for hamza (ء, 126: hamza, the
izafet after a vowel, the hamza seat, and the tanwin of تماماً). No code words, no syllabary, no nulls. Doubled
letters are written twice. The table is in `key_B.tsv` (42 groups, 33 letters and signs; ژ does not occur).

How the structure was found (lab, 11 Dec 2026): a letter model without a space failed on the real text (12 restarts,
12 keys) though it recovered planted text; "first two digits name the letter" was rejected (contact tables against
2,000 label shuffles, p = 0.0005), as was rotation of homophones; the commonest group 127 never recurs two positions
on (19 expected) and shares its neighbours with 591: word dividers with homophones.

## How the key was recovered (ciphertext only)

1. A 4-gram letter-and-space model of Ottoman Turkish in Arabic script, trained on about 190,000 characters of open
   text (UD Ottoman BOUN treebank, OpenITI print data), and simulated annealing over a many-to-one map from groups to
   letters, on the 2,543 key-B groups of the 55 values seen six or more times: 4 of 12 restarts reach the same key
   (-2.676 per character; the others -3.10 or worse).
2. Correction by reading: the lam-alif and hamza groups, ص ط ف ض in place of the model's guesses, second values,
   and 17 rare groups dropped as one-digit slips of common groups (the letter they would give changes with context).
3. Noise: the two receptions of counts 2750-3500 differ at 22% of the positions where both have a full group (141 of 637), mostly by one digit between neighbours
   in Morse (1-2, 2-3, ..., 8-9), so a single copy is wrong in about one group in nine. The readings mark every such
   place.

Nothing printed was used to recover the key or to read any counted word: the printed text of the report
(PRIOR_ART.md) was found after the key was recovered and the report read.

## Checks

| check | result |
|---|---|
| real groups shuffled, same solver | best -3.36 per character; no two restarts agree |
| planted Ottoman text in key B's shape (spaces, homophones, breaks, 11% noise), three seeds | 94.2%, 94.9%, 94.4% of characters recovered |
| held-out sheet (lab): key solved without B-0327, applied to it | 96.1% of its groups get the same letter as under the all-text key; -2.88 per character against -4.12 mean (best -3.52) for 200 permutations (`checks/heldout_B-0327.json`) |
| held-out sheet (cross-provider recovery): a second key, fitted separately without B-0330 and without 7003 | agrees with key B at 426 of 434 shared positions of B-0330 (2,350 of 2,404 over the four main sheets); in all three clashes the review prefers key B's values (126 ء, 739 لا, 829 خ) (`checks/review_keys.tsv`, `checks/review_agreement.tsv`, `checks/review_positions_B-0330.tsv`) |
| second reception of the same text (7003 against B-0327) | 1167 aligned positions, 637 with a full group in both copies, 496 of them equal; collation_B-0327_7003.tsv |
| printed text of the report, found afterwards | five passages compared with Cebesoy's memoir; the first and third agree most closely, the fourth shares only its framing (PRIOR_ART.md) |
| `docs/_validate.py` | underdetermined with `ar-mamluk`, the nearest model (no Ottoman Turkish model in `lang/`; letters folded to the Arabic alphabet): reading -3.502 per letter, random keys -5.057 (z 3.8), a key refitted to the shuffled text -3.199; the Arabic model cannot separate the reading from a fitted key on Ottoman text |

The cross-provider recovery (OpenAI GPT-6.3 Astra, 11 Dec 2026) was run inside this project with its own parser,
objective, optimizer and language model (bidirectional order-4 on the BOUN treebank only), and recorded its cold
readings before seeing the lab's keys and readings. It is an internal cross-check, **not an independent
verification** and not a reading review. It vetted key B and the principal readings of B-0325, B-0327 / 7003, B-0330
and B-0331, and asked for the corrections listed in `checks/review_edits.md`, which the readings carry.

## The readings

Four reading files, one per stretch of the report; B-0327 and 7003 are read together from both receptions:

| reading | documents | cipher words | holes | read share |
|---|---|---|---|---|
| `reading/B-0325.md` | B-0325 | 63 | 42 | 0.3333 |
| `reading/B-0327_7003.md` | B-0327, 7003 | 167 | 128 | 0.2335 |
| `reading/B-0330.md` | B-0330 | 82 | 42 | 0.4878 |
| `reading/B-0331.md` | B-0331 | 151 | 97 | 0.3576 |
| all | | 463 | 315 | 0.3197 |

Each `reading/*.md` has the Reading in Ottoman script, a Transliteration in modern Turkish letters and an English
Translation with the same holes. The Reading is the edited text aligned letter by letter to the key's output
(`decryption/*.txt`, unedited) and written with the letters the cipher writes; every departure is marked: `[x]` a
letter the key does not give for the group as received, `[-]` a received sign the reading leaves out, `[?word]` a
doubtful word, `[... N]` an unread stretch of N divider-separated runs, `/…/` interference (not counted), `·` after a
word an unread group taken as the divider. Count rule (`replay.py`): a word with any bracket is a hole.

For B-0327 and 7003 the reading follows `collation_B-0327_7003.tsv`: a letter counts as given when either copy gives
it and the other gives no other letter there; where the copies give different letters the reading marks the one it
takes; a group found in one copy only, inside the stretch both cover, is optional and is marked when the reading uses
it.

What the report says (summaries in `profile.json`): the delegation showed Chicherin the letter Mdivani had written to
Kâzım Karabekir Pasha; the Soviet side had to sign a trade agreement with Britain and could not make an alliance;
Gümrü would be evacuated, delayed by the shortage of rolling stock; "yesterday we saw Stalin": no alliance because of
the trade treaty with England, whose purpose is to set France against England and America and to break their
alliance; money, arms and men(?) promised at once; the frontiers of the National Pact in the counter-proposals; the
Armenian question ("you have eaten up the Armenians ... let us know by when you will finish the meal"); a second
talk with Chicherin, military matters to be settled within two days by the War Commissariat and the High Command; a
conference of the Muslim governments of the East; Krasin; Ali Fuad's view that Russian aid must be made real and that
Ankara should not give in to the English.

The wording of the remark about the Armenians, its speaker and tone, and the imperative "go on eating" are not
certain (a damaged group); the French clause of B-0325 is not read; the number of the last item of B-0331 is not read.

## Transcription doubts

Every group the two transcription witnesses read differently (trailing `*`) and every group read only in part was looked up on the scan (`data/099` page bands of the official PDFs) by a second model (Claude Opus 5.5) on 12 Dec 2026: 101 groups; 51 partly legible, 43 as transcribed, 7 corrected. Groups the Polish operator marked as not received (a bare `?`) are not doubts of reading and are not listed. Corrections are applied in `transcription/` (the original token is in the list); the decode column says what the group gives under key B.

- 265* (B-0325, PDF p. 51, line 1: 124 463 425 327 [265*]) - read: 265; checked: image, decode (ك); as transcribed: 2, 6 and 5 clear; 5 carries its usual flag.
- 9?? (B-0325, PDF p. 51, line 2: [9??] 359 935 834 463) - read: 9??; checked: image, decode (not a full group); partly legible: Written "9" followed by two dots marking unreceived digits.
- 327* (B-0325, PDF p. 51, line 7: 723 127 421 326 [327*] 216 265 326 127) - read: 3?7; checked: image, decode (ه); partly legible: Middle digit lies under the red crayon loop; visible head hook and descending tail fit this hand's 2, which looks much like its 9; cannot exclude 9.
- 591* (B-0325, PDF p. 51, line 14: [591*] 216 729 359 462) - read: ?91; checked: image, decode (word divider); partly legible: First digit lost at the left edge of the scan; only a short top stroke survives (fits a 5 flag). The 9 is retraced darker. Same line: the last two groups 127 935 are struck through on the sheet (transcription line 14 shows them as live).
- ?45* (B-0325, PDF p. 51, line 15: [?45*] 249 723 421 127) - read: ~?45~; checked: image, decode (not a full group); partly legible: STRUCK THROUGH: the run ?45 249 723 421 127 345 654 opening this line is cancelled with three horizontal lines (as are 127 935 ending line 14); the operator rewrote 249 723 421 127 345 654 on line 16. Transcription line 15 keeps them unmarked. First digit under the strike lines, a vertical stroke (possibly 1).
- ??7 (B-0325, PDF p. 51, line 18: 226 463 425 327 [??7] ? ? ? 159) - read: ??7; checked: image, decode (not a full group); partly legible: Written "..7": two dots for missed digits, then a 7; followed by three written ? and 1.59.
- 265* (B-0325, PDF p. 51, line 19: 425 935 573 935 [265*] 216 935 127 216) - read: 265; checked: image, decode (ك); as transcribed: Clear; a short brown fibre or mark crosses the 6/5 junction.
- 225* (B-0325, PDF p. 51, line 21: 799 359 723 345 [225*] 925 572) - read: ?25; checked: image, decode (not a key value); partly legible: First digit has a closed head loop like a 9 but an entry or foot stroke like this hand's 2; the following 925 shows a plainer 9. 2 or 9.
- ??9 (B-0325, PDF p. 51, line 22: 591 723 425 ? [??9] 345 463 935) - read: ??9; checked: image, decode (not a full group); partly legible: Written "..9": two dots for missed digits, then a 9.
- 327* (B-0325, PDF p. 51, line 23: 216 463 326 425 [327*]) - read: 327; checked: image, decode (ه); as transcribed: 7 has this hand's top hook, crossbar and descender (descender runs into the pencil folio number 671 below).
- 756* (B-0325, PDF p. 53, line 2: 683 654 226 829 [756*]) - read: 756; checked: image, decode (ظ); as transcribed: The bar over the 6 is the 5's flag running into it, as elsewhere on the sheet.
- 72? (B-0325, PDF p. 53, line 14: 729 591 326 [72?] 463 {tut} #1550 {sl}) - read: 72?; checked: image, decode (not a full group); partly legible: Written "72." with a dot for the missed third digit.
- 651* (7003, PDF p. 63, line 7: 935 329 327 425 [651*] 451* 345 176 834) - read: 651; checked: image, decode (not a key value); as transcribed: Last stroke is a short 1 (this hand's 7 has a long f-like descender); the bar on top is the 5's flag joining it.
- 451* (7003, PDF p. 63, line 7: 329 327 425 651* [451*] 345 176 834) - read: 451; checked: image, decode (not a key value); as transcribed: Same 5-flag plus short 1 form as the preceding 651.
- 35 (7003, PDF p. 63, line 9: 689 {tut} #280 {ost} [35] 326 355 127) - read: 35; checked: image, decode (not a full group); as transcribed: Only two digits written; no dot or gap mark.
- 3415 (7003, PDF p. 63, line 12: 176 329 [3415] 345 316 935 327) - read: 3415; checked: image, decode (not a full group); as transcribed: Four digits clearly written.
- 339* (7003, PDF p. 63, line 12: 935 327 127 935 [339*]) - read: 339; checked: image, decode (not a key value); as transcribed: Faint pencil at the right edge; first digit has a top bowl bulging right (3), no 5 flag.
- 9?? (7003, PDF p. 64, line 3: 425 126 891 176 [9??] 355 326) - read: 9??; checked: image, decode (not a full group); partly legible: Written "9.." with two dots for missed digits.
- 78* (7003, PDF p. 64, line 10: 317 321 265 217 [78*] 625 26*) - read: 7?; checked: image, decode (not a full group); partly legible: Two digits only. The second has a closed head and bottom loop entered by the 7's crossbar: 3 or 8.
- 26* (7003, PDF p. 64, line 10: 265 217 78* 625 [26*]) - read: 26; checked: image, decode (not a full group); as transcribed: Two digits only; the diagonal through the 6 is this hand's normal 2-6 ligature (same as in 326).
- 27 (7003, PDF p. 65, line 3: 452 834 421 652 [27] 345 124 325 523*) - read: 27; checked: image, decode (not a full group); as transcribed: Two digits only.
- 523* (7003, PDF p. 65, line 3: 27 345 124 325 [523*]) - read: 5??; checked: image, decode (not a key value); partly legible: After the 5 (flag joined) a looped glyph like an 8 or a retraced 2, then a curl like a 2 or 3; cannot settle.
- 463* (7003, PDF p. 65, line 4: 127 345 729 739 [463*] 127 723 329 {tut}) - read: 463; checked: image, decode (ن); as transcribed: Middle digit heavily retraced in darker pencil; final form reads 6. Last digit has the upper bowl of a 3, not this hand's 5.
- 723* (7003, PDF p. 65, line 6: 352 [723*] 127 829 344 684) - read: 72?; checked: image, decode (م); partly legible: Last digit is B-shaped: the 2's exit stroke closes it on the left and the lower bowl returns to it. 3 or 8.
- 123* (7003, PDF p. 65, line 7: 723 625 345 176 [123*] 264 325 326 127) - read: 12?; checked: image, decode (not a key value); partly legible: Last digit has a small upper loop to the right and a lower loop closed on the left, like this hand's 8 in 538/829, but could be a ligatured 3. 3 or 8.
- 463* (7003, PDF p. 65, line 10: 359 176 126 425 [463*]) - read: 46?; checked: image, decode (ن); partly legible: At the right edge. Last digit: rising top stroke from the 6 and a lower bowl, no separate flag visible. 3 or 5.
- 91 (7003, PDF p. 65, line 11: 935 316 127 729 [91] 345 463) - read: 91; checked: image, decode (not a full group); as transcribed: Two digits only.
- 435* (7003, PDF p. 65, line 13: 345 345 421 453 [435*] 0571 249 345 326) - read: 935; checked: image, decode (ی); corrected: First digit has a closed head loop like this hand's 9 (compare 935 elsewhere), unlike the open-topped 4 of 453 just before it.
- 0571 (7003, PDF p. 65, line 13: 345 421 453 435* [0571] 249 345 326) - read: 0571; checked: image, decode (not a full group); as transcribed: Four characters 0, 5, 7, 1 as written; a dot stands between 935 and this group.
- 33 (7003, PDF p. 66, line 3: 176 116 [33] 935 473 345 684) - read: 33; checked: image, decode (not a full group); as transcribed: Two digits only.
- 4?8 (7003, PDF p. 66, line 6: 723 175 345 723 [4?8] 327 684 651 127) - read: 4?8; checked: image, decode (not a full group); partly legible: The operator wrote a question mark between the 4 and the 8.
- 12 (7003, PDF p. 66, line 8: 327 329 265 659 [12] 327 326 683 935) - read: 12; checked: image, decode (not a full group); as transcribed: Two digits only.
- 623* (7003, PDF p. 66, line 9: 463 [623*] 176 729 421 135) - read: 6?3; checked: image, decode (not a key value); partly legible: Middle digit heavily retraced (dark blob): 2 or 8.
- 33 (7003, PDF p. 66, line 9: 729 421 135 127 [33] 784 176 723) - read: 33; checked: image, decode (not a full group); as transcribed: Two digits only; first 3 has a long tail; a small mark precedes the group.
- 786* (7003, PDF p. 66, line 11: 135 [786*] 262 89 245 935) - read: 186; checked: image, decode (not a key value); corrected: First digit is a short plain stroke (this hand's 1), with no 7 top bar and no long 7 descender; a brown paper stain sits just left of it.
- 89 (7003, PDF p. 66, line 11: 135 786* 262 [89] 245 935 329 829) - read: 89; checked: image, decode (not a full group); as transcribed: Two digits only.
- 729* (7003, PDF p. 66, line 12: 721 423 421 124 [729*]) - read: 729; checked: image, decode (و); as transcribed: 2 in the e-form and 9 in the a-form, as in 329 elsewhere on the sheet.
- 729* (7003, PDF p. 66, line 13: 263 689 581 345 [729*] 825 463 127 249) - read: 729; checked: image, decode (و); as transcribed: Small closed loop at the left end of the 7's top bar (possible correction); the 7 itself is clear.
- 739* (7003, PDF p. 66, line 14: 327 127 354 739 [739*] 38 127 729) - read: 73?; checked: image, decode (لا); partly legible: Last digit is open at the top like the 4 in 354 on the same line, but a 9 with an open head is possible. 4 or 9.
- 38 (7003, PDF p. 66, line 14: 127 354 739 739* [38] 127 729) - read: ?8; checked: image, decode (not a full group); partly legible: Two digits. First glyph is a 3 with a long 7-like descender through it (3 and 7 superimposed, one corrected to the other). 8 clear.
- ?91 (7003, PDF p. 67, line 1: [?91] 345 463 734 365) - read: ?91; checked: image, decode (not a full group); partly legible: The operator wrote a question mark, then 91.
- 23 (7003, PDF p. 67, line 2: 421 428 326 127 [23] 175) - read: 23; checked: image, decode (not a full group); as transcribed: Two digits only.
- 699* (7003, PDF p. 67, line 5: 684 316 327 329 [699*] 127) - read: 699; checked: image, decode (not a key value); as transcribed: Middle 9 heavily retraced; reads 9.
- 725* (7003, PDF p. 67, line 7: 227 225 463 345 [725*] 327 554 463 935) - read: 72?; checked: image, decode (not a key value); partly legible: Last digit has no flag (other 5s on the line carry one) and no upper bowl (this hand's 3 has one). 3 or 5.
- 297* (7003, PDF p. 67, line 9: 326 489 [297*] {tut} #3300 {sł} 262) - read: 297; checked: image, decode (not a key value); as transcribed: First digit retraced darker; its form (looped top, base going right) matches this hand's 2.
- 72 (7003, PDF p. 67, line 9: {tut} #3300 {sł} 262 [72] 463 265) - read: 72; checked: image, decode (not a full group); as transcribed: Two digits only.
- 42 (7003, PDF p. 67, line 10: 345 729 463 463 [42] 327 217 729) - read: 42; checked: image, decode (not a full group); as transcribed: Two digits only.
- 351* (7003, PDF p. 69, line 2: 265 [351*] 674 689 127 345) - read: 351; checked: image, decode (not a key value); as transcribed: The 5's flag runs into the top of a short 1, so it looks like 357; this hand's 7 descends well below the line.
- 684* (7003, PDF p. 69, line 7: 321 425 327 216 [684*] 729) - read: 684; checked: image, decode (ی); as transcribed: Last digit is an open 4 without the long 7 descender.
- 26 (7003, PDF p. 69, line 12: 216 684 572 [26] 127 723 359 176) - read: 26; checked: image, decode (not a full group); as transcribed: Two digits only.
- 263* (7003, PDF p. 69, line 14: 258 415 684 732 [263*] 591 723 935) - read: ?63; checked: image, decode (چ); partly legible: First digit faint inside a water stain; visible top hook and descending curve fit 2, base not visible. Two dots follow the group before 591 (possible missed-group marker).
- 895* (B-0327, PDF p. 66, line 2: 723 463 659 176 [895*] 463 127 823) - read: 895; checked: image, decode (not a key value); as transcribed: Faint. Middle digit has a closed head and straight tail (9), not this hand's 2 with its looped foot. A dot precedes the group.
- 345* (B-0327, PDF p. 66, line 3: 175 897 327 [345*] 327 625 723 729) - read: 3?5; checked: image, decode (ا); partly legible: Red crayon line crosses the group. Middle digit: stem with a short stroke to its left, fits 4; 7 not excluded.
- 725* (B-0327, PDF p. 66, line 4: 463 935 [725*] 652 216 935 421) - read: ?25; checked: image, decode (not a key value); partly legible: First digit is a long stroke with only a faint trace of a top bar: 7 likely, 1 not excluded.
- 378* (B-0327, PDF p. 66, line 7: 127 896 425 327 [378*] 723 789 935 425) - read: ?78; checked: image, decode (not a key value); partly legible: First digit very faint (only a lower curve visible).
- 4323 (B-0327, PDF p. 66, line 14: 463 {tut} #2500 {sl} [4323] 124 896 463 321) - read: 4323; checked: image, decode (not a full group); as transcribed: Four digits; the last 3 is written heavily (possibly a correction).
- 425* (B-0327, PDF p. 66, line 14: 124 896 463 321 [425*] 321) - read: 425; checked: image, decode (د); as transcribed: Clear; written above the line level near the right edge.
- 569* (B-0327, PDF p. 66, line 16: 623 216 326 591 [569*] 326 729 326) - read: 569; checked: image, decode (ض); as transcribed: Faint; the bar over the 6 is the 5's flag.
- 519* (B-0327, PDF p. 68, line 3: 425 265 127 719 [519*] 723 723 175 127) - read: 519; checked: image, decode (not a key value); as transcribed: The 5's flag runs into the top of the 1, so it looks like 579; no crossbar or descender of this hand's 7 (compare 573, 719 on the same sheet and 651/351 on p.70); dot above right of the 1.
- 359* (B-0327, PDF p. 68, line 23: [359*] 935 463 127 463) - read: ?59; checked: image, decode (ل); partly legible: First digit faded at the left margin; only a faint lower curve.
- 651* (B-0327, PDF p. 70, line 8: 175 897 [651*] 429 935 327 127) - read: 651; checked: image, decode (not a key value); as transcribed: The 5's flag joins a 1 (dot above right); no 7 crossbar or descender.
- 723* (B-0327, PDF p. 70, line 16: 729 739 463 127 [723*]) - read: 723; checked: image, decode (م); as transcribed: First digit has this hand's 7 form (top hook and crossing stroke).
- 351* (B-0327, PDF p. 70, line 17: #3000 {sl)} 345 425 [351*] 327 935 659 591) - read: 351; checked: image, decode (not a key value); as transcribed: Same 5-flag plus dotted 1 form as 651 on this page.
- 83? (B-0327, PDF p. 70, line 23: 265 127 345 176 [83?]) - read: 83?; checked: image, decode (not a full group); partly legible: Third digit cut off at the right edge; only a short stroke visible.
- ??1 (B-0327, PDF p. 72, line 10: 463 349 127 GAP [??1] 345 316 425 897) - read: ??1; checked: image, decode (not a full group); partly legible: Written "..1" (two dots for missed digits) after przeszkoda.
- 327* (B-0327, PDF p. 72, line 11: 125 463 344 723 [327*]) - read: 327; checked: image, decode (ه); as transcribed: Faint but clear; a dot precedes the group.
- 554* (B-0327, PDF p. 72, line 12: [554*] 463 935 126 478) - read: 5?4; checked: image, decode (not a key value); partly legible: Middle digit reads like a 3 (upper curve, no flag of its own); a 5 drawn from the first 5's flag cannot be excluded. 3 or 5.
- 4?? (B-0327, PDF p. 72, line 16: [4??] GAP 935 574 674) - read: 4??; checked: image, decode (not a full group); partly legible: Written "4.." then przeszk.
- 723* (B-0327, PDF p. 72, line 20: 127 [723*] 389 745 118 359) - read: 723; checked: image, decode (م); as transcribed: Clear.
- 569* (B-0327, PDF p. 72, line 24: [569*] 684 654 935 127) - read: ?69; checked: image, decode (ض); partly legible: First digit in the dark margin shadow; visible vertical stroke and top flag joining the 6 fit a 5.
- 729* (B-0330, PDF p. 29, line 3: 684 127 564 [729*] 835 359 425 265) - read: 72?; checked: image, decode (و); partly legible: Last digit: top bar with a short hook, no closed loop and no crossbar. 7 or 9.
- 4?2 (B-0330, PDF p. 29, line 7: ? 326 723 [4?2] 654 176 787 463) - read: 4?2; checked: image, decode (not a full group); partly legible: Written "4.2" with a dot for the missed middle digit.
- 725* (B-0330, PDF p. 29, line 12: 309 [725*] 689 327 425 347) - read: 723; checked: image, decode (م); corrected: Last digit has no flag, while every 5 on this sheet carries a heavy flag; its form matches the 3 of 683/723 in this hand. (Note: the first group of the line is written 309 with a 0.)
- 345* (B-0330, PDF p. 29, line 12: 591 654 689 127 [345*]) - read: 345; checked: image, decode (ا); as transcribed: Faint; middle digit 4.
- ??8 (B-0330, PDF p. 29, line 15: 127 835 684 265 [??8] 591*) - read: ??8; checked: image, decode (not a full group); partly legible: Written "..8" (first dot heavy).
- 591* (B-0330, PDF p. 29, line 15: 835 684 265 ??8 [591*]) - read: 5?1; checked: image, decode (word divider); partly legible: Strokes broken and dotted (rubbed or retraced); middle digit 9 or 7.
- 425* (B-0330, PDF p. 29, line 23: 834 265 326 363 [425*]) - read: 925; checked: image, decode (not a key value); corrected: First digit has a closed head loop and tail like the 9 of 925/935 in this hand, not the angular open-topped 4 of 425.
- 7?? (B-0330, PDF p. 29, line 24: 327 [7??] ? 345 729 359) - read: 7??; checked: image, decode (not a full group); partly legible: Written "7.." then a written ?.
- 655* (B-0330, PDF p. 29, line 26: [655*]) - read: none; checked: image, decode (not a full group); corrected: Not a cipher group: grey-pencil archive folio number 655, struck through, below the last line (p.31 has 656 and p.32 has 657 in the same position). Should be dropped. The last cipher group of the line above, 653, has its final digit retraced.
- 685* (B-0330, PDF p. 31, line 2: 127 729 729 129 [685*] 345 935 887) - read: 683; checked: image, decode (ش); corrected: Last digit matches the 3 of a clear 683 on this sheet and has no flag, while this hand's 5 always carries a heavy flag.
- 9?? (B-0330, PDF p. 31, line 10: 127 897 834 265 [9??]) - read: 9??; checked: image, decode (not a full group); partly legible: Written "9.." at line end.
- 897* (B-0330, PDF p. 31, line 19: 127 421 729 723 [897*]) - read: 8?7; checked: image, decode (ا); partly legible: Middle stroke curves at the top without a closed loop: an open 9 most likely; 1 or 7 not excluded.
- 26? (B-0330, PDF p. 31, line 20: 421 329 327 127 [26?]) - read: 26?; checked: image, decode (not a full group); partly legible: Written "26." at line end.
- 35? (B-0330, PDF p. 31, line 23: 226 723 935 127 [35?] GAP) - read: 35?; checked: image, decode (not a full group); partly legible: Written "35." then przeszkoda.
- 267* (B-0331, PDF p. 32, line 9: 345 321 442 723 [267*] 173) - read: 267; checked: image, decode (not a key value); as transcribed: Middle 6 with tall stem and small bottom loop.
- 6?9 (B-0331, PDF p. 32, line 11: [6?9] ? ? 317 265) - read: 6?9; checked: image, decode (not a full group); partly legible: Written "6.9".
- 657* (B-0331, PDF p. 32, line 26: [657*]) - read: none; checked: image, decode (not a full group); corrected: Not a cipher group: grey-pencil archive folio number 657, struck through, at the bottom right of the sheet (same as 655 on p.29). Should be dropped.
- 82? (B-0331, PDF p. 34, line 8: 327 264 [82?] ? 729* 124 897) - read: 82?; checked: image, decode (not a full group); partly legible: Written "82." then a written ?.
- 729* (B-0331, PDF p. 34, line 8: 327 264 82? ? [729*] 124 897 935 897) - read: 729; checked: image, decode (و); as transcribed: A brown (non-pencil) stroke crosses the 9's tail and makes it look like 8; the pencil glyph is a 9.
- 379* (B-0331, PDF p. 34, line 11: 935 [379*] 359 326 491 ?) - read: ~3?9~; checked: image, decode (not a key value); partly legible: STRUCK THROUGH with two horizontal lines, followed by 359; transcription keeps it as a live group. Middle digit likely 7.
- 3?6 (B-0331, PDF p. 34, line 11: ? ? ? 358 [3?6] 42?) - read: 3?6; checked: image, decode (not a full group); partly legible: Written "3.6".
- 42? (B-0331, PDF p. 34, line 11: ? ? 358 3?6 [42?]) - read: 42?; checked: image, decode (not a full group); partly legible: Written "42." at line end.
- 8?3 (B-0331, PDF p. 34, line 20: [8?3] 359 327 625 216) - read: 8?3; checked: image, decode (not a full group); partly legible: Written "8.3".
- 756* (B-0331, PDF p. 34, line 22: 935 729 326 591 [756*] 321 463 425 327) - read: 756; checked: image, decode (ظ); as transcribed: The bar over the 6 is the 5's flag.
- 57? (B-0331, PDF p. 34, line 26: 897 425 935 [57?] ? ?27 345 935) - read: 57?; checked: image, decode (not a full group); partly legible: Written "57."; a faint horizontal line (crease) crosses the line, not a strike.
- ?27 (B-0331, PDF p. 34, line 26: 425 935 57? ? [?27] 345 935 263 729) - read: ?27; checked: image, decode (not a full group); partly legible: Written ".27".
- 7 (B-0331, PDF p. 36, line 10: 345 326 531 345 [7] 935) - read: ?; checked: image, decode (not a full group); partly legible: A single z-shaped glyph (top bar, middle bar, curved base) before 935: a crossed 7 without its usual descender, or a cancelled 3; not a group.
- 1?3 (B-0331, PDF p. 36, line 13: [1?3] 321 329 329 421) - read: 1?3; checked: image, decode (not a full group); partly legible: Written "1.3".
- 189* (B-0331, PDF p. 36, line 16: 463 424 327 935 [189*] 127 723 174 327) - read: 189; checked: image, decode (not a key value); as transcribed: Clear: dotted 1, 8, 9.
- 9?? (B-0331, PDF p. 36, line 19: 321 445 226 603 [9??] 324) - read: 9??; checked: image, decode (not a full group); partly legible: Written "9..". (The preceding group is written 603 with a 0.)
- 9?? (B-0331, PDF p. 36, line 22: 263 ? 265 326 [9??] ? 723) - read: 9??; checked: image, decode (not a full group); partly legible: Written "9..".

Found in the same check and applied in `transcription/` (with the two running counts of 7003 p. 64, 285 and 295 written after "tut" like #275 and #280, which the first transcription had as groups):
- 285 (7003, PDF p. 64) - read: running count 2850 (not a cipher group); checked: image, decode (not read); on the scan the line after "tut" begins "285 0=": the running count 2850 and the operator's "=", as #275 and #280 on p. 63
- 295 (7003, PDF p. 64) - read: running count 2950 (not a cipher group); checked: image, decode (not read); on the scan "tut 295" ends the line and the next begins "osl" (0 sl): the running count 2950
- 127 935 (B-0325, PDF p. 51) - read: struck through (removed from the cipher text); checked: image, decode (not read); scan check (D004 note): the last two groups of the line are struck through on the sheet
- ?45* 249 723 421 127 345 654 (B-0325, PDF p. 51) - read: struck through (removed from the cipher text); checked: image, decode (not read); scan check D005: the run is cancelled with three lines; the operator rewrote 249 723 421 127 345 654 on the next line
- 379* (B-0331, PDF p. 34) - read: struck through (removed from the cipher text); checked: image, decode (not read); scan check D118: struck through with two lines
- 655* (B-0330, PDF p. 29) - read: archive folio number, not a cipher group; checked: image, decode (not read); scan check D097: the archive's grey-pencil folio number
- 657* (B-0331, PDF p. 32) - read: archive folio number, not a cipher group; checked: image, decode (not read); scan check D113: the archive's grey-pencil folio number
- 435* (7003, PDF p. 65) - read: 935; checked: image, decode (ی); scan check D032: closed head loop of this hand's 9
- 786* (7003, PDF p. 66) - read: 186; checked: image, decode (not a key value); scan check D039: plain short 1 stroke, no 7 bar or descender
- 725* (B-0330, PDF p. 29) - read: 723; checked: image, decode (م); scan check D090: no flag, every 5 on this sheet is flagged
- 425* (B-0330, PDF p. 29) - read: 925; checked: image, decode (not a key value); scan check D094: closed head loop and tail of this hand's 9
- 685* (B-0330, PDF p. 31) - read: 683; checked: image, decode (ش); scan check D098: no flag; matches a clear 683 on the sheet

## Remaining gaps

- Reception errors in every sheet (the bracketed letters and `[-]` marks; about one group in nine of a single copy is not the group sent) - blocker: needs-physical-access; only one copy survives for B-0325, B-0330, B-0331 and counts 2400-2750, and the clear text exists only in print and in archives that are not online (the full memoir, Cebesoy 1955 / 1982 pp. 175-185; the Ankara copies printed by Aslan and Toker 2015; the Turkish archive originals).
- Stretches not received by the Polish operators (interference marked on the sheets, e.g. 94 groups on B-0330) - blocker: illegible; never written down, and for 2750-3500 the other reception covers part of them.
- Doubtful words and the restorations from the printed parallel (insanca, sözüne, devam; the imperative of B-0330) - blocker: needs-physical-access; only the printed pages or the originals decide them.
- Counts 1-1150, 1550-2400 and 4000-4300 of the report - blocker: needs-physical-access; not among the intercepts of CAW 658 parts 1-3 (all pages triaged); other Polish files of 1921 or TNA HW 12 would have to be searched in the archive.

## Escalation

- [x] siblings: the leaves around every key-B sheet were opened; all of file 658 (parts 1-3, 456 pages) and 954 pages of seven local CAW volumes were triaged for more sheets of this traffic; the second reception of counts 2750-3500 (7003) was found and is collated with B-0327; no other key-B sheet exists there. Not in DECODE.
- [x] clear-pages: the clear words on the sheets (headings, call signs, running counts, the signature "tureckij posol w moskwe ali fuad nr 4992") are transcribed; no Polish decipherment of this traffic was found in file 658 (the Polish decrypts in parts 2-3 are of Soviet traffic in another system, with the digit 0).
- [x] known-keys: keys A (March-April 1921) and D (July 1921) of the same embassy were recovered in the same work and compared with key B: no digit permutation, place order or added constant maps one table onto another, and the common groups of each key differ. No printed key of this cipher is known (PRIOR_ART.md).
- [x] print: Cebesoy, Moskova Hâtıraları (1955; 48 Google Books feed queries), Salın's thesis quoting the Ankara copy printed by Aslan and Toker (2015); Tomokiyo (Cryptiana), Lasry's papers and ww1ciphers.com, DECODE, HCPortal, Zenodo, GitHub, Cyphersolver; the full printed pages could not be reached (snippets only; the 2015 edition is not online).
- [x] key-rebuild: the key was rebuilt by a second solver of another provider without B-0330 and 7003 (agreement 426 of 434 on B-0330); its extra assignments (491, 581 and others one digit from common groups) were checked and not adopted; the rare groups of the lab's first key were tested and dropped as one-digit slips.
- [x] retry: every group that is not a key value was retried as a one-digit slip of a key group with a noise-aware decoder (`[x]` proposals in the readings, never counted); the two receptions of 2750-3500 were collated position by position; the doubtful groups were checked on the scans (Transcription doubts).

## Files

- `transcription/<doc>.txt`: the cipher as written, line by line, with clear words, counts and interference marks;
  `ciphertext/<doc>.txt`: the groups only (length counts).
- `decryption/<doc>.txt`: key B applied group by group, nothing corrected.
- `collation_B-0327_7003.tsv`: the two receptions aligned.
- `reading/<entry>.md`: Reading, Transliteration, Translation.
- `key_B.tsv`: the key with counts, grades and the review's notes; `validation.tsv`: every group with its key value.
- `replay.py`: the adapter for `docs/_replay.py`; run alone it recounts the readings against `profile.json`.
- `checks/`: the held-out test of the lab, the cross-provider comparison tables, the edition files the readings were
  aligned from (`edition_*.txt`) and the list of the review's changes (`review_edits.md`); see `checks/README.md`.
- `SHA256SUMS`: hashes of the data files (CR stripped before hashing; `.gitattributes` marks them `-text`).

## Credits

- Craig Vander Galien (`vandergalien`): solution (key recovered, transcription, readings, translation), AI-assisted.
- Daniel Bourdeau (`bourdeau`): new cipher, catalogue 7003 (sweep of CAW I.301.8.658, 8 Dec 2026).
- Ali Fuat Cebesoy (`cebesoy`): prior solution in the sense of the printed clear text of the report (*Moskova
  Hâtıraları*, 1955), found after the decipherment. Çiğdem Aslan and Mustafa Toker's edition (2015) and Çağdaş Taylan
  Salın's thesis (2020) are cited in PRIOR_ART.md.
- Language data: UD Ottoman Turkish BOUN treebank (Özateş et al., CC BY-SA 4.0); OpenITI.

## AI disclosure

The work was done with AI models under Craig Vander Galien's direction; he is responsible for it. Transcription
witnesses: Google Gemini 4 Neon and OpenAI GPT-6.2 Sol. Merging, structure tests, the solver and its controls, the key
recovery, the readings and translations: Anthropic Claude Fable 5.2. Separate cold recovery of key B and review of
the readings (cross-provider, inside the project): OpenAI GPT-6.3 Astra. Scan check of the doubtful groups, the
prior-art sweep of 12 December, the alignment and marking of the readings, the transliterations and this folder:
Anthropic Claude Opus 5.5. No reader of Ottoman Turkish outside the project has checked the readings, and no human
palaeographer has checked the transcription.
