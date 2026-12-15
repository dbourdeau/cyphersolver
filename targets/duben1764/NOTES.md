# duben1764: C.W. von Düben's code letters to Gyldenstolpe and Lovisa Ulrika, 1764-1765

Status: in progress (no write-up page yet: the target is not finished, see Remaining gaps; catalogue 1616 narrowed on
27 Nov 2026 to the Chiffer n:o 1 letters with no period decipherment found; a page will be owed when the target is closed)

Unsolved Catalogue no. 450. Riksarkivet, Kungliga arkiv, Drottning Lovisa Ulrika, Utgångna skrivelser,
SE/RA/710003/02/008/b/K 259 ("Lovisa Ulrikas hemliga korr. m.m.", 1752-1773 spridda år), 223 images,
IIIF manifest https://lbiiif.riksarkivet.se/arkis!A0073297/manifest, viewer
https://sok.riksarkivet.se/bildvisning/A0073297_00107. Images are git-ignored (img/); fetch with
`https://lbiiif.riksarkivet.se/arkis!A0073297_NNNNN/full/max/0/default.jpg`.

## What the volume holds (survey of all 223 images, 26 Oct 2026)

| Images | Content |
|---|---|
| 1-76 | Clear French and Swedish letters (queen's correspondence, other years) |
| 77-84 | Film targets; folder sheet 84 "C.W. von Düben till N.P. Gyldenstolpe och Lovisa Ulrika 1764-1765" |
| 85-86 | Swedish clear text "Nyheter från Finland", headed "Chiffer n:o 1" |
| 87-117 | **Chiffer n:o 1**: St Petersburg letters to "Mon cher Comte" (Gyldenstolpe), Feb-Aug 1764, all-cipher pages with clear decipherment pages in a second hand filed among them; 113 signed "Düben" |
| 118-127 | **Chiffer n:o 2**: Düben to the Queen ("Sire votre Mté"), 5 Oct 1764 - 15 Nov 1765; clear text of the 5 Oct letter on 120 |
| 128-215 | Other clear correspondence (folder 129 "N.P. Gyldenstolpe ... C.W. von Düben ... Lovisa Ulrika 1764-1766") |
| 216-220 | Folder "Chiffernycklar" and three key tables |

The archivist's notes on the clear pages tie them to the ciphers: 102R "Hör till chiffermeddelandet
"4.83.445.196.552" etc 6 mars 1764 n.st." (the cipher on 101R starts with exactly those groups), 97R
"... "15.73.100.347.503.401.107.536."" (cipher on 96), 106R "Till chifferbrevet av den 15/4 maj 1764",
109R "... 15 juni 1764", 116 "... 20/31 aug. 1764". The clear pages are bound out of order (the clear page
facing a cipher usually belongs to another letter).

Cipher letters seen (first groups): 87-89 (no date seen), 90R "96.70.171..." , 91-93, 96 (Jan 1765? / 1764?,
"15.73.100.347..."), 97L, 100R-101L, 101R-102L (6 Mar 1764, "4.83.445.196.552"), 104R (15 May,
"179.479.409..."), 105R (15/4 May, "Mon cher Comte," then "66.74.100.347..."), 107R ("448.6.361.226..."),
108R-109L (15 June 1764, "No 1"), 110R-111 (20/31 Aug 1764), 112, 114-115, 118-119 (5 Oct 1764, to the
Queen), 121 (31 Dec 1764 v.st.), 122-124 (15 Nov 1765). Not yet counted page by page.

## The key tables (218-220)

- 218: a Swedish key (values 121-999, syllables in alphabetical blocks with names: "Sena: Duben" 951,
  "Felt Mar: Fersen", "Senat: Ribbing", "Senat: Horn", Panin, Petersburg). Rule written on it: two
  meaningless numbers at the start and end of each period or ciphered word; zeros added at will; read by
  threes.
- 219: the crown prince's travel cipher, 1770-71 (a later copy; note: printed in Svenska Akademiens
  Handlingar 29 p. 259).
- 220: a "marque ###" key (111-948; Votre Mté, Panin, Bestucheff, Comte Solms, Grand Duc); seven leading nulls,
  zeros mark apostrophes.

None fits the letters as is: the letters use 1-~790 with nothing in 8xx-9xx, and the most frequent groups
(218, 107, 7) are not in the right places in these tables.

## The system (so far)

Numeric groups 1-~760 separated by dots, scribe's vertical strokes between runs, a few groups underlined or
dotted. Flat frequencies (top groups about 4% each; 204 distinct in 821 groups on 5 Oct, 228 in 641 on
6 Mar). Not identified. (An earlier note here said the 5 Oct opening matched the draft "word for word"; that
was a count coincidence and is withdrawn.)

## The clear pages do not decipher the ciphers (as far as tested)

*Withdrawn for system B and the 5 Oct 1764 letter on 12 Nov 2026 (see the last two sections): the clear on 120 is the plaintext of 118-119R, and a key built from it passes a held-out test. Withdrawn for system A on 14 Nov 2026 too: key_c01 (PR #566), built on letter 96 and its clear only, decodes 6 Mar 1764 as its clear on 102R-103R and 15 Nov 1765 as its gloss (see the 14 Nov section). The fb.py failures below came from the clear running far beyond the cipher (6 Mar) and from the offset of the gloss (15 Nov), not from a changing key.*

Two pairs transcribed in full:

| Pair | Cipher | Clear | Ratio |
|---|---|---|---|
| 6 Mar 1764 | tx/c1764-03-06.txt, 101R-102L, 641 groups, 49 ? | tx/p1764-03-06.txt, 102R-103R, 626 words, 2733 letters | 4.3 letters/group |
| 5 Oct 1764 | tx/c1764-10-05.txt, 118-119R, 821 groups, 55 ? | tx/p1764-10-05(.final).txt, 120, 373 words, 1682 letters | 2.0 letters/group |

The 5 Oct clear page is a draft in the writer's own composition (struck phrases rewritten, "n'ay epargné" ->
"n'ai negligé"), not a decipherment. Both the cipher page and the draft open "Sire Votre Majesté", so they
are the same despatch, but:

- fb.py (soft EM over all segmentations, each group = null or 1-4 letters, fixed length penalty) solves a
  control exactly: the 5 Oct draft enciphered in a synthetic syllabic code with nulls (top-share 1.0), and
  still 0.985 with 7% of the groups corrupted.
- On the real pairs it finds nothing: 5 Oct 0.454 (0.464 with plaintext skips, 0.443 with the cipher
  reversed); 6 Mar with skips 0.445.
- One group per letter at offsets 0-39: 0.567 against 0.544 for shuffled ciphers (max 0.58): nothing.
- Repeats do not line up either: "215 9 549 317" at 7%, 14%, 39% of the 5 Oct cipher, "Votre M" at 34%,
  52%, 92%, 99% of the draft; "d'une revolution totale" at 30% and 78% of the 6 Mar clear, "255 505 196 55x"
  at 31% and 60% of the cipher.

So the cipher is not its filed clear text enciphered in order with a fixed table of short values. Open
explanations: the clear pages are the open (ostensible) letters or drafts sent alongside a separate secret
text; or the text was rearranged before encipherment (lines or blocks out of order, a route); or the values
change through the text (an additive or a changing table, e.g. one of the keys at 218-220 used with a
running offset). The earlier hard-EM runs (wem.py, lem.py) were void: they failed their own control.

## Ciphertext-only attempt (5 Oct 1764)

homo.py anneals a group -> letter map scored on lang/ `fr-1750-nospace` (order 5), with an optional
letter-count penalty. Control first, at the same size: the first 821 letters of the 6 Mar clear text in 204
homophones (203 used). The true text scores -1.92/char; the solver stops at -2.21 to -2.29 in e-flood or
gibberish optima (200k-2M moves, several temperatures and penalty weights). The control is not recovered and
the failure is in the search (the truth outscores everything found), so the real 821-group text was not
judged by this tool: its output would mean nothing. This is the same ceiling goertz1717 hit (809 letters,
174 homophones, control never recovered). At about 4 occurrences per group the letter is near the limit of
homophonic solving; a syllabic reading (fewer letters per group, more types) would be harder still.

## Two systems, and one letter deciphered at the time (26 Oct 2026, second pass)

Value profiles split the transcribed texts into two systems:

| System | Letters | Groups | Cosine within | Shared bigrams |
|---|---|---|---|---|
| A | 6 Mar 1764 (101R-102L); 15 Nov 1765 (124R-126) | 641 + 742 | 0.753 | 65 |
| B ("Chiffer n:o 2") | 5 Oct 1764 (118-119R); 31 Dec 1764 (121), 122L-R, 123R, 124L | 821 + 1,247 | 0.923 | 269 |

Between A and B the cosine is 0.08-0.10 with 0-1 shared bigrams.

**The 15 Nov 1765 letter (system A) has an interlinear decipherment** over 36 of its 47 number lines
(tx/g1765-11-15.txt). It opens in clear ("Monsieur, Ne soyés pas étonné, mon cher Comte, du Silence que j'ay
gardé..."), then glossed cipher ("Si bien auroit il été Superflu de rien ajouter a ce que j'ai eû l'honneur
de Vous ecrire..."), on the King's approach to the Russian court about the Crown Prince's marriage and the
orders of the Seraphim and St Andrew. Signed with a monogram read "C. F.?", postscript "un million de
complimens, à Mme Mörner". The writer is therefore not certainly Düben; to identify.

The gloss is a positioned decipherment (checked on the image; *withdrawn 14 Nov 2026: decoded with key_c01 the cipher lags the gloss, see below*): the French sits over the groups it
renders, the scribe's strokes fall at sentence breaks under it ("517 | 584" where "Si bien..." starts,
"583 | 358" under "a propos de | prendre", "213 | 39" under "depart. | Les Suites"), and horizontal rules
fence off the unglossed lines (125L.09, 12-16; also 125R.05/11/12, 126.13). 56 75 100 135 517 is a preamble.

But it does not yield a fixed table:
- fb.py gets 0.61-0.64 against it (controls 0.985-1.0).
- For every group seen on 3+ glossed lines, no letter string is common to all their French lines (218 on 15
  lines: not even "de" or "es").
- Repeated plaintext takes different groups: "L: L: M: M:" over 555 215 424 526 (124R.08) and 584 143 401 171
  (125L.03), no constant difference; "l'Imperatrice" and "l'ordre" twice each with no shared groups.
- A few runs recur ("540 347" three times, "620 660" twice under "mariage" and once elsewhere).

*Withdrawn on 14 Nov 2026: the gloss is not positioned (it runs ahead of the cipher, about six lines by 125L.12) and one fixed key, key_c01, decodes the letter (14 Nov section). The paragraph is kept as the record of the reasoning.* So the values change through the text: an additive key, a table switched by sentence (the strokes and the
preamble could be indicators), or a book/keytext position code. A hand rebuild of a single table is not
possible, and there is no key yet to test on 6 Mar 1764.

**System B pooled**: 2,072 groups, 291 distinct (about 7 per symbol). A same-size homophonic control
(2,072 letters, 291 homophones) is still not recovered by homo.py (orders 4 and 5, chi-square and KL
letter penalties, 1.5M moves): e-flood or gibberish. The real pooled text was not judged.

## Brice Dudout's report (email of 27 Oct 2026)

Catalogue 450: Frederick II's letter of 3 March 1765 in this group is printed in the *Politische Correspondenz*,
vol. 24, no. 15458. That covers one letter only. Düben's own code letters (systems A and B above) are not affected. Next:
identify which K 259 images hold the 3 March 1765 letter and compare them with the PC text as a crib for its system.

## Decrypt audit, 16 Nov 2026

The audit (`research/decrypt_audit/`) applied the system B key to the two system B transcriptions and compared the letters with the text listed as the reading: 5 Oct 1764, 74 of 358 words depart (21%); 31 Dec 1764, 40 of 501 (8%); together 114 of 859. The system A texts and the 1771 fragments were not compared by the script. Each gap was traced to its groups with a snippet that decodes whole groups with `dudout/c04/key_systemB_c04.json` (the key the script itself chose as the best fit for both texts).

- What is compared is not a reading made from the key. For both letters the profile's `reading` is the transcription of the clear of the time (`tx/p1764-10-05.final.txt`, image 120; `dudout/c04/frozen/127-128_final.txt`, images 127-128), and the key was rebuilt from those clears. A departure therefore marks a place where the partial key does not regenerate the clear; nothing in the clear was changed to fit a decode, and no letter was found changed without a mark.
- Audit artefact. For 5 Oct the script used "longest match" on the characters: a group that the key lacks was cut into shorter signs (644 became 6, 4, 4 = "res os os"; 333 became 3, 3, 3 = "ne ne ne") and the line labels "119L.01" were read as groups (119 = "r"). For 31 Dec it split on spaces and dropped every group written with a mark (774' = "roi", 724' = "tion", 514?). With whole groups and the marks removed the figures are 76 of 358 (44 gaps) and 28 of 501 (19 gaps).
- Key partial, as recorded. Of the 44 gaps of 5 Oct, 18 touch a group with no value in key c04 (644, 180, 36, 734, 333 three times, 145, 209, 635, 566 twice, 397, 349, 728, 562, 552, 413, 438; 25 of the 821 groups have no value), e.g. 119L.06 "con 333 el" under "façon dont elle". Of the 19 gaps of 31 Dec, 2 do (481 150 761 under "Novembre"; 236).
- Key value shorter than or different from the clear: 9 gaps of 5 Oct and 4 of 31 Dec touch a group whose key value is empty, and 12 and 11 a group with a value that does not give the clear's letters. Examples: 387 = "on" where the clear has "l'honneur" (three times); 24 = "" where the clear has "be" (besoin, absorbe, beaucoup twice); 398 320 510 = "effi fi a" under "efficace". Some are the cipher and the clear differing in wording, as `dudout/c04/README.md` already says: 122L.04 the cipher gives "pro cu re[r]", the clear "accorder"; 118.03 the cipher repeats "pro pre".
- Transcription doubt: 5 gaps of 5 Oct and 2 of 31 Dec touch a group marked "?" in the transcription and no group without a value (118.01 "501?" under "jus[tice]").

Nothing was changed in the key files. The values that the clears suggest for 24, 333, 387 and 566 are in no file of this folder (the alignment table `dudout/c04/align_121-124L_to_127-128.json` gives 24 as empty and 333 as null), so they were not added. The figures are the same after as before. The file listed as the decryption of 5 Oct, `dudout/decode_1764-10-05.txt`, is the decode under the frozen key c03 of 12 Nov; no decode of that letter under c04 is in the folder. `outcome.method_basis` in the profile still describes only the 1771 fragments. Not checked: the system A texts, the transcriptions against the images, and which of the "value" gaps are key errors and which are differences between the cipher and the draft.

Marked on 16 Nov 2026: nothing. Both published texts are the clears of the time, so no word was marked inside them, and the four values the clears suggest (24, 333, 387, 566) were not added to any key. The one-line header saying that each file is a contemporary clear and not the output of the key was not added either: `tx/p1764-10-05.final.txt` and `dudout/c04/frozen/127-128_final.txt` are both listed with their SHA-256 in the pre-registration lists (`dudout/frozen/SHA256SUMS-PREREG`, `dudout/c04/frozen/SHA256SUMS-PREREG`), their hashes match today, and a header line would break that match. What each file is stands here and in the profile labels instead: the key's own output is `dudout/decode_1764-10-05.txt` (key c03) for 5 Oct 1764 and `dudout/c04/decode_121-124L_key_c04.txt` (key c04) for 31 Dec 1764. There is no write-up page.

## Riksarkivet K 259 images 87-89: the contributor's sure-word recounts (issue #1389, 7 Dec 2026, round 20; his figures, not re-run)

After our "recorded" comment Craig Vander Galien counted the Swedish report on images 87-89 (decoded column once; images 85-86 supply
evidence through *det mindre* at 88R12; a word is sure when the published key plus the written diacritics give its spelling or both
published transcriptions of the contemporary parallel give it in place; struck *ar* excluded, inserted *lika* once, supplied *att* and
*med* restored holes). First count: 411 cipher words, 327 sure, 48 probable, 33 restored, 3 unresolved, **79.56%** (witnessed part
87L01-88R12: 282 of 320, 88.12%; continuation to 89R05: 45 of 91, 49.45%). Second pass over every hole, with an independent check of each
promotion: 411 words, **392 sure (95.38%)**, 9 probable, 8 restored, 2 unresolved; witnessed part 313 of 320 (97.81%), continuation 79 of
91 (86.81%). The gain comes from code values attested outside this document (cipher/clear pairs and interlinear glosses of the System A
French letters of the same binder, test locations fixed before they were checked; Swedish-only values attested by the clear on 85-86;
e.g. 308 = gu from *de rigueur*, which makes both *Gud* sure) and seven ink re-reads (212 to 218 *det* at 87L01.15, 563 to 583
*Forssell* at 88L12.11, all five *Ehrensvard(s)* now 251 = eh).

He states the one condition that decides the threshold: three witnessed words are counted in the spelling of the contemporary Swedish
clear that the groups encode exactly (*gora* 86L.04, *gorde* 86L.07, *ei* 86R.09). Kept as the earlier forms *giora, giorde, ej* the count
is **389 of 411 (94.65%), under the bar**. Still open by his account: *emedlertid* 89L09.14 (first numeral 1 or 4), *plastret* (565 also
stands for *re* in *remerciments*), *Aborfors* (108 = a in *aliance* at 101R.10), and spelling-only cases (*ock/och*, *blef*, *Overste*,
*ej/ei*) in the continuation. The original *Chiffer n:o 1* key sheet or a clear of the continuation would settle them.

Here: recorded, not recomputed (his ledger, the sign table and the promotions are in his repository; images 87-89 are not reachable
from the review environment, and nine of the promotions rest on values from other letters of the binder, which we have not re-applied).
**Maintainer decision flagged:** the 95.38% depends on counting the three Swedish spellings as the clear gives them, and on values
promoted from the French letters; with the older spellings it is 94.65%. The target class (read in part) is unchanged. Page: none yet.

## Riksarkivet K 259 images 87-89: word count replayed and the spelling question checked on the image (issue #1389, 8 Dec 2026, round 26)

After our comment of 7 Dec (open: a replay from his word list; whether values from other letters of the binder and the spelling
convention are accepted) Craig Vander Galien published the word list and counter (`counts/` at commit b5d5deb). Filed in
`cvg_87-89/counts/`: `k259.tsv` (411 words, three class columns, the basis and review evidence of each of the 65 promotions),
`key_attestations.tsv`, `ink_verifications.tsv` and his README. His counter was not run; our own replay is
`cvg_87-89/replay/replay_counts.py` (output `.out`):

- Tallies: first count 327/411 (79.56%); second pass with the contemporary clear's spellings **392/411 (95.38%)** (9 probable,
  8 restored, 2 unresolved); with the earlier spellings 389/411 (94.65%). His figures hold.
- The groups of 409 rows (two are supplied words) were compared with the filed second-pass transcription `documents/87-89_v2.txt`
  over their spans: 398 agree; the 11 that differ are the announced ink re-reads (87L01.15 212 -> 218; the Ehrensvärd groups
  257 -> 251 at 87L09, 87R12, 88L11; 88L12.11 563 -> 583, recorded in `ink_verifications.tsv`), five rows offset by our parser
  dropping the supralinear insertion on 89L05, and one notation difference (111/411). So the word list is the transcription
  plus the re-reads.
- Promotions by basis: values attested in the System A French letters of the binder (clear or interlinear gloss) 18 + 6 + 4 + 2;
  the Swedish clear on 85-86 12; both 13 more in mixed rows; ink re-reads alone 2. The French-letter values are values of the same
  key (System A) attested by cipher/clear pairs elsewhere in the binder, which is the usual route for a known key; accepted.
- **The spelling question, checked on the image** (Riksarkivet IIIF A0073297_00086 at full size, 6600 x 4168, fetched 8 Dec 2026):
  the fair copy reads **"torde göra sina saker"** (86L.04), **"jag gorde om konungens"** (86L.07) and **"nu ei talar om annat än
  omstöpning af alt"** (86R.09). The three spellings he counts are the clear's own, and the cipher spells them the same way
  (306 490¨ 107; 306 490 218; 252). Kept as *giöra, giorde, ej* they would be words the manuscript does not write, so the
  95.38% count is the right one here. Note: his filed `documents/85-86-swedish_v2.txt` has these lines wrong (86L.04 "offra",
  86L.07 "giorde", 86R.09 "de tala om"); his `swedish.md` parallel and `ink_verifications.tsv` have them right. (9 Dec 2026, issue #1389: corrected in his release v1.0.1, commit b52dfa8, as `documents/85-86-swedish_v3.txt` with an `ERRATA.md`; both copied into `cvg_87-89/` with the same rewording of the review-file line as v2. v2 stays as the frozen input of his checks; he reports that no count or p-value changes. Our image note above has *talar* at 86R.09 where v2 and v3 have *tala*; one letter of the clear, outside the cipher count, not re-checked.) Also seen on the
  image of 87 (reduced to half size): 87L03 and 87L11 have 251 before 562 578 as the re-reads say; 87L09.12 looks the same but
  is not certain at that size.

**Result for images 87-89:** 392 of 411 cipher words sure, **95.38%**, over the read bar on the count; open are *[429°?]* at
87L01.3 (once, unattested), *emedlertid* at 89L09.14 (first numeral 1 or 4), *Aborfors* and the date numeral 724 in the
dateline, *plåstret* (565 = re elsewhere), the spelling-only cases *ock*, *blef*, *Överste*, *ej* in the continuation, and the
restored *att*, *med*, *det*, *Samma*, *lika*, *ej*, *förestälte*, *inför* (each counted as a hole). The witnessed part
87L01-88R12 has 313 of 320 sure; the unwitnessed continuation 79 of 91 (86.81%). This is one letter of the binder; the target as a
whole stays in progress (other letters read in part or open), so no page is written now. When the target is written up, this
letter is "read" on the contributor's word list as replayed here, with the transcription spot-checked on images 86 and 87 only.

## Round 37 (10 Dec 2026): Viktor Kvant's 5 Dec keys compared with Dudout's, and a third reading of 90R

Maintainer session, from the issue #1313 and #1594 close-out list (items N28 and N6).

- **His keys of the two ciphers against Dudout's (N28).** The rest of Zenodo 10.5281/zenodo.24869522 (scripts,
  transcription zip; PDF not fetched) was downloaded and checked against its SHA256SUMS (all match), then not kept; the key
  files were already in `kvant_90R-93L/zenodo_24869522/` (round 29). `kvant_90R-93L/keycompare_2026-12-10/compare_keys.py`
  (output `compare_keys.out`, differences in `differences.tsv`) compares value by value, per code present in both keys:
  - Chiffre n:o 2 (system B), his `c2_nyckel_full.tsv` (194 codes) against Dudout's `key_systemB_c04.json` (265 codes):
    176 in both; 98 the same value, 46 nested (one value contains the other: 101 continu / nu, 228 ui / qui, 114 on / ont),
    19 different (e.g. 226 qui / nous, 118 nnentae / vi, 43 uxn / no), 12 a value in one key only, 1 null in both. Where
    both give a value, 144 of 163 agree or nest (0.883).
  - Chiffre n:o 1 (system A), his `c1_nyckel_full.tsv` (452 codes) against key_c02 (324): 304 in both; 195 same, 67 nested,
    21 different, 6 a value in one only, 15 null in both (262 of 283 agree or nest, 0.926); against key_c01 (217): 213 in
    both; 114 same, 51 nested, 28 different.
  - Control: his n:o 2 key against key_c02 (the other system): 74 codes in both, 0 the same value, 3 nested.
  The two reconstructions, made independently, agree on most values; the differences are mostly where his automatic
  alignment cut a syllable value differently, and a few single values (`differences.tsv`). Nothing in Dudout's keys is
  changed by this.
- **Third reading of the 186 places (N6), page 90R only.** `kvant_90R-93L/third_reading_2026-12-10.tsv`: the 37 places of
  90R read a third time on IIIF crops (full size, bands of five lines at two thirds of full resolution, A0073297_00090):
  10 as the merged copy, 8 leaning to it, 4 leaning to D, 1 split (90R02 g14 167 as merged, g15 650 as D), 14 not
  decidable from the scan (the open 3 against 0, 5 against 3, 8 against 9 in this hand: 90R01 g3 is 170 or 173, not 171;
  90R12 g18 370 or 373; 90R02 g22 703 or 709). 90R13 g14: merged 421 is right; D's 334 there is a one-place shift. The
  other 149 places (91L-93L) were not read; the 90R-93L count is not re-run (621 of 742 by his marked reading, 641 sure of
  about 858 with key_c02, unchanged). Even at full IIIF size the shapes leave about two places in five undecided on 90R,
  so a third reading of the rest is unlikely to settle the count without a better image or a reader at the original.
- **PR #1851 (minimumnz, 11-12 Dec 2026): a further reading of disputed groups on all six pages** (`sysA_1616/letter90/*-third-reading.tsv`,
  `replay_third_reading.py`): 69 groups changed in 46 lines of D, 14 rows of D's reading now replay with witnessed values only
  (`witnessed-reading-gains.tsv`). On 90R it agrees with the round 37 reading at 4 places, decides 6 left open there and
  differs at 3 (90R05 g2, 90R13 g5, 90R17 g10; see the comparison note at the end of `sysA_1616/letter90/README.md`).
  The word count is not re-run.

## Remaining gaps

Each line names its blocker (README Conventions; types in `docs/_check_writeup.py`). Rewritten 27 Nov 2026 at the merge of
PR #759, from the sections below; nothing in it is new evidence.

- *Closed 2 Dec 2026 (issue #1160): the cipher of 6 Mar 1764 after 103L.08 is in this volume, on 104R-105L (section of 2 Dec
  2026 at the end). Until then this line said it was not in the volume ("104R opens a letter of its own"), which was wrong.*
  Both system A letters of the old catalogue 1616 are read through their decipherments of the time: 6 Mar 1764 in full
  (101R-102L, 321 of 321 cipher words, and 104R-105L, 304 of 304 words of the clear), 15 Nov 1765 359 of 360.
- System A, 15 Nov 1765, the writer "C. F.?" - blocker: needs-physical-access; the monogram does not identify him and no other
  source in this volume names him, so it needs another source.
- System A key (key_c01 and key_c02) - blocker: open-codes; both letters of catalogue 1616 read through their period
  decipherments, only key values stay open. key_c01 gives 0.452 / 0.464 of their cipher words (sure groups only), 0.548 /
  0.586 with the 38 values of `sysA_1616/close1616/key_c01_plus_1616.json`; key_c01 is partial (197 groups with a value)
  and values recur that are not unanimous (448 on, 351 kie, 581 sama, 423 mes, 106 aj, 396 limp, 352 ontje, 397 lo, 494 so).
  Not settled: 125R.13 (seven groups no gloss covers and the key does not read), 126.12 (533 and 212 no value), group 400
  (dropped as empty in key_c01; key_c02 reads it "la"); two group readings doubtful on the images (101 L09 last group 187 or
  184; 96 L02 409 or 609).
- System B, 5 Oct and 31 Dec 1764 - blocker: open-codes; both letters are read through their clears, only key values stay
  open. Done for the two letters of the Chiffer n:o 2 folder (key rebuilt and tested on 12 Nov, re-tested and completed on
  13 Nov against the clear on 127-128; see the 12 and 13 Nov sections below). Open: the 12 key tokens with no value (dates,
  236, 339, 55, 234) and the single-occurrence values of key c04, which no further text tests.
- Chiffer n:o 1, 15 June 1764 (108R-110R) - blocker: not-attempted; workable from the online images. Done through its clear
  109R-110L (14 Nov, PR #582; strict 337 of 342 words). Open: the end of the cipher on 110R is not in the frozen
  transcription; 74 groups differ between the two passes.
- Chiffer n:o 1, 15/4 May 1764 (105R, 106L, 107R, 108L line 1) - blocker: open-codes; the text is read, only key values and
  doubtful groups stay open. Done through its contemporary decipherment 106R-107L (17 Nov, `sysA_1616/may1764/`; 415 of 418
  words sure, 0.993), after key_c02 passed its pre-registered test there. Open: 58 cipher groups stay marked doubtful;
  key_c02 decodes about 0.80 of the clear's letters.
- Chiffer n:o 1, 104R-105L: the second part of the 6 Mar 1764 letter (not a letter of 15 May; 2 Dec 2026, issue #1160) -
  blocker: open-codes; the text is read through its period clear 103L.08-103R.13 (304 of 304 words), only key values and
  doubtful groups stay open: key_c02 gives 232 of the 304 words sure (0.763; `maint_2026-12-02/`); 24 of 557 groups have no
  value in key_c02 (e.g. 429, 539, 603); 105L05 g1-g8 and 105L07 blotted and overwritten; the Swedish text below 105L.14
  and the margin of 105L are not transcribed.
- Chiffer n:o 1, 90R-93L (undated) - blocker: open-codes; the letter reads, and the open values are still workable (a period
  clear would settle most of them). Read in part with key_c02, no period clear found (`sysA_1616/letter90/check_c02/`; 641
  sure and 93 probable of about 858 words, sure 0.747). Open: words on values read by sense here and never met in a clear, on
  the 30 conjectured values and on 252, 355, 360, 405; the 30 Jan clear on 94-95 is not its decipherment. Round 32: his marked reading gives 621 read of 742 words (83.7%); his transcription D and the merged copy differ at 186 places (`kvant_90R-93L/compare_D_merged.tsv`), to be read a third time on the image. Round 37: the 37 places of 90R read a third time (`kvant_90R-93L/third_reading_2026-12-10.tsv`: 10 merged, 8 lean merged, 4 lean D, 1 split, 14 undecidable on the scan); the 149 places of 91L-93L not read; the count is not re-run.
- Chiffer n:o 1, 20/31 Aug 1764 (cipher 112L, 114R, 115, 112R top) - blocker: not-attempted; workable from the files in the
  folder. The contemporary decipherment 116-117 is transcribed twice and key_c02 was tested on it (FAIL at the 0.85 bar,
  `sysA_1616/aug1764/`). English translation of the clear made from its transcription at the PR #1022 integration (27 Nov
  2026, `sysA_1616/aug1764/translation_116-117_en.md`; no image check). Open: no strict count or summary of the letter through
  its clear.
- Chiffer n:o 1, 87-89 - *Updated 8 Dec 2026 (round 26): sure-word count replayed, 392 of 411 (95.38%); the open words are listed in the round 26 section; blocker for them: no-key-material (no key sheet of Chiffer n:o 1 and no clear of the continuation 88R12-89R05). The text from here to the end of this item is earlier.* *Corrected 7 Dec 2026 (issue #1389): it is system A, in Swedish, paired with the fair copy on 85-86 (section at the end); the statement that follows this was wrong.* ~~Not system A (key_c01 and key_c02 give no
  French on 87L; other hand); no clear identified (94-95 may belong to it)~~; what is open now: ~~a sure-word count of 87-89 by the 19 Nov rule~~ (done 8 Dec 2026), the continuation 88R12-89R05 with no clear witness, ~~a comparison of the contributor's transcription with the images~~ (spot-checked on 86 and 87, 8 Dec 2026; not collated), and the tables at 218-220 (range-checked only) - blocker: no-key-material (the tables at 218-220: not-attempted).
- Other clear pages of the volume - blocker: not-attempted. Read them for any that is a true decipherment (no compositional
  corrections).

## Escalation

- Siblings: the clear pages filed with the ciphers are decipherments for 96 (97R-99L), 6 Mar 1764 (102R-103R), 5 Oct
  1764 (120) and 31 Dec 1764 (127-128); the earlier "no fit" for 6 Mar and 5 Oct is withdrawn. 109R-110L is the decipherment of
  15 June 1764 (PR #582). The other clear pages (106R-107L, 116-117, 94-95) are not yet checked. *27 Nov 2026 (merge of
  PR #759): since then 106R-107L was shown to be the decipherment of 15/4 May 1764 and 116-117 that of 20/31 Aug 1764
  (17 Nov sections); 94-95 is not the decipherment of 90R-93L; whether it belongs to 87-89 is open.*
- Known keys: the three tables at 218-220 were checked by value range only; a group-by-group test is
  still to do once some values are known.
- Print: no edition found (web search 26 Oct 2026); check Svenska Akademiens Handlingar 29 and the
  Malmström / Odhner literature on Lovisa Ulrika's 1764-66 intrigues for printed extracts.

## Bryan Payne / Codex contribution, 28 October 2026

Additional research is preserved in [payne2026/NOTES.md](payne2026/NOTES.md), with a concise [report](payne2026/REPORT.md). It adds the 870-group preliminary May transcription, preliminary tables 218–220, samples of the 162–168 vocabulary key, the public F474 page map and archival leads. Key 219 positively matches the separate printed February 1771 fragment cited on the sheet: [source and literal readings](payne2026/KEY219_PROVENANCE.md). This supplies a fragment decode only; neither the May letter nor the whole 1771 letter is claimed read. Existing research above is preserved; the contribution's provisional 126 pairing does not replace the positioned-gloss work above. Failed-control outputs remain unaccepted.

## 12 Nov 2026 — system B key rebuilt and passed a held-out test; 121-124L read in part (Brice Dudout, Claude Opus 5.5)

Worked in `dudout/` (see `dudout/README.md`). The 120 clear is the plaintext of the 5 Oct 1764 cipher (118-119R)
(it carries struck and rewritten phrases and omits the closing formula, so it is a draft of the letter, not certainly a
clerk's decipherment; the contributor calls it the decipherment): the cipher's repeats fall at the clear's repeats (155.453 = Votre Majesté at 0.36/0.52/0.90/0.97 vs 0.34/0.52/0.93/1.00;
403.240.709 = dis-po-si- at 0.21/0.73 vs 0.21/0.74). System B is a fixed two-part syllabic nomenclator with homophones
(614 n, 119 r, 354 e, 136 de, 453 majesté, 54 interet; 549 = apostrophe, 9 = j; not all groups under 100 are nulls).
A key built by anchored EM alignment on 118.00-119L.06 only was measured once, as pre-registered, on the held-out
119L.07-119R.05 (328 groups): 0.563 against 400 controls (max 0.083). With 25 values added afterwards from context,
121-124L (to "mon cher Comte": Count Osterman, the Empress's support for the King at the coming Diet, Düben's failure
"ce n'est assurément pas ma faute") is read in part: 442 of 744 word tokens sure (59.4% by the README rule: the 77 probable
words use the 25 context values or restored letters and are holes); the contributor's sure + probable count is about 70%.
This withdraws, for system B, "the clear pages do not decipher the ciphers" and the 5 Oct "not a decipherment" verdict above
(the draft is the cipher's plaintext).

### System A claim of issue #437 (Brice Dudout, 11 Nov 2026), not verifiable here

*Superseded on 14 Nov 2026: the key and scripts came with PR #566 and the claim is checked in the 14 Nov section below.*

The issue says that both system A letters (6 Mar 1764; 15 Nov 1765) were deciphered at the time, that the gloss of 15 Nov
1765 runs ahead of the cipher by one to three lines, and that one fixed key (key_c01, 217 values, rebuilt from image 96 and
the clear 97R-99L) reads both (coverage 0.544 against controls max 0.061; 0.261 against 0.043). Its key, its transcription of
101 d and its scripts are not in the repository nor in PR #477. Not checked: the key, the coverage figures, the 28 anchors, the
offset beyond six printed lines, the "unglossed lines". Checked on this repository's own transcriptions, without his key
(12 Nov 2026): over the whole 15 Nov 1765 letter, of 450 pairs (cipher group seen 6 times or more against a gloss word seen
4 times or more, by position in the text), the two best are exactly the issue's values, 540 = que and 218 = de (mean position
gap 0.0103 and 0.0114; 100 shuffles of the cipher give a best of 0.0122 or worse), so these two groups behave as fixed
values through the letter; for 6 Mar 1764, 107 = a ranks third and 218 = de, 540 = que are not distinguishable from shuffles;
the six decoded lines printed in the issue use one table without a conflict (19 values used two or three times) and
124R.07 decodes "de rien ajouter a ce que j'ai eu l'honneur" where the gloss line 124R.07G begins "a ce que", the direction
of the claimed offset. This is support for "values do not vary" on two values, not a decipherment. The statement "values
vary through the text" above is left as written until the key is shared; catalogue 1616 is not changed to "existing
decipherment".

### Integration check (12 Nov 2026)

Reproduced: `dudout/scripts/measure.py` (seed 450, start 978) gives M 0.5633 on 328 held-out groups (255 known), controls
max 0.0833 (permuted keys) and 0.0756 (shuffled text), margin 0.480; my own decoder gives the same decoded string as
`measure_result.json`. The frozen SHA-256 values match all ten present files (the clear on 120 is Daniel's file, unchanged).
No held-out group uses a key value that is absent from the build part (0 of 255). The order of events (hash list before the
measure) is by the contributor's record. anchors_final.json holds 29 entries, not 26. Corrections made: the 120 clear is a
draft (above); 121-124L strict share 59.4% (70% labelled the contributor's); the contributor's own "Status: read in part"
line in `dudout/README.md` was reworded; the target status stays **in progress** because system A and 40% of 121-124L are open
without an outside blocker. Not checked: the held-out and build transcriptions against the Riksarkivet images; the 121-124L
reading beyond the sample read. No write-up page is written until system A or the escalation steps are done (a system-B page
is owed if the maintainer wants one). The 25 post-measure values are not validated by a second held-out text.

## 13 Nov 2026 — the clear of 121-124L is on images 127-128 (Brice Dudout, Claude Opus 5.5)

Images 127-128 ("Tillhör brev av den 31/12 1764") are the clear of the 31 Dec 1764 Chiffer n:o 2 letter (121, 122L, 123R,
124L, then 122R). This withdraws "No decipherment" for that document. One pre-registered re-test of the frozen 12 Nov
system B key (built on 118.00-119L.06 only) against this new clear, transcribed twice and hashed first: M 0.5353 vs
400 controls max 0.0593 (same metric and thresholds as on 12 Nov). Fourteen of 15 values read from context before the clear
was seen are confirmed. Key completed by alignment (dudout/c04/key_systemB_c04.json, 1,236 of 1,247 groups); the 5 Oct letter,
not used for those changes, rises from 0.699 to 0.825 against its clear. The letter is read from its contemporary clear;
system B now has no text without a clear in this volume. System A (6 Mar 1764, 15 Nov 1765) unchanged. See dudout/c04/README.md.

### Integration check of the 13 Nov contribution (PR #541, 13 Nov 2026)

Reproduced: `dudout/c04/scripts/measure_clair.py`, run with its paths pointed at the repository files (key_c03 =
`dudout/key_systemB_c03.json`, c03b_ajouts = `dudout/key_systemB_c03b_additions.json`, lecture_121-124L =
`tx/c-chiffer2-121-124.txt`, clear = `dudout/c04/frozen/127-128_norm.txt`), gives exactly M 0.5353 (1,032 of 1,247 groups
known; permuted keys max 0.0593, shuffled orders max 0.0586) and 0.6943 with the 25 context values. All ten SHA-256 values
in `dudout/c04/frozen/SHA256SUMS-PREREG` match the files (the lexicon line is `lang/lexicons/fr.json.gz`). The re-tested key
`key_systemB_c03.json` carries the hash frozen on 12 Nov and was committed in PR #477 on 12 Nov, before the 127-128
identification, so the key side of the test is externally dated; the order of events within 13 Nov (N_draft before the clear
was seen, the amendment before the clear was transcribed) is by the contributor's record. The 121-124L cipher had already
been decoded on 12 Nov with this key and 25 context values (declared by the contributor); the clear was not.

Own decoder (written from the key files, not importing the contributor's): c03 0.5353, c03 + additions 0.6943, c04 0.9461
against the 127-128 clear (the last is circular: c04 was completed from that clear). Unknown to c04: 12 group tokens (236 x3,
481, 150, 761, 790, 315, 339, 234, 55, and a stray "2" on 122R.00 that the contributor's parser skips). 5 Oct 1764 (118-119R)
against `tx/p1764-10-05.final.txt` normalised here (1,626 letters): c03 0.733, c04 0.854; the contributor's 0.699 -> 0.825
used another normalisation of the 120 clear; the rise of about 0.12 on a letter not used to build c04 reproduces.
Of the 15 N_draft values, 14 agree with key c04 (62 is "affair", not "vu"); several of the 14 rest on one occurrence in the
alignment (6, 40, 202, 376, 505), so "confirmed" means "agrees with the completed key".

Images (Riksarkivet IIIF, `lbiiif.riksarkivet.se/arkis!A0073297_00121`, `_00127`, `_00128`, full/max, curl, no bot check):
121 lines 1-4 and 13-14 (117 groups) agree with `tx/c-chiffer2-121-124.txt`, including the date groups 481 150 761 and 790;
127 is the clear as transcribed (head note "Tillhör brev av den 31/12 1764 und: 28 Jan 765", lines 1-10 and 19, 25 checked;
the interlinear "laisse" over a struck word on 127.19 and "equelala" on 127.25 are as transcribed).

Strict count of 121-124L, read through its period clear: 612 of 613 word tokens of the clear (elisions split) are sure;
the one hole is "equelala" (127.25 "et tres equelala verité"; the cipher has e-qu-el-a-la), whose sense is not settled
(the English translation marks it [?]). Read share 0.998. Method for this letter: read from existing decipherment (the
contemporary clear); the key c04 is the project's addition and stays partial (1,236 of 1,247 groups; about 100 values
added or corrected after the measure, many on one occurrence). Date groups 481 150 761 ("28 Novembre"), 790 + 315 ("31"),
and 236, 339, 55, 234 have no value.

"System B now has no text without a clear in this volume" holds for the Chiffer n:o 2 folder (118-127): its two system B
letters, 5 Oct 1764 and 31 Dec 1764, both have their clear (120, 127-128). The Chiffer n:o 1 letters 87-117 are not all
transcribed or profiled, so it is not checked that none of them is in system B.

The target stays **Status: in progress**: system A (6 Mar 1764 and 15 Nov 1765) is open with workable gaps, and the key of
issue #437 is still not in the repository. No page yet.

## 14 Nov 2026 — system A key key_c01 and the scripts of issue #437 (PR #566, Brice Dudout)

Files in `dudout/system_a/` (text only; README there). Transcriptions by one reader, an AI agent, not checked by a
palaeographer. `key_c01.json`: 217 groups (197 with a value; 20 empty, as nulls: 17 groups below 100 and 100, 400, 508; 16 = mo is the one
group below 100 with a value), a one-part syllabic
nomenclator with homophones (e.g. 107 a, 218/213 de, 540 que, 536 Panin, 569 roi, 158 Breteuil, 679 vous, 285 faire),
rebuilt by anchored EM alignment (`scripts/align_em.py`, 28 hand anchors in `anchors_c01.json`) from letter 96 + 97L
(`transcr/i096.txt`, `i097g.txt`, the letter beginning 15.73.100.347.503.401.107.536, early 1764) and its contemporary clear
97R + 98L + 99L (`clears/L096_clear_contemporary.txt`; archivist's note on 97R). `PROTOCOLE.md` is dated 27 Oct 2026 02:20,
before any decoding, by the contributor's record (no outside timestamp); it plans tests of the key tables 218-220 with a
"the key reads" bar, not the EM key, and no threshold was declared for the held-out check below.

- Held-out check on 101R (6 Mar 1764, `transcr/i101d.txt`) against its clear on 102R (`clears/L101_clear_contemporary.txt`,
  first page only): 178 of 232 known groups agree (0.767); three permuted keys 0.224-0.254 (`validation/`). No group of the key
  comes from 101R.
- `scripts/check2.py` on this repository's own transcriptions: 15 Nov 1765 against its gloss, 704 groups, coverage 0.776,
  0.545 against 200 permuted keys (max 0.061); 6 Mar 1764 against 102R-103R, 605 groups, 0.807, 0.261 (max 0.043; the clear
  is about 2.6 times longer than the cipher on 101R-102L, which covers it to 103L.08).
- The 15 Nov 1765 gloss is complete and runs ahead of the cipher; the "unglossed" lines carry text glossed above earlier lines.
- Nothing is claimed as a new reading: both letters were deciphered at the time. Method for them: read from existing
  decipherment; key partial.

### Integration check (14 Nov 2026)

Reproduced (scripts read first, run with `python3 -I` in the worktree): all 26 SHA-256 values in `SHA256SUMS` match;
`check2.py` gives exactly 704 / 0.776 / 0.545 / max 0.061 / mean 0.037 and 605 / 0.807 / 0.261 / max 0.043 / mean 0.025;
`check.py` gives the issue's 703 groups and 0.544 (its parser skips one group that `check2.py` keeps). Every one of the 217
key groups occurs in the 96/97L transcriptions; none was taken from 101R.

Not reproducible from a script: the 0.767 of the held-out check. The script that made `validation/val_L101.json` (an alignment
of 101R to its clear) is not in the PR. Recounted from that file: 175 of 228 groups with a key value agree (0.768); the three
control files give 0.214, 0.224, 0.225. Each control file holds its own alignment path, so the alignment was refitted with each
key: the measure is how well a key-guided alignment fits the clear, matched by its controls, not a decode compared word for word.

Own decoder (written from `key_c01.json`, not importing the contributor's code): 101R decoded with the key against the 102R
clear, share of clear letters in matching blocks of 4 letters or more, 0.325 against 200 permuted keys (max 0.062, mean 0.034).
The raw decode reads as the clear: "...deavoirrecu ... nsieurpanin maaprevenu ... ilmaavoitappel ... etcon..catparmesdi ...
luiavoitmar[que] ... nouv de ... luisisoit delapeine ..." against "Deux jours avant d'avoir reçu ... Monsieur Panin m'a prevenu
... Il m'avoit appellé exprès et commença par me dire qu'on lui avoit mandé une nouvelle de Stockholm qui lui faisoit de la
peine". On 96 itself (training) the same score is 0.363. Lines of 15 Nov 1765 without a gloss, decoded by me: 125L.12
"...tacheraaucon[tra]i[r]edeycon..." = gloss of 125L.06-07 "tachera au contraire d'y contribuer"; 125L.15
"edecette‹614›tativenepourraquenet" = gloss of 125L.10-11 "de cette tentative ne pourra qu'en être"; 125R.11
"...rter...dre..sama..andrele..decemois" = gloss of 125R.10 "porter l'ordre de St André le 30 de ce mois"; 126.13
"...enresulimpter..." = gloss of 126.12 "qui en Resulteront". The offset is about one line at 124R.07 and about six by 125L.12.

Images (Riksarkivet IIIF, `lbiiif.riksarkivet.se/arkis!A0073297_00101` and `_00096`, full/max, curl, no bot check): 101R
lines 1, 9 and 14 (60 groups) and 96 lines 1-3 (54 groups): 112 of 114 agree; doubtful on the image: 101R L09 last group
(transcribed 187, could be 184) and 96 L02 group 16 (transcribed 409, could be 609). The 102R clear was not compared with
its image.

Corrections made here: "the clear pages do not decipher the ciphers", "the gloss is a positioned decipherment" and "the values
change through the text" are withdrawn for system A; profile: documents 6 Mar 1764 and 15 Nov 1765 now carry their period
decipherments (read in part until the strict counts and translations are made), system types nomenclator / syllabic /
homophonic, key_c01 added to `key_file`, credit and two solution steps. The contributor's README calls `PROTOCOLE.md` "the plan
written before any decoding": it is that by the contributor's record, and it does not cover the key_c01 method or the 101R check.

The target stays **Status: in progress**: what remains for system A (strict counts and translations of the two period
decipherments, the cipher of the rest of the 6 Mar clear) and the other Chiffer n:o 1 letters with filed clears are workable,
not outside-blocked. No page yet.

## 14 Nov 2026 (second contribution) — key_c01 passes a pre-registered test on the 15 June 1764 letter (Brice Dudout, Claude Opus 5.5)

Files in `dudout/system_a/june1764/` and `dudout/system_a/INVENTORY_chiffer1.md`; script `dudout/system_a/scripts/val_L101.py`.

- Inventory of Chiffer n:o 1 (images 85-117) from the full-size images: table in `INVENTORY_chiffer1.md`. Letters with a filed clear:
  96 (97R-99L), 6 Mar 1764 (102R-103R), 15/4 May 1764 (106R-107L), 15 June 1764 (109R-110L), 20/31 Aug 1764 (116-117).
  Without an identified clear: 87-89 (value profile unlike system A) and 90R-93L (system A profile); 94-95 is a clear letter of
  30 Jan [1764] that may belong to one of them.
- **15 June 1764** (108R "St Petersbourg ce 15. Juin 1764", clear opening, then cipher on 108R-109L, end on 110R). Never seen by the key.
  `PREREG.md` hashed before transcription (key by SHA-256, one measure = the check2.py metric with seed 1764, 200 permuted keys,
  bar M >= 0.15 and >= controls max + 0.10, justified there); amendment with the transcription hashes before the decode.
  Cipher transcribed twice (second pass by a blind sub-agent; 478 groups alike, 74 differ, first reading kept with "?"), clear
  twice. **M 0.383 against controls max 0.057 (mean 0.035): pass.** The raw decode reads as the clear ("primo parceque je ne veux
  pas reveiller mal apropos ... l'Imperatrice ... la situation du Roy ... Elle concerte avec le Roi de Prusse ... tout se sait ...
  un mot ... sans dessein devant ... produit un effet que toutes negociations ne pourront ...").
- The clear runs past the cipher of 108R-109L; the rest ("de la tromper ... conscience. Je pourrai bientot quitter Pettersbourg
  ... un homme ruiné") is enciphered on 110R (three lines at the top, four inside a clear paragraph), placed by a decode made after
  the measure. The decipherer's meaningless string "ritedriibsdoucle" (110L.03) sits where the cipher decodes "ri te ... s doute".
- Reading through the contemporary clear: 342 word tokens, 337 sure, 4 probable, 1 unresolved: read by sense 99.7 % -> read
  (method: existing decipherment). English translation in `reading_1764-06-15_en.md`.
- `scripts/val_L101.py` is the missing producer of `validation/val_L101.json`: align_em.py with key_c01 as hard anchors, 1 iteration,
  ratio 2.7; it reproduces the stored path exactly (320/320) and gives 175/228 = 0.768. The stored control files are not reproduced
  by the same settings (0.231, 0.247, 0.247 vs 0.214-0.225).
- Not done: strict counts and translations of the 6 Mar 1764 and 15 Nov 1765 period decipherments; the other Chiffer n:o 1 letters.

## Integration check (14 Nov 2026, PR #582)

Checked by the project on the merged files; the contributor's section above is unchanged.

| claim | contributor | ours | how |
|---|---|---|---|
| hashes | PREREG c941c974... (text above the amendment), amendment set of 5, key 3fcecea8... | all match; the 26 lines of `SHA256SUMS` (PR #566) still match | sha256sum; `head` rule of `june1764/README.md` |
| the one measure, 15 June 1764 | 511 groups, coverage 0.761, 1,465 clear letters, M 0.3829, controls max 0.0573, mean 0.0347: pass | identical | `measure_june.py` run with `python3 -I` in a scratch copy |
| key has no group from 108-110 | yes | key_c01.json is byte-identical to the file of PR #566 (same SHA-256), whose groups all come from 96/97L; 133 of the 220 group types of the June cipher have a key value | hash; own count |
| own measure | - | own decoder, share of decoded 5-letter windows found anywhere in the clear: 0.380 against 200 permuted keys max 0.061 (mean 0.028) | own script |
| the decode reads | "primo parceque je ne veux pas reveiller mal apropos ..." | yes: "primoparcequekieneveupasreveillermal ... limperat[rice] ... lasituationduroy ... elleconce[r]te[av]ecleroide ... toutses[ait] ... unmot ... produitunef[f]etquetoutes ..." | `outputs/measure_result.txt` and own decode |
| images | - | 108R.01-04 compared with the Riksarkivet image (63 groups): 60 agree, the 3 others are the ones the transcription already marks "?" (108R.03); clear 109R.01-05 agrees | IIIF A0073297_00108, _00109 |
| word count of the clear | 342 word tokens: 337 sure, 4 probable, 1 unresolved; "read by sense 341/342 = 99.7 %" | 342 tokens recounted; **strict share 337/342 = 98.5 %** (sure words only; the 4 probable words and the unresolved string are holes) | own count |
| `val_L101.py` | reproduces the stored path 320/320; 175/228 = 0.768; controls 0.231, 0.247, 0.247, the stored control files not reproduced | identical: 175/228, path 320 of 320, controls 53/229, 55/223, 56/227; the stored control files count 0.214, 0.224, 0.225 | script run in a scratch copy |

- **Is it a pre-registered test?** By what the files show, yes: a written plan names the key by hash, the one measure, the
  number of controls and the seed, and a bar with its reasons; the plan's hash is filed apart from the amendment that
  freezes the transcriptions and the script. The order of events (plan 04:15, amendment 04:33, one commit 04:48 CET on
  14 Nov 2026) is by the contributor's record; nothing outside stamps it. Two limits to state with the result: the
  measuring script was hashed in the amendment, after the transcription and before the decode, not with the plan; and
  the bar (M at least 0.15 and at least 0.10 above the best control) was chosen with four earlier scores of the same
  key on the same measure in hand, so it is a low bar. The result does not lean on the bar: 0.383 is more than six times
  the best control and above the 0.363 of the training letter.
- **What it changes.** key_c01 now has two letters it never saw decoding as their filed clears: 101R (held out, no bar
  declared, PR #566) and 15 June 1764 (bar declared beforehand, passed). The 101R figure of record is 175/228 = 0.768;
  its controls with the reconstructed settings are 0.231-0.247, and the three stored control files are kept as filed,
  unreproduced.
- **The 15 June 1764 letter.** Text: the decipherment of the time on 109R + 110L (method: read from existing
  decipherment). Strict share 98.5 % (337 of 342); 99.7 % is the contributor's figure with the four probable words
  counted. Not settled: the cipher lines on 110R that carry the end of the letter were read once, after the measure,
  and are not in the frozen transcription; 74 of the 552 groups of 108R-109L differ between the two passes and stand
  as first readings.
- **Inventory.** `dudout/system_a/INVENTORY_chiffer1.md` is the contributor's survey; not re-checked image by image
  here. It supersedes the line "transcribe the other cipher letters (87-95, 100, 104-117)" under Remaining gaps.

The target stays **Status: in progress**: the strict counts and translations of the 6 Mar 1764 and 15 Nov 1765
decipherments, the letters of Chiffer n:o 1 with a filed clear (15 May, 20/31 Aug 1764, 100R) and the two without one
(87-89, 90R-93L) are all workable from the online images. No page yet.

## 14 Nov 2026 (third contribution) — catalogue 1616: the two system A decipherments counted and translated; 100R is the end of letter 96 (Arya Sanketbhai Patel)

Files in `sysA_1616/` (README there). Images used: Riksarkivet IIIF A0073297_00100-00103, _00124-00126 at full size;
_00087, _00090, _00104 at 1800 px.

- **Prior art** (web search 14 Nov 2026: Düben / Gyldenstolpe / Panin / Lovisa Ulrika / cipher 1764, cryptiana, DECODE):
  no printed edition or calendar of either letter found; nothing on cryptiana. Same result as 26 Oct.
- **6 Mar 1764 read through its clear of the time** (`sysA_1616/reading_1764-03-06.md`): the clear 102R-103R compared
  with the images line by line, agrees with `tx/p1764-03-06.txt`. Strict count 622 words, one doubtful ("la", 103R.03,
  overwritten): read share 0.998. English translation and summary there. key_c01 places all 33 number lines of
  101R-102L in order against the clear, from 102R.01 to 103L.08 "Il reitera a" (`decode_1764-03-06_key_c01.txt`).
- **The cipher of the rest of the 6 Mar letter (103L.08-103R.13, 304 of the 622 words) is not in the volume as far as
  checked.** 102L ends mid-sentence with blank paper below. 100R, the candidate named above, is not it (next point);
  87, 90R and 104R each open a letter of their own. That part survives in its clear only.
- **100R is the end of letter 96** (the training letter of key_c01): new transcription `sysA_1616/c100R_letter96_end.txt`
  (11 lines, 197 groups, one pass). 97L ends "...453.630.497" and 100R begins "453.630.498" (the last groups repeated at
  the head of the page). Decoded with key_c01, 100R reads as the last 98 words of the L096 clear in order ("[ni trop] peu,
  et justement ce qu'il faut pour ne pas donner de l'ombrage aux autres Ministres ... realiser les promesses de Fersen et
  de Hermanson, il ne faut qu'un mot pour me mettre au fait ... que des fausses demarches"). check2.py (seed 1616):
  0.529 against that tail, 200 permuted keys max 0.094; against the 6 Mar clear after 103L.08 0.038 (controls max 0.040).
  The tail was part of the clear the key was aligned to; the 100R groups were not. No bar set beforehand; run after the
  decode was read.
- **15 Nov 1765 read through its gloss** (`sysA_1616/reading_1765-11-15.md`): the gloss compared with the images
  (124R.06-14, 125L.01-11, 125R.01-15, 126.06-12). One misreading corrected in `tx/g1765-11-15.txt`: 126.06G "en honneur"
  is "en homme" ("en homme d'honneur"); `tx/g_p.txt` and `tx/g_pall.txt` are left as they were measured. Strict count:
  letter 610 words, gloss 367, no hole: read share 1.000. English translation and summary there.
- Method for both letters: read from existing decipherment. key_c01 unchanged; nothing here adds to it.

Remaining for catalogue 1616, after this: no workable gap in the two letters' text. Open and blocked from outside: the
cipher of 103L.08-103R.13 (not in the volume; needs another file or is lost), so that part of the 6 Mar text cannot be
checked against a cipher; the writer "C. F.?" of 15 Nov 1765. Not done here: a reviewer's `reading_review`; a second
reading of the 100R transcription.

## 14 Nov 2026: 5 Oct 1764 strict count, and a raw key_c01 decode of 15/4 May 1764

From the files in the folder (no image opened). A parallel pass of the same day also set out and translated the two
system A letters (6 Mar 1764, 15 Nov 1765); the section above did that work against the images and is the one kept,
and the parallel reading files were not merged.

- **5 Oct 1764 (system B).** Strict count of the clear (`tx/p1764-10-05.final.txt`): 365 word tokens, 5 marked
  doubtful, 0.986 (`read_share` in `outcome.texts`). Counts are whitespace word tokens; a token carrying `[?` is a hole.
- **15/4 May 1764 (105R-108L).** `tx/d1764-05_key_c01.txt`: key_c01, unchanged, on Payne's preliminary transcription:
  615 of 838 groups of 100 or more get a value (0.734). It opens "jai ra avoi ec ... con no is sama n" where the clear
  on 106R is reported to begin "J'ai reçu ..." (inventory), but no sentence holds and nothing was measured against a
  clear. State: decoded, not read. No control was run; this is not a test of the key.
- `documents[]`: the 5 Oct 1764 document still said "not read ... does not fit the cipher in order", withdrawn on
  12 Nov; corrected.

## 17 Nov 2026 (Brice Dudout, Europe chiffrée; Claude agent): Chiffer n:o 1, the letter on 90R-93L

Files in `sysA_1616/letter90/` (README there). Images: Riksarkivet IIIF A0073297_00087-00095, _00104-00107, _00112-00117
at full size (fetched by curl on 27 Oct, re-read 17 Nov).

- **90R-93L is a system A letter without a contemporary decipherment found.** Transcribed twice (1,585 groups of 100 or
  above; 36 disagreements settled on the image; the scribe writes 3 open, so 370/420/580 are 373/423/583). key_c01,
  unchanged, knows 80 % of the groups and the decode is French from the first line ("il seroit difficile, mon cher Comte,
  de ..."). The 30 Jan clear on 94-95 is not its decipherment.
- **Read in part** (Daniel's rule): 349 sure + 32 probable words of about 876, read share about 0.44. Content: Düben
  defends his zeal for Her Majesty's service, says he gave the Empress the assurances of the King's friendship and pressed
  her, that "the unhappy turn of affairs" prevented success ("it is assuredly not my fault"), that Panin doubts the
  sincerity of the Swedish court and its predilection for one party, that the election of the Marshal of the Diet made the
  same ideas useless, and the Empress acts in concert with the King [of Prussia]. Summary and limits in the README.
  No new key value is frozen and no measure was run (no clear).
- ~~**87L-89R is not system A** (key_c01 gives no French on 87L; other hand). Whether 94-95 is its clear is open.~~ *Corrected 7 Dec 2026 (issue #1389): 87-89 is system A used for Swedish; the French test on 87L could not show it. Its clear is the fair copy on 85-86, not 94-95.*
- **No interlinear decipherment** on 87-93, 104-107 or 112-115; the decipherments of this file are separate clear pages.

Next: complete the key on 90R-93L, freeze it, and test it once on a letter with a clear never used (20/31 Aug 1764,
110R-115 with the clear 116-117), with the bar written down first.

## 17 Nov 2026 (later): key_c02 and the one test on 20/31 Aug 1764 (Brice Dudout's session, Claude Opus 5.5)
Files: `sysA_1616/keyc02/` (key, change log, scripts, README) and `sysA_1616/aug1764/` (PREREG, transcriptions, measure, README).
- **key_c02**: 324 groups, 306 with a value (key_c01 217 / 197), SHA-256 1813621c87e8...; built by a monotone alignment of
  the four system A letters with a clear (letter 96 + 100R, 6 Mar 1764, 15 June 1764, 15 Nov 1765), 48 values read by sense
  in 90R-93L and checked against the alphabetical order of this one-part code, and 16 single-occurrence values; every
  change in `key_c02_changes.json`. Frozen in a PREREG before any transcription or decode of the August letter.
- **20/31 Aug 1764** (111R clear opening; cipher 112L + top of 112R + 114R + 115, 1,019 groups; contemporary clear 116-117,
  2,279 letters): never transcribed or measured before. Two transcription passes (second blind). Pre-registered bar CA >= 0.85
  and >= controls max + 0.30. Result: **CA 0.831 vs controls max 0.078: FAIL** (misses 0.85 by 0.019). Portion burnt.
  After the result: the text runs 112L -> 114R -> 115 -> 112R (the six lines on 112R end the decipherment); the PREREG fixed
  the binding order. In the text order the same key gives 0.938 (not a test). 114R-115 is part of this letter.
- **90R-93L** with key_c02: 94 % of groups known (80 % with key_c01); strict reading 698 sure + 23 probable of about 895
  words (0.78): still "read in part". `sysA_1616/letter90/reading_90R-93L_key_c02_tagged.txt`, `decode_90R-93L_key_c02.txt`.
Next: a test of key_c02 needs a new held-out letter with a clear (15 May 1764, 105R-108L / clear 106R-107L, Payne's
preliminary transcription), with the reading order fixed in the PREREG.

## 17 Nov 2026 (evening): key_c02, unchanged, passes a second pre-registered test on 15/4 May 1764 (Brice Dudout's session, Claude Opus 5.5)
Files: `sysA_1616/may1764/` (PREREG-C02b, transcriptions, measure, reading, README).
- **Reading order fixed first, from material evidence only** (the clear was not read): 105R has the date "ce 15/4 de May 1764"
  and "Mon cher Comte"; that header shows through, mirrored, on 106L (same leaf); the first number line of 107R shows through on
  108L (same leaf); 108L ends the letter (one number line, a clear paragraph, the subscription). Order 105R, 106L, 107R, 108L
  line 1. PREREG-C02b pushed (62abb40f6) before any transcription; transcriptions frozen and pushed (c21ae6291) before the measure.
- **Prior state**: Payne (PR #185) had transcribed this cipher once and compared it only with the tables 218-220; the clear
  106R-107L had never been transcribed; no key had been applied to these pages. Two new passes (second blind; 32 substantive
  differences settled on zooms); Payne's file not used.
- **Result, run once**: 835 groups, key coverage 92.7 %, clear 1,900 letters (r 2.275, precondition 1.8-2.8 met).
  **CA 0.916 against 200 permuted-key controls max 0.077: PASS** (bar 0.85 and controls + 0.30). M 0.803; page-wise CA 0.916.
  Portion burnt. The August FAIL stands; key_c02 now has one failed and one passed held-out test.
- **15/4 May 1764 read** through its contemporary decipherment: 418 words, 415 sure, 3 probable: 0.993 (method: existing
  decipherment). English translation and summary in `sysA_1616/may1764/reading_1764-05-15.md` (Panin's assurances, Catherine held
  back by Frederick II, Saldern and Stakejeff, pressing Panin if the Diet is called early).
- Still open in Chiffer n:o 1: 104R-105L (another letter, not transcribed), 87-89, and 90R-93L (strict 0.78 with key_c02).

## 26 Nov 2026: review points of PR #759 (Brice Dudout's session, Claude Opus 5.5)

No new measure; key_c02, the transcriptions and the frozen files are unchanged.
- **90R-93L**: four key_c02 values had been counted as confirmed by a period clear, though the clears give as many or more
  mismatching emissions as matches (252 eil 2/4, 355 ig 2/2, 360 jo 1/4, 405 leursma 1/2). The words on them are now probable:
  **641 sure + 93 probable of about 858 words (sure 0.747; sure + probable 0.855): read in part**
  (`sysA_1616/letter90/check_c02/`). None of the four occurs in 104R-105L, whose count is unchanged (0.808 / 0.948).
- `sysA_1616/letter90/reading_90R-93L_key_c02_tagged.txt` is marked superseded. It counted the sense values as sure on the
  ground that key_c02 had passed on 20/31 Aug 1764; that test failed.
- The blind digit sheet of 17 Nov (23 questions, 4 controls), with the answers as exported and their SHA-256, is in
  `sysA_1616/blind_digit_sheet_1711/`. The page itself is not added, because it embeds image crops.
- 15/4 May 1764 stays worded as read through its contemporary decipherment, not by the key: the 415 of 418 sure words are the
  words of the period clear, and key_c02 decodes about 0.80 of the clear's letters.

## 27 Nov 2026: catalogue 1616, the two system A letters counted over cipher words (PR #1009, Brice Dudout's session, Claude Opus 5.5)

Files in `sysA_1616/close1616/` (README there). No image committed; images 101-103 and 124-126 looked at for two checks only.

- **What was done.** The 14 Nov counts (6 Mar 1764 0.998, 15 Nov 1765 1.000) counted the period decipherments over the whole
  letters. This recount follows the later rules: cipher words only, sure words only, the decryption the unedited key output.
  `scripts/strict_align.py` aligns the key values of the groups with the letters of the period decipherment (monotone dynamic
  programming) and classes each word: sure (the key gives every letter), probable (a group gives other letters), restored (no
  value or no group under part of the word), irresolved. Nothing is read by sense.
- **6 Mar 1764** (101R-102L against the clear 102R.01-103L.08): 321 cipher words, all given by the key or the period clear:
  1.000. key_c01 gives 154 (0.480), with the 38 added values 188 (0.586). The 304 words after 103L.08 are outside the count.
- **15 Nov 1765** (C lines against the gloss): 360 cipher words (359 of the gloss and one irresolved stretch at 125R.13):
  0.997. key_c01 gives 169 (0.469), with the additions 216 (0.600). The clear passages (about 250 words) are not counted.
- **38 key values** imposed by the two letters (`key_c01_additions_1616.json`; `key_c01_plus_1616.json` is a new file,
  key_c01.json is untouched): 29 new, 9 replacing key_c01 values that never match here. They come from the same two letters
  they help to count, and 101R (the held-out page of the earlier key_c01 check) is among their sources: no held-out claim.
- Annotated translations of both letters: `reading_1764-03-06_strict.md`, `reading_1765-11-15_strict.md`. 125L.13 `365?`
  is 265 (et) on the image; the transcription file is left as filed.
- Method for both letters: read from existing decipherment. By the key alone they are read in part.

### Integration check (27 Nov 2026, PR #1009)

`strict_align.py` re-run (key_c01 alone, then with the additions) and the tables rebuilt: both `strict_*.tsv` files
byte-identical, counts as above. An independent decoder gives both decode files on all 80 lines. `key_c01_plus_1616.json`
is key_c01 plus exactly the 38 values. Switching off the two stated conventions (de for d', y = i) removes 14 sure words. On
image 125, lines 11, 13 and 14 of 125L agree with the transcription and the group at 125L.13 is 265. Not done: `make_tables.py`
(it starts a subprocess) and a re-derivation of the 38 values with `local_fit.py`; 124R.06 checked only against the README.
The four review points, settled here at the merge (the contributor's files are not changed):
1. 12 sure words (6 Mar) and 5 (15 Nov) rest on a group marked `?`; in PR #759 such words count as probable. With sure groups
   only, the key shares are **0.452 / 0.548 (6 Mar) and 0.464 / 0.586 (15 Nov)**, key_c01 alone / with the additions. The
   figures 0.480 / 0.586 and 0.469 / 0.600 count those words.
2. 37 of the 38 values equal key_c02 (none for 592). key_c02 was built partly from these same two letters (17 Nov section),
   so that agreement is not independent evidence for the values.
3. Group 400 is on the page (125L.11, 125L.14) and key_c02 reads it "la". The alignment drops it because key_c01 gives it an
   empty value, so the four "la" words over it count as restored, not as words with no group in the cipher.
4. "du bruit": the cipher is at 101R.14, the clear at 102R.12 (the close1616 README names only 102R.12).

Catalogue 1616 at the merge: its two titled letters (6 Mar 1764, 15 Nov 1765) are read from existing decipherment and leave
the entry. Its `needs` also named the other Chiffer n:o 1 letters (PR #759): 15/4 May 1764 is read through its clear, 20/31
Aug 1764 is deciphered by its clear 116-117 with no strict count yet, 100R is the end of letter 96; 90R-93L and 104R-105L are
read in part with no period decipherment found, and 87-89 is unread. So the entry is **narrowed**, not deleted, to 90R-93L,
104R-105L and 87-89 (`"outcome": "attempted, open"`). No write-up page: the target is still in progress.

## 27 Nov 2026: 104R-105L, five unresolved spans read through the period clears of other letters (Brice Dudout's session, Claude Opus 5.5)

key_c02, the transcriptions and every hashed file are unchanged; no new measure. Five groups that the 18 Nov reading left
unresolved are deciphered at the time in other system A letters, often in the same group sequence: 179.479 "cette occasion"
(May 1764, 107R16), 555.434 "re-mettre" (106L07), 107.287 "afin" (107R16), 259.614.372 "entretenir" (letter 101 L06; 15 June
1764, 109L.11), 401.439 "le Ministère" (letter 101 L13; 15 June 1764, 108R.03; letter 96 L10 gives 439 "op", so 439 is
contested). Each value fits the group's place in the one-part code. 105L05 now reads "afin d'entretenir le ministère d'ici
dans l'idée que le roi ne cherche et ne s'attend à d'autre soutien qu'à celui de la Russie".
The new words are probable, not sure: the values are absent from key_c02 or differ there, and a new key would need a test on a
clear not yet used, of which Chiffer n:o 1 has none left. Count (`count_words.py`): 239 sure + 46 probable + 10 unresolved of
about 295 words, sure 0.810, sure + probable 0.966. Files: `sysA_1616/letter104/reading_104R-105L_key_c02_tagged_clears2711.txt`,
`clear_values_2711.tsv`, README section of 27 Nov.

## 2 Dec 2026: 104R-105L is the cipher of the rest of the 6 Mar 1764 letter (Willy Nilsson, issue #1160)

Recorded by Claude (AI agent) for Daniel Bourdeau; **decision by Daniel Bourdeau, 2 Dec 2026**: record the identification, close the "not in this volume"
gap, narrow catalogue 1616 to 90R-93L and 87-89, credit the contributor as he asks. Brice Dudout, whose target this is, is
to be told.

- **The claim** (issue #1160, 2 Dec 2026; manuscript comparison, alignment and verification by OpenAI ChatGPT / GPT-6 Astra
  Pro and collaborating AI agents, directed and coordinated by Willy Nilsson): the cipher on 104R-105L continues the cipher
  of 101R-102L, which stops at "Il reitera a" (103L.08 of the clear); it opens with "cet ocasion les assuranses les plus
  fortes ..." and runs in order to "Ses promesses" (103R.13). His dossier (WillyNilsson/open-math-agents, commit de663d4)
  was not opened here.
- **Confirmed from this folder's own files.** Our reading of 104R-105L with key_c02
  (`sysA_1616/letter104/reading_104R-105L_key_c02_tagged_clears2711.txt`) runs word for word with the clear
  `tx/p1764-03-06.txt` from 103L.08 on: "104R01 Cette {occasion} les {assurances} les plus fortes sur {l'intention} ..."
  to "105L13 ... si cette Princesse tar- / 105L14 de trop a réaliser ses promesses". The five spans filled on 27 Nov 2026
  from other letters' clears (105L05 "afin d'entretenir le ministère d'ici dans l'idée que le roi ne cherche et ne s'attend
  à d'autre soutien qu'à celui de la Russie") are this clear's 103R.06-07; the 27 Nov session did not see that.
- **Strict count, as for 101R-102L** (`maint_2026-12-02/strict_104R-105L.py`, which reuses the functions of
  `sysA_1616/close1616/scripts/strict_align.py` unchanged; output `strict_104R-105L.json`): cipher
  `c104R-105L_merged.txt`, 557 groups of 100 or above with a value or none in key_c02 (24 without a value); witness the
  clear from "cet" (103L.08) to "promesses" (103R.13), **304 words, 1,331 letters**, the whole witness aligned. Every word
  is given by the key or by the period decipherment: **304 of 304 (1.000)**, read from existing decipherment. key_c02 alone:
  **232 sure (0.763)**, 29 probable (most are spellings, e.g. cet/cette, ocasion, assuranses), 43 restored. The 1,331
  letters agree with the issue's figure for the clear; his exact-run figures (1,076 of 1,331, 80.84%; 76.03% with doubtful
  numerals masked; best of 200 shuffled keys 9.24%) were not rerun.
- **Date.** The 6 Mar letter answers "votre lettre du 7 fevr"; the Swedish marginal note on 105L ("26 Jan., 7 Febr.",
  `c104R-105L_merged.txt` header) fits. Image check of 2 Dec 2026 (Claude, AI agent, IIIF images A0073297_00104 and _00105,
  not committed): the heading "ce 15/4 de May 1764" and "Mon cher Comte" that our transcription put at the top of 104R are
  faint and grey against the dark ink of the groups, with the number lines of the next leaf showing through beside them;
  the same heading and salutation stand in full ink at the same places on 105R. So they are the opening of the 15/4 May
  letter on the leaf behind, as the issue says; 104R has no heading of its own. One AI reader, at 1400 px and on a crop of
  the top of 104R; no person has looked.
- **What changes.** The old statements are withdrawn: "the cipher of 103L.08-103R.13 is not in this volume ... 104R opens a
  letter of its own" (Remaining gaps and the sections of 14 and 27 Nov 2026), "104R-105L (15 May 1764, a second letter of that
  date) ... no period clear found", and the catalogue's "104R-105L: 15 May 1764". The 6 Mar 1764 letter is now complete:
  101R-102L (321 words) + 104R-105L (304 words) against the clear 102R.01-103R.13. Class of the target unchanged (in progress: 90R-93L and 87-89 open).
- **Credit**: the identification to Willy Nilsson (with AI agents, as he asks); the key, the transcription and the earlier
  reading of 104R-105L stay Brice Dudout's. The transcription of the clear (`tx/p1764-03-06.txt`) has been in this target since
  its first commit (26 Oct 2026); its count and translation are arya's (#641). (Corrected 3 Dec 2026 on Brice Dudout's note in
  issue #1160: this line first said "the clear and its translation arya's (#437, #566, #641, #1022)", but the clear did not come
  from #437, his own issue.)
- **Brice Dudout's comparison** (issue #1160, 2 Dec 2026, https://github.com/dbourdeau/cyphersolver/issues/1160#issuecomment-7357296691)
  [contributor's report, not checked here]: his earlier reading of 104R-105L (27 Nov) against the clear 103L.08-103R.13 matches
  exactly at 220 of 249 sure words and 38 of 47 probable words; his six unresolved spans are what the clear gives, and his five
  values of 27 Nov (479 occasion, 434 mettre, 287 fin, 259 entre, 439 ministère) are confirmed by it. He withdraws the date
  "15 May" and "no contemporary decipherment" for 104R-105L. Recorded with the two wording fixes he offered (decision by Daniel
  Bourdeau, 3 Dec 2026); no reading, count or class changes.

## 7 Dec 2026: Chiffer n:o 1, 87-89 is system A in Swedish, paired with the fair copy on 85-86 (Craig Vander Galien, issue #1389; round 18)

Craig Vander Galien (GitHub CraigVG), with AI tools under his direction, filed the edition "Nyheter från Finland (Riksarkivet K 259,
images 85-89): a Swedish cipher edition under Lovisa Ulrika's Chiffer n:o 1" (Zenodo 10.5281/zenodo.24908980, CC BY 4.0). His
files as downloaded on 7 Dec 2026 are in `cvg_87-89/` (second-pass transcription `documents/87-89_v2.txt` and the first pass,
corrected Swedish clear `85-86-swedish_v2.txt` and its first pass, `alignment.tsv`, the collation, Swedish and English readings,
the list of the Swedish diacritic values, prior-art note, licence). Not filed: his code, README, CHECKS and evidence folder, which
name the AI tools by product; one line of `85-86-swedish_v2.txt` that named a review file by tool was reworded to "the contributor's
review note (not filed)". The two System A keys he used are this folder's own `sysA_1616/keyc02/key_c02.json` (identical
SHA-256) and key_c01.

**What he found (his claims).** 87-89 is not a different system: the encipherer used the System A numbers for Swedish and
wrote the Swedish letters on the base numbers (a small ring over an a-group is å, a diaeresis over a- and o-groups ä or ö: 20 and
72 occurrences). The cipher is paired with the Swedish fair copy "Nyheter från Finland" on 85-86 (headed "Chiffer n:o 1" at the foot
of 85) through 88R12 slot 11 (*det mindre*): the fair copy breaks off there, and the cipher goes on to 89R05 with a probable dateline
`Aborfors[?] den [?5] januarii`, early January 1765 from the content (Stackelberg's promotion on 21 November 1763, Ehrensvärd's
journey to the 1765 Riksdag, Forsell still mayor before 10 January 1765). Author and addressee unverified. His reading of the
witnessed stretch is political discontent in Finland (Ehrensvärd, Rappe, Boije, Ramsay, Hats and Caps); of the continuation
(88R12 slot 12 to 89R05 slot 3, 91 words, 86 sure and 5 marked by his count) Stackelberg's order and Colonel Sinclair's credit.
He also says the earlier assessment of PR #759 (a test of key_c01 on 87L01-03 with French expected) classified 87-89 wrongly. He
reports that `355 = ig` is confirmed on 87R05-06 (*Enighet*, witnessed on 86L.08) and so supports the same value in the French
letter 91L10.

**Checked here** (own code, `cvg_87-89/replay/replay_c02.py`, output `replay_c02.out`):
- key_c02 unchanged on his second-pass transcription maps 972 of the 1,150 groups of 101 and above (he says 974).
- Six-letter windows of the decode (inside one physical line, mapped groups only, diacritics and slashes dropped) that occur in the
  clear of 85-86: 168 of 456 on the reserved images 88-89 (his figure, exactly), 159 of 311 on 87; shuffling the group order inside
  each line 1,999 times gives at most 8 (his run: 11), and no draw reaches the observed count. So the Swedish parallel is real
  and the earlier "not system A" is withdrawn above.
- Not checked: his transcription against the images (none opened here), the block-shuffle null, the first-pass figures, the
  dating, the reading of the continuation (a mix of sure and marked words by his count; no word count made here by the 19 Nov
  rule), the claim of priority (his prior-art note found nothing in this folder, in Kvant's deposits or in Arnheim's extracts).

**State.** 87-89 is decoded under key_c02 and sense-checked against its witness, not read by the repository's count. Catalogue 1616
still lists 87-89 as open ("attempted, open"); with this the entry narrows to 90R-93L, 104R-105L and the continuation of 87-89
(entry text is the owner's to change; not changed here). A page would be owed on closing the target.


## 90R-93L: Viktor Kvant's reading of 9 Dec 2026 (issue #1594, round 29)

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents, Gemini by his credit line), issue #1594, 9 Dec 2026**: a
full reading of the undated Chiffer n:o 1 letter 90R-93L (catalogue 1616), made without opening this folder. His files are in
a gist (gist.github.com/Precatio/0f96b398...) that could not be reached from here; no Zenodo deposit for this reading yet. His
earlier deposit 10.5281/zenodo.24869522 (5 Dec 2026, Chiffre n:o 1 and n:o 2 keys of K 259, CC BY 4.0) was downloaded and
its key, plan and result files are now in `kvant_90R-93L/zenodo_24869522/` (SHA256SUMS of the deposit; scripts, transcription
zip and PDF not copied).

- **Which system.** System A (Chiffer n:o 1), the system of `sysA_1616/letter90/` and key_c02. His 5 Dec key
  (`c1_nyckel_full.tsv`, 453 groups) applied to this folder's merged transcription `sysA_1616/letter90/c90R-93L_merged.txt`:
  1,508 of 1,664 groups have a value (0.906); where both keys give a value, the same value at 1,275 of 1,455 (0.876), most
  differences being where the boundaries of a syllable value were cut (445 mon/n, 678 evous/vous, 590 sue/svede)
  (`kvant_90R-93L/check_c1_dec5.py`, output `.out`). His new key (490 groups witnessed in 11 letters, plus 30 values by
  alphabetical order and the 708-733 date series) is not in hand.
- **His claims.** Two readers of the six pages (1,665 groups); held-out letter 112L+114R-115+112R against its clear
  116-117: SM 0.911; key from witnessed letters only: 1,614 of 1,665 groups (96.9%), with the 30 additions 1,657 (99.5%);
  737 sure, 25 probable, 12 holes of 774 cipher words (95.2% sure). Translation and summary in the issue.
- **The date.** He reads 170.732.727.710 (90R01) as *ce 28 mars* and 221.732.727.709 (90R02) as *du 28 févr.*, so the
  letter of 28 March 1765. This folder's clears give 720 premier, 721 deux, 726 sept, 729 dix, 709 février, 713 juin
  (`sysA_1616/letter90/check_c02/README.md`): 727 = huit and 710 = mars follow from those series, and the letter answers one
  of 28 February. 732 (vingt in his reading) is not met in a clear. Transcription differences to settle on the image: this
  folder has 171 where he has 170 (90R01 g3) and 703 where he has 709 (90R02); a crop of 90R01 (round 29, IIIF full size)
  shows the third group as 1-10 or 170 with an unusual 7, not decided.
- **Count.** This folder's count with key_c02 is 641 sure and 93 probable of about 858 words (0.747 sure). His 737 of 774
  cannot be checked without his transcription, key and marked reading. Not changed here.

State: unchanged (read in part, open-codes); his files asked for (transcription D, the 490+30 key table, the decryption and
the marked reading, in a Zenodo deposit or a PR).

## 90R-93L: his files of 9 Dec 2026 (PR #1636, round 32)

Files: `kvant_90R-93L/r31_2026-12-09/` (transcription D, the 490+30 key with provenance, the unedited decryption, the
marked reading, README, SHA256SUMS).

- **Replay.** The marked reading's groups are exactly the 1,665 groups of his transcription D.
- **His count:** 742 words, 621 sure (every value witnessed in a gloss), 48 resting on values given only by
  alphabetical order or the date series, 19 probable, 37 supplied, 17 holes. By the read bar all but the 621 are holes:
  **621 read of 742 cipher words, 83.7%**. This folder's count with key_c02 was 641 sure of about 858 words (0.747).
  Either way the letter is under the bar; it stays read in part.
- **Key provenance.** 447 values witnessed in glosses, 43 witnessed nulls, 28 by alphabetical bracketing, 2 by the date
  series (727 = 8, 732 = 20). As round 29 found, 727 = huit follows from this folder's clears; 732 = vingt does not.
- **The two transcriptions differ in many places.** `kvant_90R-93L/compare_D_merged.py` (output `compare_D_merged.tsv`)
  aligns D with this folder's merged transcription: 1,456 groups agree, 186 places differ (207 groups replaced, 3 added or
  dropped). Looked at here on the image (IIIF full size, A0073297_00090 right): 90R01 g8 is 583 as in the merged copy,
  not his 587; 90R01 g3 ends in an open oval, which in this hand can be a 0 or the scribe's open 3 (the merged copy's
  header: "this scribe writes 3 open (like 0)"), so 170, 171 and 173 are not settled by the shape alone; 90R02 g22 ends in
  a digit crossed by the scribe's stroke, 709 or 703 not decided. *du 28 février* inside a letter of 28 March fits 709,
  but the reading should not decide the digit. A third reading of the 186 places, digit by digit on the image, is the
  next step before either count can be firm.

State: unchanged (read in part, open-codes).

## 12 December 2026 · Three disputed final or middle figures on 90R

The [comparison of 1 and 7](sysA_1616/letter90/README.md#12-december-2026--distinguishing-1-and-7-on-90r)
favors 367 at 90R17 g10, supporting Kvant's reading of *s'intéresser*.
Neither 90R05 g2 nor 90R13 g5 is stable across contrast settings.
The test uses the earlier transcriptions for control labels and the
public Riksarkivet photograph. The proposed French was known before
the test. Counts and keys are unchanged.

### 12 December 2026 · 367 in four contemporary decipherments

[Four alignments](sysA_1616/letter90/README.md#12-december-2026--what-does-367-supply-at-90r17)
leave *interets*, *interet*, *interes*, *interets* under fixed r31
neighbors. The June stem accounts for both s's in the proposed
*s'intéresser* at 90R17. The other two D occurrences remain unresolved.

### 12 December 2026 · Proposed 369 at 92R15 g10

The [image test](sysA_1616/letter90/height92.py) favors 369 at a
position both editions give as 367. C02 now yields *conioncture*
with merged g11. The value of g11 rests on sense, so *conjoncture*
remains probable. See the 92R15 comparison at the end of the letter90 README.

### 12 December 2026 · A possible end to the first sentence of 90R

[Replay](sysA_1616/letter90/days90.py) of D with g11 = 368 and g13 = 578?
gives *je viens de recevoir ces jours passés. En effet…* at 90R03.
The 101R.01 cipher and 102R.01 clear support *jours*. The first digit
of g13 is uncertain. See letter90 README for the 1766 usage parallel
and image comparisons.

### 12 December 2026 · Correction to the date notes

The earlier claim that 732 is absent from a clear overlooked the
112L13/116.09 alignment cited by Kvant and Vander Galien. The
[replay](sysA_1616/letter90/date732.py) isolates *cent vingt un* for
740 732 720. This supports 732 = 20 conditional on the number-word
boundaries. The May letter complicates the month series. See the
letter90 README for image coordinates and assumptions.

### 12 December 2026 · Reading order of the additions on 91L

The braces point after 91L03 g19 and 91L13 g17. The
[replay](sysA_1616/letter90/insertions91.py) restores *laquelle* and
places *et tout ce que je* after *idées*. Reading 415 as replaced
gives *on les crut*. Two French words and Swedish *bandet* support
Vander Galien's *combattre*, conditional on 182 at 91L14 g5.

### 12 December 2026 · 91R16 g17, ministry or public?

[Replay of 439](sysA_1616/letter90/ministry91.py) gives *que le
ministère se règle* for the merged sequence across lines 16–17.
Checked the March and June cipher and clear windows. The conflicting
*op* in letter 96 remains unresolved. No general key change.
