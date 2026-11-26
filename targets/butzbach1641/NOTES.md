# butzbach1641: numeric cipher sheet in HStAD D 4 Nr. 76/6 (Landgraf Philipp of Hesse-Butzbach, "Varia")

Status: read in part, with the key found in the same file (read with known key). 98 of 124 words sure = 79.0 % (95 on 17 Nov 2026; 97 after the blind shape check of 18 Nov 2026; "mittwoch" made sure by the blind shape check of 25 Nov 2026). Verso (a second letter, on the private colour scan of 25 Nov 2026): 82 of 113 words sure = 72.6 %, read in part (`verso/reading.md`).

## Source

Hessisches Staatsarchiv Darmstadt (HStAD), D 4 Nr. 76/6 (Arcinsys he:v5549727, "Varia", 1641; record in
`research/sweep_2026-11_german_portals_2/arcinsys_detail.json`). Digitised microfilm via Deutsche Digitale Bibliothek /
Archivportal-D (IIIF):
- cipher sheet: view 13 (film frame 0416), IIIF image `c7eca322-4298-457d-a7d9-dc7b23f8283c`; the sheet is written
  sideways (turn 90 degrees clockwise);
- key strip: view 11 (film frame 0414), IIIF image `c4df6eac-a485-4535-abb1-e323b26fbc60`, small strip lower left.

No image is included here. The IIIF `full/max` is capped at 2500 px; region requests at full resolution (3500 x 2544)
work and were used for the crops.

New scan: on 25 Nov 2026 HStA Darmstadt sent Brice Dudout a new colour scan of view 13 and of its verso (two TIFFs of
about 5700 x 7700 px, received as mirror images), for private study. It is not public, not included and was not seen
here. The reading counted in this folder is still the microfilm reading; the blind check of 25 Nov 2026 was answered on
the new scan, and Brice Dudout's re-reading of it (with the verso, a second letter in the same cipher) is to come in a
separate pull request. What it gives is known here only from his comment on PR #781.

The verso is now in this folder (`verso/`, below). Reference of the new scan: Hessisches Staatsarchiv Darmstadt, D 4 Nr. 76/6,
colour photographs of the sheet of view 13, recto and verso, made by the archive's Fotowerkstatt and sent on 25 Nov 2026 (two TIFF
files, 5733 x 7721 px for the recto and 5713 x 7676 px for the verso once flipped, 762 dpi, 16-bit RGB). Conditions: free new
photography for private study, granted by Dr. Rainer Maaß; the images are not shared and are not in the repository. Analysis of
the images with an AI assistant was not raised with the archive (see CONTRIBUTING, conditions of use of the images).

Date: 1641 (file), 1633/34 suggested by Brice Dudout, not checked. The file is dated by a 1641 almanac it contains, but
it is a collection of ciphers (it also holds a "Union" alphabet of 1618-1620 and items of Ludwig V, d. 1626). The content
(Philippsburg blockaded, Imperial and Spanish troops at Saverne, relief promised before New Year) would fit winter
1633/34; the military events have not been checked. On the new scan, as reported by Brice Dudout (PR #781, not seen
here), the end of line 29 and line 30 of the sheet (here slip S1 and line 28; `reading.md`, blind shape check on the new
scan) give the place and date: Hagenau, 22 December, with no year written; "decembris" probable (the cipher has "decemmris") and the sign after it unresolved. This is not
in this folder's transcription. Brice Dudout's comment on PR #781 words it as line 29 and the slips, lines 30-31; this
folder follows `reading.md`. Slip S2 ("meines ‹398› ‹sammigerku…›") is not the date.

## The piece

A loose sheet, about 28 lines and two small pasted slips: two-digit numbers run together, words separated by dots,
`||` at line breaks inside a word. Not the vowel-sign key (a e i o u h) on the sheet lying above it on the same view.
Microfilm, black and white; a blot and a hole with a pasted slip affect lines 1, 7-8, 20, 24 and 26-28.

## Key (`key.tsv`)

From the strip on view 11: a=11 b=12 c=13 d=14 e=15 f=16 g=17 h=18 i=19 k=20 l=21 m=22 n=23 o=24 p=25 q=26 r=27 s=28
t=29 u=30 w=31 x=32 y=33 z=34 (24 letters; v written u, j written i). No key recovery, so no held-out measure; the key
was checked on the whole sheet: of 682 numbers read, 667 (97.8 %) fall in 11-34 and the result is continuous German.
Off the strip: 39 (10 times) behaves as a second u (und, zu, uff, zum), 38 (4 times) as a second o (sollicitirt, alhero,
noch, bishero); one 398 on a slip is unresolved. An overbar doubles a letter.

## Files

| file | content |
|---|---|
| `transcription/pass1.txt` | pass 1, full, on crops `p1` (French notes, as written) |
| `transcription/pass2.txt` | pass 2 on other crops (bands x3, single lines x4); lists only the lines it read differently or resolved (French notes, as written) |
| `transcription/digits_arbitrated.txt` | arbitrated digits, one manuscript line per line, settled on the image |
| `transcription/pass_differences.md` | the two passes and the arbitration side by side, line by line, with the differences |
| `key.tsv` | key with the view reference |
| `decode.py` | decoder: `python3 decode.py transcription/digits_arbitrated.txt` |
| `decryption.txt` | its output, with the count of numbers in and off the key |
| `blind_check/` | blind shape checks of 17 Nov 2026 (microfilm) and 25 Nov 2026 (new scan): sheets (questions and boxes), answer keys, answers as exported, SHA-256 values; why 19 places were prepared and 15 asked in the first |
| `reading.md` | reading (sure / {probable} / [restored] / ‹unresolved›), count, the 11 unresolved places, translation |
| `verso/prereg_2026-11-25.md` | key check on the verso, measures and thresholds written and hashed before decoding (French, as written) |
| `verso/transcription.txt` | verso, lines 1-21, read on the private colour scan (second pass, 26 Nov 2026) |
| `verso/decryption.txt` | `python3 decode.py verso/transcription.txt` |
| `verso/reading.md` | verso: reading, count, the key check, translation |
| `blind_check/selection_rule_2026-11-25.md`, `blind_check/selection_rule_addendum_2026-11-25.md` | text of the selection rule of the 25 Nov sheet (SHA-256 `90e1082c…`) and of its addendum (French, as written) |

## Transcription

Two passes by the same reader (Claude, for Brice Dudout), 17 Nov 2026: the second on different crops without
reopening the first file, so blind only in the sense of the file. Pass 2 re-lists 15 lines in full and 5 in part;
the others it read as pass 1. Arbitration on the image. Details in `transcription/pass_differences.md`.

Open point: in "entsetzung" (line 1) the arbitrated digits are 15 23 28 29 28 15 29 34 39 23 17 ("enstsetzung"). At high
zoom the word seems to be 15 23 29 28 15 29 34 39 23 17, without the third number (pass 1 read it 32, pass 2 [3]2?).
In the blind check of 18 Nov 2026 (reading.md) Brice Dudout saw the last number as 27, not 17. The word stays probable.

## Transcription doubts

Listed here: the doubts still open after arbitration, those put to the two blind shape checks (`blind_check/`), and the
larger pass disagreements (a different word). The full list of pass disagreements, 14 lines and 51 number positions on
the 15 lines pass 2 re-lists in full, is in `transcription/pass_differences.md`; the arbitrated text follows pass 2 on all
of them except the l. 1 number under the blot. "transcription" below means the two passes by the same reader and, where named,
Brice Dudout's blind answer on one boxed number; there is no independent transcriber.

- l. 1 "entsetzung", the number under the blot - read: 28, word {probable} ("enstsetzung", one number too many); checked: image (at high zoom the word seems one number shorter), decode, transcription (pass 1 32, pass 2 [3]2?; blind check 18 Nov confirmed the 29); not settled
- l. 1 "entsetzung", last number - read: 17 (g), word {probable}; checked: image, decode, transcription (blind check 18 Nov: seen as 27, r); the shape answer goes against the reading, so the word stays probable
- l. 1 "die" - read: 14 18 15 (dhe), {probable}; checked: image, decode, transcription (blind check 18 Nov: 18 confirmed as written)
- l. 3 "tag", the 11 - read: 11, {probable}; checked: image, decode, transcription (blind check 18 Nov: 11 confirmed, with a remark on a mark or two dots above it)
- l. 3 "Zabern", the 11 written as two strokes - read: 11, {probable} as a place name; checked: image, decode, transcription (blind check 18 Nov: confirmed)
- l. 5 and l. 9 "keyserischen" / "keyserische", faded first half - read: {probable}; checked: image, decode, transcription (l. 5: pass 1 `32 21 18`, pass 2 `33 28`; l. 9: pass 1 `33 22 28`, pass 2 `33 28`); not put to a blind check (faded, not a choice of shapes)
- l. 4 "bey" - read: 12 15 33, sure; checked: image (arbitration), decode (32 = x gives "bex"), transcription (pass 1 `12 15 32`, pass 2 `12 15 33`)
- l. 6 "lang" - read: 21 11 23 17, sure; checked: image (arbitration), decode, transcription (pass 1 `?? 11 23 31`, "‹?›anw"; pass 2 `21 11 23 17`)
- l. 11 "alhero" - read: 11 21 18 15 27 38, {probable} (for 38, below); checked: image (arbitration), decode (29 = t gives "athero"), transcription (pass 1 `11 29 18 15 27 38 18 19 22`, pass 2 `11 21 18 15 27 38 / 19 22`)
- l. 13 "eygentlich" - read: 15 33 …, sure; checked: image (arbitration), decode (32 = x gives "exgentlich"), transcription (pass 1 `15 32`, pass 2 `15 33`)
- l. 22 "Jharstag sich gedulden wollen" - read: `19 18 11 27 28 29 11 17 / 28 19 13 18 / 17 15 14 30 21 14 15 23 / 31 24 21`, sure; checked: image (arbitration), decode, transcription (pass 1 `19 18 11 27 27 / 28 29 30 19 17`, "iharr stuig", `28 18 13 18`, `17 15 14 30 21 19 15 23`, `31 12 24 21`; pass 2 as read)
- l. 24 "welches" - read: 31 15 21 13 18 15 28, sure; checked: image (arbitration), decode, transcription (pass 1 `31 15 27 ‹..› 21 11 31 18 15 28`, pass 2 `31 15 21 13 18 15 28`)
- l. 6, 11, 20 the number 38 (sollicitirt, alhero, noch, bishero) - read: 38 = o, deduced; checked: image (shape clear), decode (14 contexts with 39); the value, not the shape, is the doubt, so sollicitirt and alhero stay {probable}
- l. 7-8 "pas‹…›" / "‹…›rt" - read: ‹unresolved›; checked: image (crossing-out and blot), decode (a verb in -irt), transcription (pass 1 `?? 20 ??`, pass 2 `28 20` + crossing-out; pass 1 `28 29 19 19 27 27 29` for l. 8); not settled
- l. 12 "mittwoch", 5th number - read: 31 (w), sure; checked: image (microfilm cannot tell 31 from 34), decode (34 = z gives "mittzoch"), transcription (pass 1 34, pass 2 31; blind check 18 Nov left it open; blind check 25 Nov on the private colour scan: 31)
- l. 16 "also" - read: 11 21 28 24, {probable}; checked: image, decode, transcription (blind check 18 Nov: "none / other" with the remark "28 ?"); not settled
- l. 19 "dapffer" - read: 14 11 25 16 16 15 27, sure; checked: image, decode, transcription (pass 1 "defension", pass 2 "dapffer (?)"; blind check 18 Nov: 11 and 25 confirmed)
- l. 24 end of "gesch‹…›" - read: ‹unresolved›; checked: image, decode, transcription (pass 1 `27 18 27 ?? 15 ??`; blind check 18 Nov on the microfilm: 27 … 22, no word; blind check 25 Nov on the private scan: 24 and 23, which Brice Dudout reads as "geschossen" there); not counted until the new-scan transcription is in the folder
- l. 26 "gräfliche", first numbers - read: 17 27 11 16 21 19 13 18 15, sure; checked: image, decode, transcription (pass 1 `17 27 ??`; blind check 18 Nov: 17 confirmed)
- slip S2 398 - read: ‹398› unresolved; checked: image (three digits), decode (off the key, no value), transcription (both passes read 398)

## The verso: a second letter in the same cipher

The new scan shows the back of the sheet, which the microfilm does not: about 21 lines of the same two-digit cipher, with
nomenclator codes (85, 180, 53, 398) and numbers written in clear ("10 oder 1200 mann", "150 pferden"), above a torn edge and a
fragment of red wax. A key check was pre-registered before it was decoded (`verso/prereg_2026-11-25.md`): 337 of 338 numbers below
40 in the key, 57 of 59 legible words German (one reader, a plausibility check). Off the strip, 37 = i is deduced from two words
(`key.tsv`); 36 has no value.

The verso is a letter of 24 December ("den {uier} und zwantzigsten decembris", no year), two days after the recto. Citing a letter
"vom 24 nouembris", the writer asks whether Philippsburg can hold "noch sechs wochen"; if not, the troops and munitions are to be
saved and the rest destroyed so that the enemy cannot use it. Sending 1200 men and about 150 horses is being weighed, if they are
enough to drive off the enemy and provision the place. It ends "bit umb {eheste} {resolution} ‹398› / {pleibt} sein {diener} ‹…›";
398 is the code that stands in the recto's subscription ("meines ‹398›").

Count (`verso/reading.md`): lines 1-21, 113 words, 82 sure, 21 probable, 10 unresolved = 72.6 %, read in part. It rests on one
reader's transcription of a private scan, not blind. A blind shape check on 5 of its numbers (26 Nov 2026, rule hashed before the
crops, 3 of 3 controls) made "decembris" and "den" (l. 17) sure and confirmed "wochpn", "ocer" and "bassant" as written.

## Reading and count

See `reading.md`. 124 words: 98 sure, 15 probable or restored, 11 unresolved (after the blind checks of 18 and 25 Nov 2026). By the repository rule (sure words only)
98 / 124 = 79.0 %, read in part. Our count with probable words was 113 / 124 = 91 % (letter body, lines 1-25: 96 %);
it is that, a count with probable words. In the letter body the writer has been at Zabern pressing the Imperial and
Spanish commanders for the relief of Philippsburg; regiments are on the march; the addressee is to encourage the
officers and soldiers to hold until New Year; the money for them is ready. Sender and addressee are not named.

## Blind shape checks

Two blind shape checks, both answered by Brice Dudout, the contributor of the reading (he knows the text; the sheets
show no letters or words). Each question boxed one number and offered crops of sure numbers of the same hand as
options. Sheets (questions and boxes), answer keys, answers and SHA-256 values: `blind_check/` (README there).

- 18 Nov 2026 (sheet of 17 Nov), on the public microfilm: 15 questions, 12 targets and 3 controls, 3 of 3 controls as
  expected. "gräfliche" (l. 26) and "dapffer" (l. 19) made sure (95 -> 97 sure). The last number of "entsetzung" was
  seen as 27 (r), not 17 (g): the word stays probable. The end of "gesch‹…›" (l. 24) was seen as 27 … 22, no word: it
  stays unresolved. "tag", "mittwoch" and "also" were left open by his remarks; "die" (dhe) and the 11 of "Zabern" were
  confirmed as written and stay probable. A first sheet of 19 places was replaced the same evening, unanswered (README).
  No selection rule was written and hashed before the answers.
- 26 Nov 2026, on the verso (private colour scan): 8 questions, 5 targets and 3 hidden controls, 3 of 3 controls as
  expected; rule hashed before the crops (`2145703d…813d`). decembris and den (l. 17) made sure (80 -> 82 of 113 on the verso);
  wochen, oder and bas|sant confirmed as written with the cipher's spellings (wochpn, ocer, bassant), still probable.
  Files `blind_check/*_2026-11-26.json`, `blind_check/SHA256SUMS_2026-11-26`.
- 25 Nov 2026, on the private colour scan: 9 questions, 6 targets and 3 hidden controls, 3 of 3 controls as expected.
  The fifth number of "mittwoch" was seen as 31 (w): mittwoch made sure (97 -> 98 sure). The other answers bear on
  words of the new-scan reading only and are not counted here: the end of "gesch…" seen as 24 and 23, which Brice
  Dudout reads as "geschossen" on the new scan; the last number of "Hagenaw" seen as 31; the middle number of
  "decembris" seen as 22 ("decemmris", stays probable); the sign after it matched none of the shapes offered. A
  selection rule is reported as written and hashed before the crops (`90e1082c…1136c`); its text and the addendum are
  now in `blind_check/` (`selection_rule_2026-11-25.md` hashes to that value). Git cannot show that the rule came before
  the answers; that rests on the author's statement.
- Neither check is `outcome.sign_check`: the first had no rule hashed before the answers, the second has 6 target signs,
  under the minimum of 8. Both are recorded here and as solution steps (18 and 25 Nov 2026).
- Not a second reading: no person other than the contributor has checked the reading against the image.

## Prior work

The repository had the Arcinsys record only (no lead, no reading). No edition found in a quick web search; nothing in
our own folders on D 4 Nr. 76/6.

## Credits

Images: Hessisches Staatsarchiv Darmstadt, D 4 Nr. 76/6, via Deutsche Digitale Bibliothek / Archivportal-D.
Transcription, decoding and reading: Claude (Anthropic) for Brice Dudout (L'Europe chiffrée), 17 Nov 2026; blind
shape checks answered by Brice Dudout, 18 and 25 Nov 2026.
New scan: Hessisches Staatsarchiv Darmstadt, D 4 Nr. 76/6, new colour scan of view 13 and its verso, 25 Nov 2026; the
free new photography was granted by Dr. Rainer Maaß and delivered by K. Weber (Fotowerkstatt), as Brice Dudout reports.
Private study, not shared and not included; AI analysis was not raised with the archive. Verso: transcription, decoding and reading by
Claude (Anthropic) for Brice Dudout, 25-26 Nov 2026.

Reading review: recorded in the profile as the integration review of PR #781 (an AI agent, for the maintainers; not a
person), 25 Nov 2026. The contributor's own note (Claude for Brice Dudout, 17 Nov 2026, grade B) said: known key; two
passes by the same reader; not a second reader.

## Remaining gaps
- l. 7-8, the word "pas‹…›" / "‹…›rt" (a verb in -irt) - blocker: illegible; crossing-out and blot on the microfilm; a private colour scan exists, re-reading in a follow-up pull request
- l. 20, first word; l. 24 end of "gesch‹…›"; l. 26 fourth word and "all‹…›"; l. 27 last word; l. 28 "wer‹…›"; slip S1 second word - blocker: illegible; blot, hole and cut slip on the microfilm. A private colour scan now exists (25 Nov 2026); the re-reading on it is to come in a follow-up pull request (Brice Dudout reports "geschossen" for l. 24 and the date on the slips)
- slip S2: the number 398 (off the key, three digits, read the same in both passes) - blocker: no-key-material; legible but no value known
- slip S2: "sammigerku…" - blocker: no-key-material; legible, the decode gives no sense
- verso: the codes 85, 180, 53 and 398 - blocker: no-key-material; no nomenclator table found in the file
- verso: groups in l. 4, 6, 10-11 and 21 - blocker: illegible; fold, struck word, crowded groups on the private scan; a blind shape check on five other numbers is prepared

## Escalation
- [x] siblings: the 68 views of the file were fetched; the key strip is on view 11; the sheet lying above the cipher on view 13 is a different, vowel-sign key and does not fit
- [n/a] clear-pages: no decipherment on the sheet (profile: plaintext none); the other leaves of the file were not read for a clear copy, which is not an outside blocker and is left to the contributor to decide (noted 17 Nov 2026 at the claims review of the write-up)
- [x] known-keys: the strip on view 11 of the same file applied to the whole sheet (667 of 682 numbers in 11-34)
- [x] print: no edition or reading found in the repository, own folders and a quick web search
- [n/a] key-rebuild: the key is on the strip; only 38 = o and 39 = u were deduced from 14 contexts
- [x] retry: two passes on different crops, arbitrated on the image; two blind shape checks answered by Brice Dudout (18 Nov 2026, 15 questions on the microfilm; 25 Nov 2026, 9 questions on the new scan; 3 of 3 controls each), which made gräfliche, dapffer and mittwoch sure; nine of the unresolved places stay blotted or cut on the microfilm; 398 and "sammigerku…" are legible and unexplained
