# dorffler1682: Simon Dörffler to King Charles XI of Sweden, Kraków, 6 December 1682, Warsaw, 18 June 1683, and Kraków, 9 December 1684 (catalogue 1772; 19/101)

**Status:** Read with the known original Riksarkivet key (`key_original.json`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and independently blind-verified by an independent AI session (the contributor's tooling) on fresh high-resolution Riksarkivet IIIF crops (`VERIFY.md`). Image 303 right (the page before, same despatch) added from PR #1561 in round 28, files in `p303/`. Image 386 right (the closing page of a later despatch, Warsaw, 18 June 1683, same volume and key) added from PR #1639 in round 32, files in `p386/`; read, 118 of 123 cipher words (0.959), with `key_corrections.tsv` (223 *wie*, 225 *wir*). All three pages: 328 of 339 cipher words (0.968). The cipher passage of the despatch of Kraków, 9 December 1684 (volume 19/101, image 209 right; same key) added from PR #1734 in round 34, files in `v101p209/`: read, 45 of 46 cipher words (0.978). All four pages: 373 of 385 cipher words (0.969).

This target pairs with `targets/dorffler1689/` (catalogue `#1773`) and responds to the maintainer's 2 Dec 2026 note in `research/dudout_dorffler1773/original_key/README.md` (*"Catalogue 1772 (19/100, 1680-1683) and 1773 (19/102, 1686-1689) record this key in vetting.key_held. With the key held, 19/100-103 become candidates for a reading with the known key; no target has been opened"*).

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Kraków (*Crakaw*), 6 December 1682 (dated on `R0003594_00305` left)
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`), image `00304` (right) [closing & date on image `00305` left]
  - Image 304: <https://sok.riksarkivet.se/bildvisning/R0003594_00304>
  - Image 305: <https://sok.riksarkivet.se/bildvisning/R0003594_00305>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003594/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** Carries a contemporary Stockholm chancery interlinear decipherment in pale ink above the cipher lines. Direct mechanical decoding with `key.tsv` reproduces all 23 lines (268 tokens) independently and corrects earlier automated transcription errors (such as `261` *Brandenburg*, previously misread as `201` *ohn*, and `165` *er* in *erreget*, previously misread as `105` *lu*).

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20 (`1680- S. Dörfler (a=14)`), ordered copy RA-FF 2026/100525 (24 Nov 2026).
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (`data/key_original.json`, commit `5916c9a`, CC BY 4.0), copied from `research/dudout_dorffler1773/original_key/key_original.json` (sha256 `c75edf5c2b34e9442dfdc3bd050c8b578627dc32816f8923372ee134999b7db2`) into `key.tsv`.

## Prior-Print Check

Web searches for Simon Dörffler's 6 December 1682 Kraków despatch returned no published edition or transcript. *Svenskt Biografiskt Lexikon* notes only that Dörffler relocated to Kraków in 1682 and began using a cipher key in October 1682.

## Historical Significance

Written from Kraków in December 1682—just two months after Dörffler began encrypting his despatches and nine months before King John III Sobieski led the relief of Vienna (September 1683)—this despatch captures **Great Power diplomatic disinformation on the eve of the Great Turkish War**. Rumors had been circulating in Poland of an imminent Swedish–Polish alliance and Swedish war preparations against Muscovy (`304L`). Dörffler diagnoses the rumors as a deliberate *Eclat* engineered jointly by **Austria** (to alarm **France** and **Brandenburg**) and **Poland** (to pressure **Muscovy** ahead of the *Tractatus Pacis perpetuae* negotiations, which culminated in the 1686 Eternal Peace). He observes that if Warsaw genuinely (*tout de bon*) sought a Swedish alliance, they would have dropped him a discreet hint instead of staging public leaks—especially while *"almost incessantly one courier (`Goniec`) after another arrives from Moscow to spy out what Poland has in mind."*

## Contributor

Transcribed, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>), with independent blind verification by an independent AI session (the contributor's tooling). Original key transcription by **Mike German (Steps Ventures)** (CC BY 4.0).

## Checked here (maintainer review, round 20, 7 Dec 2026)

- `key.tsv` equals `research/dudout_dorffler1773/original_key/key_original.json` on all 334 values (nulls 1-13, 155, 349 up are in `decode.py`).
- `decode.py` re-run on a copy reproduces `decryption_1682-12-06.txt` byte for byte; the transcription holds 268 code groups, 100 distinct (the `{}` bridges left out).
- Image `R0003594_00304` viewed at 1600 px (Riksarkivet IIIF): 23 numeric lines on the right page and the Stockholm clerk's interlinear decipherment above them; the gloss agrees with the reading where legible (nunmehr auf den schluss damit stünde, Politique, Brandenburg, raison, tout de bon, per indirectum, Gesantschafft, rebus sic stantibus, Goniec). Digits were not recounted line by line, and image 305 (date line and clear closing) was not viewed; the closing paragraph of the translation is the contributor's.
- Class "read" (this passage, image 304 right; the left page of the opening is not read): 94 cipher words (127 words less 33 clear, counted by whitespace, E. K. Mt. as three words; 13 clear bridges), none a hole; the one emended group (line 1, 15 on the image against the 16 the sense wants, `sc[h]lus`) is a one-digit slip against the surviving period key (README Conventions, 14 Nov 2026) and counts as read under that rule although the image shows 15 (the key value 16 is supplied by the rule, not confirmed on the image).
- The model name and version of the contributor's verifying tool, and a local file path, were removed from `NOTES.md` and `VERIFY.md`; `profile.json` credits the tool generically.

## Image 303 right, the page before (PR #1561, Andrew Aymeloglu, 9 Dec 2026)

The right-hand page of image 303 is the earlier part of the same despatch of 6 Dec 1682 (its last group, 94 ho, is
completed by the first group of image 304 left; same subject, same key). Andrew Aymeloglu (GitHub: @aaymeloglu) filed it as
a new folder `dorffler1682p303`; the round-28 review merged it here as document `1682-12-06-p303`, files in `p303/`
(his notes as `p303/README.md`, method in `p303/VERIFY.md`, the blind passes, edits and person's check in `p303/work/`).

- **What it says:** Dörffler finds it thought-provoking that the Imperial resident Zierowsky keeps the negotiation of an
  alliance with Poland so secret, while Count Oxenstierna, Swedish plenipotentiary at the Imperial court, reports that
  when the Brandenburg envoy "Monsieur Krakau" was in Vienna the Imperial ministers gave out freely and openly that a
  triple alliance of the Emperor, Sweden and Poland was concluded, which alarmed the French minister "Sebbeuille". The
  identifications (Zierowsky, Gabriel Oxenstierna, Lorenz Georg von Krockow, the marquis de Sébeville) are the
  contributor's and were not checked against a reference work.
- **Method:** two blind AI passes of the 27 lines (332 of 352 groups alike), a third on the disputed lines, majority rule
  fixed and the text frozen and hashed before decoding; a fourth blind pass on a wider crop for the line starts; the key
  (`p303/key.tsv`, byte for byte this folder's `key.tsv`) applied unchanged. A person (the contributor) read 15 doubted
  places from crops with no candidate reading (`p303/work/human.tsv`).
- **Count:** 122 cipher words, 110 as the key gives them, 6 read with a one-digit slip, 6 holes (sews, nuret, fl,
  gehestall, b, gitt). The six slips (34→32 *Orth*, 149→119 *Plenipotentiarius*, 63→64 *frey*, 62→82 *offentlich*,
  34→32 *Minister*, 129→139 *worden*) meet the 14 Nov 2026 rule (original period key, one digit, the word's other groups
  from the key; the digit seen as written by every reader, or not told on the image), so they count as read:
  **116/122 = 0.951**, the page is read. Both pages together: 210/216 = 0.972.

### Checked here (round 28, 9 Dec 2026)

- `python3 p303/work/verify.py` passes (hash of the frozen text, every edit against it, the word list equal to the key
  output, the counts); `p303/decode.py` reproduces `p303/decryption_1682-12-06.txt`.
- Image `R0003594_00303` viewed at full size (Riksarkivet IIIF, 3616 x 2676). The Stockholm clerk's interlinear
  decipherment is complete above the lines: *an seinen ohrt gestellet seyn lasse*, *nichts suche noch verlange als daß
  Ew. Königl.*, *secrete*, *Plenipotentiarius am Kayserlichen*, *eine triple alliance zwischen dem Kayser Ew. Königl.
  Mtt. und Pohlen geschlossen und so weit als klar und richtig wäre*. It confirms the reader alternatives listed as
  probable below (noch, verlange, secrete, eine, triple, and [An]), so they are not counted as holes, and it gives the
  intended words at three holes (seyn for *sews*, und for *b*, weit for *gitt*), which stay holes because the cipher
  as written does not give them. Digits were not recounted line by line.
- No printed edition of the despatch was searched for by the contributor; `dorffler1682`'s web search (no edition) stands.

## Image 386 right, the despatch of 18 June 1683 (PR #1639, Andrew Aymeloglu, 9 Dec 2026)

The right-hand page of image 386 is the closing page of Dörffler's despatch from Warsaw of 18 June 1683 (19/100, the
same volume and key as the despatch of 6 Dec 1682). Andrew Aymeloglu (GitHub: @aaymeloglu) filed it as a new folder
`dorffler1683p386`; the round-32 review merged it here as document `1683-06-18-p386`, files in `p386/` (his notes as
`p386/README.md`, method in `p386/VERIFY.md`, the blind passes, edits and counts in `p386/work/`). The earlier pages of
this despatch, which name the man whose advice is reported, are not read.

- **What it says:** Sapieha, the Lithuanian Master of the Horse, has signed with a clause refusing Swedish troops passage
  through Lithuania. Dörffler reports advice that Charles XI give out he is coming to Poland's help against the Turk, so
  that John III can bring the Lithuanians to allow the march; once in Poland the troops would be said to have to turn back
  against Brandenburg and Denmark, and under that pretext the expedition to Prussia could go forward.
- **Method:** two AI passes of the page (345 of 352 groups alike), a third on the disputed lines, majority rule fixed and
  the text frozen and hashed before decoding; `key.tsv` with `key_corrections.tsv`. Mike German's one-pass
  transcription agrees on 343 of 352 groups. No person compared the transcription with the image.
- **Count:** 123 cipher words (E. K. Mt. as three, clear words left out), 114 as the key gives them, 4 with a one-digit
  slip inside a word (*Clausul* 170 for 130, *Littawer* 193 for 103, *Geschrey* 37 for 38, *dem* 47 for 77), 5 holes
  (*ttausche*, *dortern*, *spargire*, *sake*, and *ta*, where 231 *ein* would be a whole-word slip): **118/123 = 0.959**,
  the page is read. `p386/work/counts.json` gives 0.967 because `verify.py` counts the whole-word group 131 as a slip; the
  rule does not take it, so it is a hole here.

### Checked here (round 32, 9 Dec 2026)

- `python3 p386/work/verify.py` passes; `p386/decode.py` reproduces `p386/decryption_1683-06-18.txt`.
- Image `R0003594_00386` viewed at full size (Riksarkivet IIIF, 3840 x 2744). The clerk's line reads *Littowsche
  Stallmeister Sapieha sich mit dieser clausul* over R01, *Littower desto leichter* over R11, *das Geschrey* over R14 and
  *da werde ich vernehmen, wie der König gesinnet sey* over R19. The slip digits 193 (R11) and 47 (R16) are as
  transcribed; 130 or 170 (R02) cannot be told on the image and counts either way. The five reader alternatives marked
  probable are the readings that give the word, and Mike German's transcription agrees at four (the fifth, 40 or 48 in
  *damahls*, gives the word either way), so they are not counted as holes.
- The 223/225 exchange: accepted (see "The key: 223 and 225").
- Print: the contributor's Google Books and archive.org searches found no edition (p386/README.md).

## 19/101 image 209 right, the despatch of 9 December 1684 (PR #1734, Andrew Aymeloglu, 10 Dec 2026)

The right-hand page of image 209 of volume 19/101 (R0003595, 1684-1685) is the first page of Dörffler's despatch from
Kraków of 9 December 1684, and holds its one cipher passage (7 lines, 138 groups); the despatch closes in clear on image
211 left. Andrew Aymeloglu (GitHub: @aaymeloglu) filed it as a new folder `dorffler1684`; the round-34 review merged it
here as document `1684-12-09-v101p209`, files in `v101p209/` (his notes as `v101p209/README.md`, method in
`v101p209/VERIFY.md`, the blind passes, counts and the witness of image 206 in `v101p209/work/`). Volume 19/101 has no
catalogue entry; the key is the one this folder reads, so the page belongs here (one key, one folder) and not in a
folder of its own. A despatch of the same day to the Chancellor (image 206 right) carries the same passage; it was
transcribed separately as a witness and gives the same 138 groups.

- **What it says:** the court has moved the day the ordinary post leaves Lemberg; it is held that this is done so that
  the correspondence of the foreign ministers staying at Lemberg is somewhat delayed and the court has the advantage,
  because the court is unwilling that what is done at Jaworów or Żółkiew comes out in Vienna at once.
- **Method:** two blind AI passes of image 209 (first readings alike at all 138 groups), two more of image 206, rule
  fixed and text frozen and hashed before decoding; `key.tsv` with `key_corrections.tsv` (only 225 occurs, once, in
  225.17 *wird*). Mike German's one-pass transcription agrees on 132 of 138 groups. No person compared the
  transcription with the image.
- **Count:** 46 cipher words (*so forth* as two, clear words left out), 45 as the key gives them, no slip, 1 hole
  (*correrpondenhabe* for *Correspondence*: 58 for 59 is one digit off, but 172 for 72 has a digit too many, so the word
  stays a hole): **45/46 = 0.978**, the page is read.

### Checked here (round 34, 10 Dec 2026)

- `python3 v101p209/work/verify.py` passes; `v101p209/decode.py` reproduces `v101p209/decryption_1684-12-09.txt`.
- Image `R0003595_00209` viewed at 2000 px (Riksarkivet IIIF). R03 ends `...74.32.122.58.119.28.157.172` as transcribed,
  with *correspondentz* in the interlinear hand above; *Iaworow oder Zolkiew*, *esclatire* and *retardirt werde* stand
  over R04-R07 as the key gives them. The digits were not recounted group by group.
- The hole's blocker is relabelled no-key-material (the writer's enciphering, as in round 32), not illegible: the
  digits are sure on both pages.
- Print: the contributor's Google Books and archive.org searches found no edition (`v101p209/README.md`); not repeated.

## The key: 223 and 225 (round 32, 9 Dec 2026)

Mike German's transcription of the original key (`key.tsv`) has 223 *wir* and 225 *wie*. Andrew Aymeloglu (PRs #1639,
#1640) found that the two are exchanged, and the round-32 review accepted it: `key_corrections.tsv` (223 *wie*,
225 *wir*) is applied by `decode.py` after `key.tsv`, here and in `targets/dorffler1689/`. Grounds:

- The word list is alphabetical there: 222 *wer*, 224 *will*, 226 *wür*, so *wie* belongs at 223 and *wir* at 225.
- Use: in Mike German's transcription of the coded pages of 19/100-103 with the clerk's glosses
  (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`), checked here over all 70 places: 223 stands
  under *wie*, *wieder*, *wider* (223.156 = *wieder*, about 30 times), 225 under *wird* (225.17) and *damit Wir*; no
  counterexample.
- Independently, the tables rebuilt from the contemporary decryptions before the key was found (TABLE-C04, C05, C06
  in `research/dudout_dorffler1773/`) give 223 *wi* and 225 *wir*.
- In the clear-glossed cipher of image 386, *wie der König gesinnet sey* is 223.156.317.

No image of the key sheet is held, so whether the exchange is the sheet's or the transcription's is not known. Effect:
no 223 or 225 occurs on images 303 and 304; on 17 May 1689 (`targets/dorffler1689`, R02) 225.17 now gives *wird* as
written instead of a one-digit slip (count unchanged); on 18 June 1683 (p386) *wieder* three times and *wie* read.

## Transcription doubts

- 15 (line 1, 4th group of `150.27.33.16.22.105...`) - read: 16 (c) in *Schluß*; checked: image (the 1600 px view and the blind second pass both lean to 15, giving `sbhlus`), decode (16 gives *schlus*, the gloss reads *schluss*); probable, a one-digit slip by the encipherer against the period key
- 165 or 105 (line 10, `33.165.122.87...`) - read: 165 (er) in *erreget*; checked: image (blind second pass: a horizontal stroke crosses the middle digit), decode (105 lu gives *slureget*); probable
- 34 or 54 (line 19, `87.126.28.34.33...`) - read: 34 (t) in *Gesantschaft*; checked: image (blind second pass prefers 34), decode, interlinear gloss (*Gesantschafft*); sure
- 105 or 103 (lines 12-13, *schlussen*) - read: 105 (lu) as written; checked: image (blind second pass: period spelling, or 103 li), decode; sure as a spelling, the word is *schlüssen* either way
- 261 (line 5) - read: 261 (brandenburg), not 201 (ohn); checked: image (upper stroke, the interlinear gloss reads Brandenburg), decode, blind second pass; sure
- [p303] 34 (R01, 8th group) - read: 32 (r) in *Orth*; checked: image, decode, transcription; image (three blind passes and a person read 34), decode (34 gives *ortth*); a one-digit slip against the key, the transcription keeps 34
- [p303] 149 (R12, 5th group) - read: 119 (po) in *Plenipotentiarius*; checked: image, decode, transcription; image (all passes 149; a person read 49), decode (149 gives *pleni-auch-tentiarius*), interlinear gloss (*Plenipotenti...*); one-digit slip, transcription keeps 149
- [p303] 63 (R17, 11th group) - read: 64 (y) in *frey*; checked: image, decode, transcription; image (all passes and a person read 63), decode (63 gives *frex*), interlinear gloss (*frey*); one-digit slip, transcription keeps 63
- [p303] 62 (R18, 1st group) - read: 82 (fe) in *offentlich*; checked: image, decode, transcription; image (all passes 62; a person could not read it), decode (62 gives *of-w-ntlich*), interlinear gloss (*offentlich*); one-digit slip, transcription keeps 62
- [p303] 34 (R22, 8th group) - read: 32 (r) in *Minister*; checked: image, decode, transcription; image (all passes and a person read 34), decode (34 gives *ministet*), interlinear gloss (*Minister*); one-digit slip, transcription keeps 34
- [p303] 129 (R24, 1st group) - read: 139 (wo) in *worden*; checked: image, decode, transcription; image (all passes 129; a person read ?9), decode (129 gives *sorden*); one-digit slip, transcription keeps 129
- [p303] 192 or 197 (R03, 10th group) - read: 197 (noch); checked: image, decode, transcription; image (reader A gave 197 second, reader D first), decode (192 gives *mit*); probable
- [p303] 191 or 101 (R03, 12th group) - read: 101 (la) in *verlange*; checked: image, decode, transcription; image (readers B and D 101), decode; probable
- [p303] 107 or 127 (R11, 3rd group) - read: 127 (se) in *secrete*; checked: image, decode, transcription; image (reader A second choice, reader D first), decode (107 gives *mecrete*); probable
- [p303] 107 or 102 (R12, 3rd group) - read: 102 (le) in *Pleni-*; checked: image, decode, transcription; image (reader A second choice), decode; probable
- [p303] 94 or 96 (R16, 5th group) - read: 96 (ka) in *Krakau*; checked: image, decode, transcription; image (a person read 96), decode (94 gives *Krahou*); sure
- [p303] 340 or 346 (R16, 8th group) - read: 346 (wien); checked: image, decode, transcription; image (a person read 346), decode (340 gives *strasburg*), interlinear gloss (*zu wien gewesen*); sure
- [p303] 132 or 122 (R17, 10th group) - read: 122 (re) in *frey*; checked: image, decode, transcription; image (readers A and C), decode; probable
- [p303] 31 or 231 (R19, 1st group) - read: 231 (ein) in *eine*; checked: image, decode, transcription; image (reader D on the wider crop: a pale curl before the 3 at the fold; a person saw no digit before the 3), decode (31 gives *qe*); probable, rests on one AI reader
- [p303] 67 or 60 (R19, 3rd group) - read: 60 (t) in *triple*; checked: image, decode, transcription; image (readers B and D), decode, interlinear gloss (*triple alliance*); probable
- [p303] 15, 45 or 215 (R20, 1st group) - read: 15 (b), a hole; checked: image, decode, transcription; image (three passes 15; reader D 15, 215 or 45; a person read 45), decode (215 would give *und*, which the gloss has); left as written, not read
- [p303] 62 or 63, then 59 (R02, 3rd and 4th groups) - read: 62.59 (w s), a hole; checked: image, decode, transcription; image (reader D and a person read 63), decode (neither gives a word; the sense wants *seyn*); not read
- [p303] 198.18.34 (R03, 3rd to 5th groups) - read: as written (nur e t), a hole; checked: image, decode, transcription; image (a person read 93.18.34), decode; not read
- [p303] 19 or 29, then 51 (R05, 1st and 2nd groups) - read: 19.51 (f l), a hole; checked: image, decode, transcription; image (a person read ?.51), decode; not read
- [p303] 87.92.59.131.26 (R11) - read: as written (*gehestall*), a hole; checked: image, decode, transcription; image (a person read the same five groups), decode; the digits are sure, the word is not
- [p303] 88.34.60 (R20, last groups) - read: as written (*gitt*), a hole; checked: image, decode, transcription; image (a person read the same), decode (the sense wants *gut*, 90); the digits are sure, the word is not
- [p386] 170 (R02, 3rd group) - read: 130 (su); checked: image, decode, transcription; image (the frozen majority reading is 170), decode (c-la-u-gegen-l > clausul; the clerk's line reads clausul), transcription (Mike German's one-pass transcription has 130); one-digit slip inside a word, transcription keeps 170
- [p386] 193 (R11, 6th group) - read: 103 (li); checked: image, decode, transcription; image (the frozen majority reading is 193), decode (möcht-t-ta-we-r > Littawer; the clerk's line reads Littower), transcription (Mike German's one-pass transcription has 183); one-digit slip inside a word, transcription keeps 193
- [p386] 131 (R14, 11th group) - read: 231 (ein); checked: image, decode, transcription; image (the frozen majority reading is 131), decode (ta > ein), transcription (Mike German's one-pass transcription has 131); one digit from the value wanted, but the group is a whole word, so it is counted as a hole; transcription keeps 131
- [p386] 37 (R14, 17th group) - read: 38 (y); checked: image, decode, transcription; image (the frozen majority reading is 37), decode (ge-s-c-h-re-x > Geschrey), transcription (Mike German's one-pass transcription has 37); one-digit slip inside a word, transcription keeps 37
- [p386] 47 (R16, 11th group) - read: 77 (de); checked: image, decode, transcription; image (the frozen majority reading is 47), decode (und g-m > und dem; the clerk's line reads dem), transcription (Mike German's one-pass transcription has 77); one-digit slip inside a word, transcription keeps 47
- [p386] 66 or 67 (R02, 11th group) - read: 67 (be); checked: image, decode, transcription; image (readers B, C), decode (unter-s-c-h-ri-e-be-n), transcription (Mike German's one-pass transcription has 67); probable
- [p386] 64 or 61 (R02, 23rd group) - read: 61 (u); checked: image, decode, transcription; image (readers A, B, C), decode (t-ro-u-p-pe-n), transcription (Mike German's one-pass transcription has 61); probable
- [p386] 40 or 48 (R05, 5th group) - read: 48 (h); checked: image, decode, transcription; image (reader A's second reading), decode (da-ma-h-l-s), transcription (Mike German's one-pass transcription has 40); probable
- [p386] 295 or 95 (R09, 7th group) - read: 95 (hu); checked: image, decode, transcription; image (reader C), decode (zu hu-l-f), transcription (Mike German's one-pass transcription has 95); probable
- [p386] 78 or 38 (R19, 19th group) - read: 38 (y); checked: image, decode, transcription; image (reader A's second reading), decode (se-y), transcription (Mike German's one-pass transcription has 38); probable
- [p386] 34.131.35.33.16.92 (R01, 1st to 6th groups) - read: as written (*ttausche*), a hole; checked: image, decode; image (all passes; the facing page ends with 156, *der*, and nothing is visible after it before the binding, though a group hidden in the fold cannot be excluded), decode (the *Li* of *Littausche* is not seen); the digits are sure, the word lacks a syllable
- [p386] 161.18.32.28 (R04, 3rd to 6th groups) - read: as written (*dortern*), a hole; checked: image, decode; image (all passes and both reviewers read 161.18.32.28), decode (*dorten* with a letter too many); the digits are sure, the word is not
- [p386] 33.116.58.88.122 (R07, 1st to 5th groups) - read: as written (*spargire*), a hole; checked: image, decode; image (first group 33, 38 or 88 by reader; the rest agreed), decode (the clerk has *spargiren*; the final n is not written); the word lacks a letter
- [p386] 126 or 176, then 97, 67 or 07 (R12, 1st and 2nd groups) - read: 126.97 (*sake*), a hole; checked: image, decode; image (the readers' alternatives stand in work/transcription.txt), decode (no reading gives a word; the clerk has none here); not read
- [v101p209] 58 (R03, 18th group) - read: 58 (r), a hole with 172; checked: image, decode, transcription; image (both readers of 209 and both of 206 read 58; both reviewers read 58 on both pages), decode (co-r-re-r-po-n-den > the s of Correspondence wants 59), transcription (Mike German has 58 on both pages); the digits are sure, the word is not
- [v101p209] 172 or 112 (R03, 22nd group) - read: 172 (habe), a hole with 58; checked: image, decode, transcription; image (reader A of 209 allows 112; reader B and both readers of 206 read 172; both reviewers read 172 on both pages), decode (neither 172 habe nor 112 ne ends the word; ce is 72), transcription (Mike German has 172 on both pages); the digits are sure, the word is not
- [v101p209] 151 or 157 (R03, 1st group) - read: 151 (auss); checked: image, decode, transcription; image (both readers of 209 read 151 first; both readers of 206 read 151 with no alternative), decode (auss-wa-r-ti-ge-n), transcription (Mike German has 151); sure on the second page
- [v101p209] 33 or 133 (R03, 9th group) - read: 33 (s); checked: image, decode, transcription; image (reader A allows 133 for a pale stroke before it; reader B and both readers of 206 read 33), decode (mi-ni-s-t-re-s), transcription (Mike German has 33); sure on the second page
- [v101p209] 212 or 112 (R04, 17th group) - read: 212 (vor); checked: image, decode, transcription; image (both readers of 209 read 212 first; both readers of 206 read 212 with no alternative), decode (vor-zu-g), transcription (Mike German has 122 on 209 and 212 on 206); sure on the second page
- [v101p209] 109 or 119 (R05, 5th group) - read: 109 (mo); checked: image, decode, transcription; image (reader B allows 119; reader A and both readers of 206 read 109), decode (mo-ge), transcription (Mike German has 109); sure on the second page
- [v101p209] 22 or 27 (R05, 12th group) - read: 22 (h); checked: image, decode, transcription; image (reader B allows 27; reader A and both readers of 206 read 22), decode (me-h-r), transcription (Mike German has 22); sure on the second page
- [v101p209] 215 or 115 (R07, 13th group) - read: 215 (und); checked: image, decode, transcription; image (both readers of 209 read 215 first; both readers of 206 read 215 with no alternative), decode (gethan und gehandelt), transcription (Mike German has 215); sure on the second page
- [v101p209] 346 or 34 and 6 (R06, 3rd group) - read: 346 (wien); checked: image, decode, transcription; image (all four readers note the digits stand close with no dot they can see, and all four read 346; both reviewers read 346), decode (in Wien; 34 and 6 would give t and a null), transcription (Mike German has 346 on both pages); probable

## Remaining gaps

- [p303] six words do not read as written: sews, nuret, fl, gehestall, b (R20), gitt - blocker: illegible for the four with doubtful digits; gehestall and gitt (and b) are as written, the writer's slips; the clerk's line has seyn, und, weit at three of them
- [p303] a person compared 15 places with image 303, not all 352 groups - blocker: needs-physical-access for a person's full check; the transcription is by AI sessions
- [p386] five words that do not read as written (ttausche, dortern, spargire, sake, ta) - blocker: no-key-material; ttausche, dortern and spargire have sure digits and lack or add a letter (Dörffler's own enciphering); sake and ta are doubtful digits that give no word either way (the clerk has none at sake and das at ta)
- [p386] the exchange of 223 and 225 against the key sheet - blocker: needs-physical-access; no image of the key sheet is held here (the exchange is accepted on order and use)
- [p386] a person's check of the 352 groups against image 386 - blocker: needs-physical-access; the transcription is by AI sessions
- the left pages of images 303 and 304 (the rest of this despatch) - blocker: none; open under catalogue 1772, the line ends run into the binding (outside the documents counted here)
- the earlier pages of the despatch of 18 June 1683 (before image 386 right) - blocker: none; outside the documents counted here, open under catalogue 1772

Image 304 right: none that bar the class: every cipher word reads. Not done: a person's comparison of the 268 groups with the images, and the clear closing paragraph (image 304 bottom, 305) is not transcribed here (blocker: needs-physical-access for a person's check; the transcription is by AI sessions only).
- [v101p209] one word that does not read as written (correrpondenhabe, for Correspondence) - blocker: no-key-material; the digits are sure on images 209 and 206 (58 and 172) and the word wants 59 and 72: Dörffler's own enciphering
- [v101p209] a person's check of the 138 groups against image 209 - blocker: needs-physical-access for a person's check; the transcription is by AI sessions
- the other coded pages of 19/101 (1684-1685) - blocker: none; outside the documents counted here, no catalogue entry for the volume

## Escalation

- [x] siblings: image 386 right (18 June 1683) added in round 32; the despatch of 9 Dec 1684 (19/101, image 209 right) added in round 34, with its copy to the Chancellor (image 206 right) as a witness; Diplomatica Polonica 19/100-103 hold more Dörffler despatches (catalogue 1772, 1773); 1773 is read in part in `targets/dorffler1689/`; the rest of the volumes are open, see `research/dudout_dorffler1773/`
- [x] clear-pages: the despatch has clear bridges and a clear close; the Stockholm interlinear decipherment is on the page and agrees
- [x] known-keys: the original key (Chifferklaver vol. 3, III:20) is the key applied, with 223 and 225 exchanged in the transcription (round 32, `key_corrections.tsv`)
- [x] print: the contributor's web searches found no edition; not repeated here
- [x] key-rebuild: not needed, the original key reads the cipher
- [x] retry: the four doubtful digits were retried against the key (see Transcription doubts)

## Credits

Key: Mike German (Steps Ventures), transcription of the original key, CC BY 4.0. Transcription, decipherment, reading and translation: minimumnz, with AI sessions (PR #1439), image 304 right; Andrew Aymeloglu with Claude (PR #1561), image 303 right, and (PR #1639) image 386 right, with the 223/225 exchange; contemporary decipherment: the Stockholm chancery. The despatch of 9 December 1684 (v101p209/): Andrew Aymeloglu with Claude, reviewed by Codex and Gemini (PR #1734).
