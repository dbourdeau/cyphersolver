# Biermann copybook 1675 (Unsolved Catalogue no. 465)

Status: in progress (write-up sweep, 9 Dec 2026: no write-up. The profile's fraction_read 0.996 is document A alone, 262 of 263 tokens of the 23 March letter to Meyercron. By document: 27 image-55 (K55) letters to Høeg and Meyercron read (their read_share is the decoder's token share, 0.976-1.000, not yet recounted by words); under the 95% bar: Gioë 12 Jan 44 of 49 words, the six minimumnz letters to Gioë and Schröder 0.796-0.940, Dudout's ten Gioë letters 451 of 515 and Schröder/Meyercrone 79 of 100, Reetz 24 June 203 of 237 (its own working key), Liliencron 2,474 of 3,017 (0.820, the contributor's ledger replayed; decoded, not read here); Gioë 9 March - 24 June and Schröder 30 Jan / 6 Feb not attempted; Lindenow, Gioë in Moscow, Lincker, Meyercron 2 Jan, Høeg and Lente 21 June keyless. The folder holds three keys (K55, the Reetz working key, the Liliencron key): before any write-up it has to be split by key (one key, one entry), the K55 letters being the candidate for a page.)

30 December 2026: the letters to Gioë of 6 February (65 of 67 words) and 13 February 1675 (28 of 29) set to read, after a look at the scans (`image_check/`).

Conrad Biermann's copybook of outgoing letters from the Danish German Chancery (Tyske Kancelli, Udenrigske
Afdeling) to Danish envoys abroad, 1675: Rigsarkivet, TKUA Almindelig del, "Conrad Biermanns kopibog over
udgående skrivelser til danske ministre i udlandet" (Daisy heid 2130515, unit S-1418). 255 images on
Arkivalieronline (epid 15552891, image ids 48573952-48574206). The letters are clear French or German with
long cipher passages copied into the register; there is no interlinear decipherment.

## Survey (26 Oct 2026, `survey_A.tsv` images 1-128, `survey_B.tsv` images 129-255)

About 200 letters, 2 January to 24 June 1675 (pp. 1-249). Cipher on about 356 page sides, roughly 5,500
lines (line counts estimated from the images, not measured). Images 235-236 are Rigsarkivet placeholders
("Ukendt billede"); the foliation runs on, so no page is lost. Image 52 re-shoots the opening of image 51.

Correspondents and their number families (from sample numbers; a family is a hypothesis until a key reads it):

| correspondent | clear language | numbers | key |
|---|---|---|---|
| Just Høeg, The Hague | French | to ~673 | image 55 (read: 2 Jan test, image 5) |
| Meyercron, Paris (from late Jan) | French | to ~673 | image 55 (read: 23 Mar letter) |
| Marcus Gioë, England; Schröder | French | to ~673 | image 55 family (untested) |
| Meyercron, 2 Jan only | French | to ~320 | unknown |
| Lilienkron | German | 14-707, signs Δ θ | unknown |
| Gioë, Moscow | French | to ~764 | unknown |
| George Reetz, Spain | French | to ~740; pattern changes from image 199R | unknown |
| Lindenow, Stockholm | French | 700-986 | unknown |
| Klingenberg | German | 2xx-525 with letter signs | unknown |
| Lincker (Cleves) | French | 600-1105, from April | unknown |
| Høeg, 21 June | French | 400-833, sent with "la chiffre française" | unknown |
| Lente (Brussels), 21 June | French | 2xx-4xx, three lines | unknown |

Leads noted by the survey: Biermann sends Meyercron "le chiffre" augmented with words (3 April, image 121);
the Klingenberg letter of 6 Feb (image 44) asks whether its syllables match the French cipher; the clear
text of the Lindenow letter of 22 Feb (image 71) runs nearly word for word with the clear Meyercron letter of
20 Feb (images 67-70); the Gersdorff/Celle passage recurs in the Lilienkron (245R) and Klingenberg (249R)
letters of 21 June under two ciphers (a crib); several entries end "vide concept an X", copied from
another letter.

## Prior work

Not on DECODE, not in the repo, nothing found in print or on the web (catalogue check of 26 Oct 2026; searched
again 26 Oct 2026: Biermann + 1675 + cipher/chiffre, Danish diplomatic ciphers, Rigsarkivet "Chiffer").
No decipherment in the volume itself.

**Prior art found 3 Dec 2026 (contributor's report, issue #1232; not opened here): Knud Fabricius, "Griffenfeld og
Fuenmayor", *Historisk Tidsskrift*, 8. række, bd. II (1909-10), part 1 p. 37 and note 2** (tidsskrift.dk article views
54929 and 54962, not opened here). As Brice Dudout reports it, Fabricius found the **original** orders sent to Henning
Meyercrone in the Rigsarkiv (Fridericia, 1894, had suggested deciphering "Biermans Ordrer til Mejerkrone"), and the
first were already deciphered; he found "selve Nøglen til Chifferskriften" and read the rest with it; a few ciphers sent
to Meyercrone on 3 April 1675 resisted him; for the other dispatches in Biermann's copybook (e.g. to Klingenberg) he
found no key and none had been deciphered. He narrates Feb-Aug 1675 from "Bierman til Mejerkrone" (pp. 38-59) with
passages in Danish translation. What this changes here, all from the contributor's report and not checked here:

- The K55 letters to Meyercrone were **not first read** by this project or by Dudout. Our reading of them, and
  Dudout's independent one, are re-readings from the copybook copies; the first decipherment of their content, from
  the originals, is Fabricius 1909-10. Whether his key is the image-55 sheet is not known here.
- The letters to Høeg do not appear in his text as far as the contributor could see (the OCR is imperfect, so not
  certain). They may still be a first reading; not checked here.
- Fabricius had no key for Klingenberg, so the reading in `targets/klingenberg1675/` is unaffected.
- One discrepancy is open against our reading: we read 300,000 écus a year for three years (1 June letter), where
  Fabricius has 300,000 rdl a year for the duration of the war (p. 54; p. 52 has Terlon's 300,000 daler a year for two
  years). Not compared here with the page.

**Follow-up on the discrepancy, 5 Dec 2026 (minimumnz, issue #1232; the page at slaegtsbibliotek.dk/937139.pdf was not
reachable from here, so this is the contributor's report and not checked on the page):** Fabricius's printed p. 54,
note 4, cites a *bilag* (enclosure) to Biermann's 1 June 1675 letter to Meyercrone; the paragraph above that note gives
300,000 rixdollars a year for the duration of the war. Our reading of the covering letter
(`dudout/texts/1675-06-01_meyercrone_reading.md`) says Terlon "est maintenant aprés à former luy-mesme un projet" and
"offre maintenant trois cent mille escus par an pour l'espace de trois années, au lieu des deux cents dont [Pomponne]
vous a parlé": the two figures may come from different documents (the covering letter and the enclosure). Both
attributions stand; the wording of the enclosure stays open until it is checked directly. Not a correction of our
reading.

**What the prior art changes in the record (`profile.json`, checked 5 Dec 2026).** (1) *Priority:* nothing in this
target was an original ciphertext-only attempt. The key was found in the key volume and matched (K55), so the work
falls in the second priority (external-material matches) either way; Fabricius's reading does not move it. (2) *Method
label:* `outcome.method` stays "read after matching with key from external sources": K55 was an existing key not
previously tied to the copybook, found here on 26 Oct 2026 independently of Fabricius, whose key (found in the
Rigsarkiv for the original orders) may or may not be the same sheet, which is not known here. No "adjacent plaintext"
label applies to K55; the only adjacent-plaintext element is the contributor's Reetz key (below). (3) *Contamination
field:* `conditions.prior_solution` is "in print", found "after reading", used "false": the Fabricius page was reported
on 3 Dec 2026, after every K55 reading in this folder was made, and no reading here draws on it. (4) *Novelty:* the
Meyercrone letters are independent re-readings of the copybook copies, not first readings; the Høeg letters and the
Gioë, Schröder and Reetz letters have no prior reading known (Fabricius does not seem to treat the Høeg letters; the OCR
is imperfect, not checked here). `outcome.first_break` is left unset: `false` would be right for the Meyercrone letters
only, and the profile is per target. The write-up page, when there is one, must not say "first decipherment" of the
Meyercrone letters.

## Key: TKUA "Chiffer" 1670-1709, image 55

The catalogue's key lead is right. The Tyske Kancelli "Chiffer" volume 1670-1709 (Daisy heid 2132747;
Arkivalieronline epid 15553654, which redirects to 19852193; 309 images, ids 48691476-48691784) holds many
keys. Image 55 (id 48691530) is a one-sheet key headed by the names Pomponne 111 and Terlon 112:

- letters: two sign alphabets and one number 1-24 per letter (`key.tsv` has the sign labels);
- names 25-276 (Kongen 25, Kongen af Frankr. 102, Pomponne 111, Terlon 112, Svenske Ambr. 154, Staten
  General 162, Printz von Oran. 169, countries 210-222, a few adjectives 274-276);
- an alphabetical code from 279 on: open syllables in blocks (ba 312 ... vu 674, wa 688 ... wu 692) with words
  between them in alphabetical place (Alliance 292, Condition 347, defensiv 391, Majesté 526, traité 657 ...).

The sheet is a summary, not the whole key: the gaps between the syllable blocks held words that are not
written on it. Its German/Danish name entries suggest it was the chancery's own copy.

It fits the letter to Meyercron in Paris of 23 March 1675 (images 108-109, pp. [103]-105) exactly:
263 cipher tokens, 262 give sense with the sheet (99.6%), the one open sign an open square in "qui[?]
propose". Reading and translation in `reading_1675-03-23_meyercron.md`. Content: the King wants Meyercron
to keep telling the French court that the Swedish ambassador's (Niels Brahe's) demands do not match what he
had promised, and that his eagerness for a treaty in Copenhagen is hardly sincere.

## Other keys in the volume (not yet matched)

- The letter to Meyercron of 2 January 1675 (image 4, p. 1) uses numbers this sheet does not explain
  ("mesures X, 320, φ, 262, et 262, 136"), so Paris had a different key early in the year, or the gaps hold it.
- The letter to George Reetz in Spain ending on image 108 (left page) uses another numbering
  (598, 680, 376, 379, 352, 629, 702 ...).
- Key-volume image 114 is a 1670s key with Beuningen, Fagel, Amerongen, Tromp, Oxenstierna, Meyercron 57 in
  its name list (probably the Hague key); not yet tested.

## Key volume sweep (26 Oct 2026, `keyhunt.md`)

All 309 images of the "Chiffer" volume were dated by their names and tested, where the range fitted, on
10-20-token runs of each open family. Only image 55 reads anything. Most of the volume is earlier (Christian
IV, 1640s-50s) or later (1680s-1730s). The 1670s keys tested and ruled out for the 1675 letters:

- 294/295, "Chiffren for Jörg. Reetz og Christ. Lindenau i Spanien 1676-77": the successor Spain key; the
  Reetz letters' groups 630/653/680/681 are blank there and ǂ is B.
- 305-308, a Danish key naming Høge, Gioë, Lilienkron as Resident, Lincker in Brandenburg, Reetz in Spain
  (names 42-371, Danish words 382-949): no run reads on Lindenow; Lindenow's and Lincker's 963-1056 lie past it.
- 145-147, German key naming Liliencron in Vienna and Gioë in Moscow (2-814): the frequent Lilienkron and
  Moscow groups fall on blank slots.
- 114-116 (Ahlefeldt as Grand Chancellor, 1676 or later), 265 (Poland 1673-76), 236, 224, 140-142, 075: no fit.

Lead: image 94/95, a German key of 1675 (endorsed "reçu le 18 ... 1675 à Stargard"). Its declared null row
is the sign set of the Klingenberg letters, and 9 of 22 numbers in the 6 Feb Klingenberg letter (image 43R)
fall on filled entries that fit (327 Nach, 117 durch, 220 Herzog, 393 Rath Biermann ...); the other 13 fall
on slots left blank on the sheet. Not proven; the sheet may be an incomplete copy of the Klingenberg key. The Klingenberg key was later rebuilt from the letters themselves in `targets/klingenberg1675/` (12 Nov 2026) and is not this sheet as it stands: 117, 140, 200 and 224 differ.

Not testable: 309 (wrapper "Jens Juel or Petkum to Sweden 1670-71", key too faint), 083/091 rotated,
096/098, 092 (pre-1672), 281-284 and 287-290 (large later keys).

Glossed letters in the volume, now leads (issue #1129, Brice Dudout with Claude, 1 Dec 2026; decision by Daniel
Bourdeau, 1 Dec 2026): from the contemporary glosses of 131/132 (Moscow, 26 Feb 1658; about 90 code values and 12
letters) and 241-243 (The Hague, winter 1659-60; 20 letters with 36 homophones, 17 codes, 3 names) he rebuilt the keys,
and with Polen B units 262319 and 261420 (1704-05) these are filed as leads 3946, 3947 and 3948
(`research/issue_leads_2026-12-01/`). Outside the 1675 range; not tested on the copybook's open families. His image
numbers follow Rigsarkivet's ids, which run 2 below the numbers of `keyhunt.md` after rank 290 (his statement, not
checked here). Images 254-260 ("ciphered letters" in `keyhunt.md`) are read in his #1130 as a cipher copy of the 1701
treaty of Birsen with key "S" (230-232); not checked here.

## Brice Dudout's reading of the image-55 letters (27 Oct 2026)

Brice Dudout (Europe chiffrée, `https://bdudout.github.io/europe-chiffree/en/documents.html#hoeg-1675` and
`#meyercrone-1675`) read the letters under the image-55 key (his K55), independently of the work here; his first email
of 27 Oct named the same key sheet the day after this folder's key sweep had found it.

- To Just Høeg, The Hague: eighteen letters, 2 Jan - 5 June 1675 (2, 5, 9, 12, 16, 19, 22, 26, 30 Jan; 6, 9, 13 Feb;
  2, 6, 30 Mar; 10 Apr; 15 May; 5 June), cipher in eleven of them. 2, 5 and 9 Jan: 841 of 849 groups; 12 Jan - 9 Feb:
  2,308 groups, about 2,260 read.
- To Henning Meyercrone, Paris: nineteen letters, 16 Feb - 21 June 1675, 6,103 groups, 6,068 (99.4%) with K55 frozen.
  A cipher "increased by a few words" went to Meyercrone on 3 Apr 1675, so some name codes are not on the sheet:
  ‹35›, ‹37›, ‹53›, ‹29› open, ‹163› and ‹254› unresolved, a few understood from sense. The 2 Jan letter to
  Meyercrone is in another key, as the survey here found.

**Corrected 27 Oct 2026.** This folder had itself read the eleven Høeg letters of 2 Jan - 9 Feb 1675 and the
Meyercron letter of 23 March on 26 Oct (`reading_1675-01-02_hoeg.md` ... `reading_1675-02-09_hoeg.md`,
`reading_1675-03-23_meyercron.md`, with their transcriptions); the section above, written 27 Oct, missed them. Those
twelve were read here and by Dudout independently, with the same key sheet. Dudout's pull request #133 (merged
27 Oct 2026, `dudout/`) adds the 26 letters not read here: Høeg 13 Feb - 5 June (7) and Meyercrone 16 Feb - 21 June
(19, with 23 March read on both sides). So every image-55 letter to Høeg and Meyercrone is now read in this folder.
What is left: the letters to Gioë in England and Schröder (image-55 family, untested), the letters without a key (next
gap), and a comparison of the twelve letters read on both sides. Catalogue 465 narrowed accordingly.

## Liliencron edition v1.1.0 and the contributor's sure-word recounts (issue #1386, 7 Dec 2026, round 20; his figures, not re-run)

Craig Vander Galien posted two counts of the 26 dispatches after our "recorded" comment. Words are the uninterrupted cipher runs divided
into words (rows may be crossed; a conjectural title such as group 40 gives three probable words; a word needing a repair or holding an
unresolved sign is a hole; opaque runs count at their visible minimum, so the denominators are estimates). First count, pooled: 3,017
cipher words, 2,285 sure (75.74%), 421 probable, 192 restored, 119 unresolved. Then the edition moved to **v1.1.0** (Zenodo DOI
10.5281/zenodo.24915146): 18 transcription corrections checked against the images, reviewed decisions on 130 proposed code values and 21
historical notes (the 1 June landing at Eckernforde; the 11 May naval sums, 600,000 Reichsthaler for forty ships reduced to at most
240,000; the numeral at 176L.18.8 stays 200 with 700 as a variant). Recount: **2,474 of 3,017 sure (82.00%)**, read in part. No
cipher-bearing dispatch reaches 95%; closest 13 April 44/47 (93.62%), 25 May 54/60 (90.00%), 20 April 93/105 (88.57%); 16 February
(12 sure of 13) qualifies only under the short-text exception. [101] as the Bishop of Munster and [105] as Ernst August of Osnabruck stay
candidates. His per-dispatch table (first count) is in the issue; the v1.1.0 counts are in his `documents/coverage.tsv`. A surviving key
sheet or clear draft (Rigsarkivet TKUA Chiffernogler, or the copybook drafts 1-130 and 1-131) would settle most holes.

Here: recorded as his figures. The files filed in `liliencron_cvg/` are the v1.0 download of 7 Dec; v1.1.0 (corrections to 18
transcriptions, 130 code decisions) is **not** filed here and the replay of 11,077 slots above is of v1.0. Whether to re-download v1.1.0
and re-run `replay/replay_liliencron.py` is the maintainer's call; nothing was fetched in this round (his repository could not be
reached). State: read in part by his count (82.00% sure, no dispatch over 0.95 except 16 February under the short-text exception); no
class change here because we hold neither the word list nor v1.1.0.

**Round 26 (8 Dec 2026): v1.1.0 filed and the word count replayed.** The contributor published the v1.1.0 word ledger and a counter
(`counts/` at commit a375377). Filed: the v1.1.0 `documents/` (alignments, witnesses, German and English texts, `coverage.tsv`,
`inventory.tsv`; the 22 May apparatus still left out), `key/` (KEY.md and the new `after-freeze.tsv` of contextual proposals),
`PRIOR_ART.md`, and `counts/word_ledger.tsv` with his README; the v1.0 files are replaced (git history keeps them). His counter was
not run. Our replays: `replay/replay_liliencron_words.py` (output `.out`) gives **2,474 of 3,017 cipher words sure (82.00%)**,
277 probable, 186 restored, 80 unresolved (his first count 2,285, 75.74%, from the `base_grade` column); every dispatch agrees with
`coverage.tsv`; every span start and end exists in that dispatch's alignment. Best dispatches: 13 April 44/47 (93.62%), 25 May
54/60, 20 April 93/105; 16 February 12/13 (the short-text floor of README Conventions would admit it, 13 words with one hole;
the hole is the name code 104). `replay/replay_liliencron.py`, adapted to the new statuses (`reviewed sign` mapped; `reviewed
word` and `probable` not), gives 11,077 slots, 10,694 mapped (96.54%), agreeing with `coverage.tsv` for all 26 dispatches; all
10,490 `inherited` slots carry the value of key v3.0 (126 differ only by a written umlaut). This checks the ledger against the
edition's own files, not the witnesses against the Rigsarkivet images. State: read in part (82.00%) by a replayed count; the
holes are codes and syllables of the unrecovered Liliencron key (blocker: no-key-material, as he says: a key sheet in TKUA
Chiffernøgler or the copybook drafts 1-130/1-131 would settle most). The target stays in progress for its other correspondents.

## Remaining gaps

- Letters under the image-55 key to Gioë in England and Schröder not yet read: Gioë 9 March, 27 April, 4 May, 15 May, 22 May, 1 June, 5 June, 11 June and 24 June (the survey lists cipher on most of them), Schröder 30 January (2 lines) and 6 February (3 lines) - blocker: not-attempted; every Høeg and Meyercron letter of this family is read (eleven here, 26 more in `dudout/`), the Gioë letters of 12, 23, 30 January, 6 and 13 February and the Schröder letters of 19 and 23 January are read in part (below), so these are what is left of it.
- (279, `365?` and `?C` were settled on the scans on 30 Dec 2026, `image_check/README.md`.) Codes 123, 163, 273, 419 and 279, `34?` (23 January Gioë, `bien`), `365?` (13 February Gioë), `?C` (6 February Gioë, *changement*) and the open square `sq`, the barred X and the `blot` - blocker: open-codes; probable values are proposed in `new_values.tsv` (123 the King of England, from six places; 163 the States of Holland; 273 the Spaniards; 419 *flotte*; 279 the Swedes) from one or two contexts each and none is on the sheet; the sheet as transcribed here (`key.tsv`) gives 279 as *Traktat? / Vertrag?* and Dudout's table as *Suédois (Svenske ?)*. They need a second source: the originals of the Gioë reports (Rigsarkivet received reports, box 63-57, and the legation copybook, 63-142, named by the contributor and not opened here) or further letters.
- The six letters of `minimumnz/`: the transcriptions are an AI model's from the public scans, checked by a second AI session (blind in four letters), with no person having looked at the scans; a person's check of the doubtful signs (`34?`, `365?`, `?C`, `sq`, `blot`, the 320 of the 23 January Schröder, the 579 of the 6 February Gioë) is open - blocker: not-attempted; a person has not looked at the scans.
- Gioë, 12 January 1675: codes 123 and 488, the open square, 31, and an r that is not written in *par* - blocker: open-codes; 44 of 49 words sure. `new_values.tsv` proposes values for three of them; the other Gioë letters to England are the place to confirm them.
- Reetz in Madrid, 24 June 1675 (`minimumnz/`): the groups 206, 241, 54, 658 18, 137, 201 and 435, the doubtful glyphs, the provisional values 619, 461, FRAMEDQ and 231 and the six values met once (PY, Csup, 21, 20, 600, 740) - blocker: open-codes; 203 of 237 cipher words sure (0.857). The meanings proposed for the unvalued groups (Hamburg, the States, Spain, the fleet, the ships) come from the Spanish treaty study and the Klingenberg letters of 24 and 28 June; for 201 (Spain, five places in the 8 May, 25 May and 24 June letters) and 435 (the fleet, six places) the contributor's later transcriptions of 8 and 25 May add second occurrences (`minimumnz/reetz_early/`, round 14), all by sense and none with a clear word beside the group, so they stay proposals (`proposed_values.tsv`) and the count stays 203 of 237 (205 if both were adopted, class unchanged); 206, 241, 54, 658 18 and 137 have no new evidence.
- The Reetz key is the contributor's working key (`minimumnz/1675-06-24_reetz_key.tsv`), rebuilt from the February and March letters to Reetz and a parallel dispatch to Høeg; those letters are not in this folder, no archive sheet is known, and no held-out test was made (on the integrated transcription the March table values 619 of 685 groups, 628 with the doubtful glyphs, the June additions the rest: replayed in `minimumnz/reetz_early/replay_results.txt`, which also reproduces the contributor's 13 Feb, 20 Feb and 13 Mar literal outputs and the 124-entry key from the 83, 24 and 18 supplied rows; the 8 May and 25 May literals use about twenty values in no table) - blocker: no-key-material. The February and March letters that built the key are now in the folder as transcriptions with the contributor's partial readings (`minimumnz/reetz_early/`, not counted); a held-out test frozen before a letter is read, and a person's check of the transcriptions against the scans, are still open.
- Letters without a surviving key (Lilienkron (now with the contributor's partial key and readings, `liliencron_cvg/`, not counted), Gioë in Moscow, Reetz in Spain (the 24 June letter excepted), Lindenow in Sweden, Klingenberg (since read in part with a rebuilt key: `targets/klingenberg1675/`), Lincker, Meyercron 2 Jan, Høeg 21 June, Lente 21 June) - blocker: not-attempted; the whole key volume was swept and nothing fits (keyhunt.md), so the next move is a key rebuild from the ciphertext (large volumes per family) plus the cribs listed above.
- 23 March letter to Meyercron, p105.24: one open-square sign, most likely "l" - blocker: open-codes; one occurrence; Dudout's reading of the same letter (`dudout/texts/1675-03-23_meyercrone_reading.md`) and his 19 Paris letters are the retry material.

## The letter to Gioë in England of 12 January 1675 (contributed by Tomáš Pavuk, issue #720)

The first letter to Marcus Gioë in England, image 015 right page (p. 12), ending in clear on image 016. K55 reads it unchanged, which settles the survey's "image 55 family (untested)" for this correspondent: `python decode.py transcription_1675-01-12_gioe.txt` gives 132 cipher tokens, 127 resolved. Reading, measure and the five holes are in `reading_1675-01-12_gioe.md`, the translation in `reading_1675-01-12_gioe_en.md`: 44 of 49 words sure (0.898), read in part. Two one-digit slips of the copyist (579 for 576 in *pas*, 477 for 577 in *peine*) count as read under the rule of 14 Nov 2026. The passage hopes that the States General will satisfy [123] so that he does not provoke a new [488] that his Parliament would be slow to approve. Read from the scan by two OpenAI GPT readers (one without the key) and checked on the scan by Claude Fable 5.2, not blind; the project reran the decode with its own decoder and read all 132 groups on the image in the review of #720. No person has read the scan.

## Six letters to Gioë and Schröder (minimumnz, issues #1286, #1287, #1289, #1292, #1293, #1296; round 11, 5 Dec 2026)

`minimumnz/` holds, for each letter, the transcription, the unedited decipherment, the French reading with its
count and an English translation. All six are read with the image-55 key unchanged (K55), as the survey and
Tomáš Pavuk's reading of 12 January had suggested; none adds a value to `key.tsv`. The transcriptions are the
contributor's: an AI model (OpenAI Codex) transcribed the cipher from the public Rigsarkivet scans and a second
session froze its own transcription before seeing the first; no person has checked either against the images, and
nothing was checked on the scans here. The decipherments were rerun here with the folder's own decoders (`decode.py`
for 23 and 30 January and 6 February, `dudout/decode.py` for the Schröder 19 January and Gioë 13 February letters) and
reproduce the contributor's output. The cipher words were counted again by the rule of 19 Nov 2026 (a corrected
digit or letter, a supplied letter, a probable value and an unvalued code are holes):

| letter | cipher groups | cipher words | sure | share |
|---|---|---|---|---|
| Schröder 19 Jan 1675 (#1286) | 82 | 29 | 24 | 0.828 |
| Gioë 23 Jan (#1287) | 163 | 51 | 46 | 0.902 |
| Schröder 23 Jan (#1289) | 169 | 57 | 52 | 0.912 |
| Gioë 30 Jan (#1292) | 134 | 49 | 39 | 0.796 |
| Gioë 6 Feb (#1293) | 205 | 67 | 65 | 0.970 |
| Gioë 13 Feb (#1296) | 89 | 29 | 28 | 0.966 |

The last two rows were counted again on 30 Dec 2026 after a look at the scans (63 of 67 and 27 of 30 before):
`image_check/README.md`. The text below is that of 5 Dec.

All six are read in part. Differences from the contributors' own counts: #1289 (54 of 57 claimed: the 320 for 370 *du*
in *duché* is a corrected digit and 279 *Suédois* rests on a value the sheet does not give as such, so two more
holes), #1293 (64 of 67 claimed: *parlement* (579 for 576) and *où* (the u is not written) are holes). The others agree.
The content, as the contributors read it: Biermann for the Danish court tells Schröder that the junta will take up the
Swedish ambassador's memorandum, that the Hanoverian duke is bound to France and that the allies are expected to make a
diversion in the Duchy of Bremen; asks Gioë that Sir John Paull stay as the English resident (Thomas Henshaw if he
is recalled), notes England's inclination to a change of policy and the king's need of a Parliament, and warns that the
Swedes count on English help.

New value proposals in `new_values.tsv`: **123** the King of England (probable: six contexts, the 23 January one
following the clear "Résident du Roy de la Grande Bretagne"), **163** the States of Holland (probable, issue #1288;
from the Høeg letters of 26 and 30 January and the Meyercrone letter of 6 April, with Fabricius's identification of
the payers named by the contributor and not checked here), **273** the Spaniards (one digit from 276), **419** *flotte*
(second and third places). None is adopted in a reading: the groups stay holes. #1288 is not a reading: its three
places are in `dudout/texts/` and the folder's `reading_1675-01-26_hoeg.md`, `reading_1675-01-30_hoeg.md`.

## Reetz in Madrid, 24 June 1675 (minimumnz, issue #1303; round 13, 5 Dec 2026)

Catalogue 465, one dispatch: Biermann to George Reetz (Reedz) in Madrid, scans 250 right to 252 right (ids
48574201-48574203), 81 lines with groups, French. **Not K55**: the letters to Spain are a separate family (survey), and the
key used is the contributor's working key for it, `minimumnz/1675-06-24_reetz_key.tsv` (a table of codes and signs with
syllable, letter and a few word values such as 542 *majesté* and 688 *traitté*), built from repeated groups in the
February and March letters to Reetz and from the near-parallel Swedish-ambassador passage of the 13 February letter to
Høeg (read with K55, Dudout). Those letters are not in the folder, so the construction is not reproduced here; what is
checked here is the application. `decode_reetz.py` reproduces the contributor's literal output exactly: 685 groups, 667
valued, 9 doubtful, 9 unvalued; no entry of the key conflicts with another. The contributor reports that the March table
unchanged valued 624 of the 685 groups (the rest by the June additions), and that fresh AI sessions froze transcriptions
of 251 left and 252 left before seeing the key and recovered the half-paid fleet subsidy and the missing ships; those
files are not in the folder.

The content: Lyra (the Spanish minister) has paid the levy share in a form and place not those of the treaty, without
the remittance costs, and half of the fleet subsidy; of the nine ships the States promised none has reached the Sound;
the King, who has put 16,000 men in the field, expects Spain and the States to pay the arrears and the subsidies from the
requisition or at least from 1 June. The same-day German letter to Klingenberg (`targets/klingenberg1675/`) names Spain
and the States in that order and gives the same two dates; the 28 June draft has the nine ships; so the sense is
corroborated from the same chancery, not independently of it.

Counted again word by word (`minimumnz/count_reetz.py` with `1675-06-24_reetz_words_spec.txt`, holes in
`1675-06-24_reetz_holes.tsv`) by the rule of 19 Nov 2026 (a corrected digit or letter, a supplied letter, a probable value
and an unvalued code are holes):

| letter | cipher groups | cipher words | sure | share |
|---|---|---|---|---|
| Reetz 24 Jun 1675 (#1303), this count | 685 | 237 | 203 | 0.857 |
| Reetz 24 Jun 1675 (#1303), contributor | 685 | 238 | 211 | 0.887 |

Read in part. The difference from the contributor: the four values the contributor himself lists as provisional (619
*quo*, 461 *he*, FRAMEDQ *b*, 231 *r*) are holes in both counts, but FRAMEDQ also stands in two *subsides* that his count
keeps as sure (two more holes here), and six values met once and fitted to the word they stand in (PY *payement*, Csup
*escrit*, 21 *neuf*, 20 *obligez*, 600 *pied*, 740 *seize*) are holes here as values taken from context; *d'envoyer* is
sure here (the letters give it in full) and a hole in his. Counted only with his four provisional values the share is 209
of 237 (0.882). Every figure is far under the 0.95 bar. Seven words hold a corrected letter (*satisfait*, *toutes*,
*intentions*, *ceux*, *l'action*, *commencer*, *requisition*) and two a supplied one (*pour*, *effets*). The closing
paragraph (252 right) is in clear and is not counted; it is the contributor's edition and was not checked here. The
transcription is an AI model's, not checked against the images by a person or here; the key was not tested on a
letter that did not shape it, and no shuffled-key control was run.

## The Liliencron dispatches (Craig Vander Galien, issue #1386, round 18, 7 Dec 2026)

Craig Vander Galien (GitHub CraigVG) published with AI tools under his direction "Conrad Biermann to Andreas Pauli von
Liliencron, 1675: a cipher edition" (Zenodo 10.5281/zenodo.24904665, CC BY 4.0): 26 dispatches to the Danish envoy in Vienna
(5 January to 24 June 1675; two of them wholly in clear, two distinct ones of 30 March on one leaf), each with a witness, a
sign-by-sign alignment, a German reading and an English translation, and a partial key with an evidence note for every value. This
is the "Lilienkron" family of the survey above (German, numbers 14-707, signs), which had no key here. Files as downloaded on
7 Dec 2026 are in `liliencron_cvg/` (`documents/<date>/`, `documents/inventory.tsv` and `coverage.tsv`, `key/`, his prior-art note
and licence). Not filed: his code, README, CHECKS and evidence folder, and the 22 May apparatus, which name the AI tools by product.

What he reports (his figures, not re-run): the inherited 133 entries and 13 revised letter or syllable values have independent
review support; two holdout dispatches (9 March, 13 April) were chosen in advance and tested the inherited key and contain no
revised value; a blind second reader met eight revised values. Strict coverage is 10,611 of 11,077 cipher slots (95.79%), which
counts signs given a letter or syllable, not words read; he states that the readings are candidates and that conjectural words
and later context proposals keep their uncertainty (for instance the calculation after the 600,000 Reichsthaler fleet subsidy of
11 May). Priority is called provisional: two undigitised units may hold a draft, key or contemporary reading (*Koncepter til
Conrad Biermanns kopibog* 1-130; Liliencron's *Kongelige ordrer* 4-105). Fabricius (Historisk Tidsskrift 8. r. II, 1909-10, p. 37
n. 2) is credited with an unsuccessful search for the key of the dispatches other than Meyercrone's.

Checked here (`replay/replay_liliencron.py`, output `replay/replay_liliencron.out`): the recount of his 26 alignments gives 11,077
slots, 10,611 mapped (95.79%), 159 word conjectures, 288 unmapped and 19 uncertain, and agrees with his `coverage.tsv` for every
dispatch; all 10,484 `inherited` slots carry the value of his key (127 differ only by the umlaut written as a suprascript mark
on the number); the key has 163 entries (133 inherited, 14 context, 11 word conjectures, 5 row predictions). The 11 May German
reading is sense throughout (the allies' declaration of war on Sweden fixed for 5 June old style, six hundred thousand
Reichsthaler asked for the fleet and a lesser sum offered, nine ships instead of eighteen, the Lüneburg troops in Flanders, the
French ambassador). This tests alignments, key and table against each other; the witnesses are not compared with the manuscript
images here, and the German language-model check could not be run (its corpus host is blocked from this environment). Not
checked: his holdout figures, his search for earlier editions (Laursen's *Danmark-Norges Traktater* VI, Fabricius) and the
claim that the 8 June marriage reservation was known from another source.

State: not read by the repository's count (no sure-word share is given; the coverage is of signs). The key is his and partial.
His transcription of "Lilienkron" overlaps no reading filed here; the image-55 key (K55) is a different family. No comparison of
the two key tables was attempted.

## Transcription doubts

For the letter to Gioë in England of 12 January 1675 (`transcription_1675-01-12_gioe.txt`); the earlier letters of this folder predate the rule. The image is Arkivalieronline image 015, right page, enlarged with no overlay; the independent transcription is the second reader's, made without the key.

- 673 (p12.05 group 1) - read: 673; checked: image, decode, transcription; the middle digit is overwritten on the page; vo gives *voudra*; the reader without the key wrote 6?3 and settled on 673.
- 579 (p12.05 group 5) - read: 579; checked: image, decode, transcription; a clean 579 on the page although the sense wants 576 (*pas*); both readers 579; kept as written and marked `{+pa}s` in the reading.
- 576 (p12.06 group 4) - read: 576; checked: image, decode, transcription; the last digit is overwritten, 576 or 579; pa gives *pa une* and po *po une*, neither supplies the r of *par*; both readers 576; not settled, so *par* keeps its mark `[?par]`.
- 412 (p12.01 group 2) - read: 412; checked: image, decode, transcription; the reader without the key had 432; 412 on the enlarged image; fa gives *faisants*.
- 341 (p12.07 group 4) - read: 341; checked: image, decode, transcription; the reader without the key had 541; 341 on the enlarged image; ce gives *cette*.
- 652 (p12.07 group 8) - read: 652; checked: image, decode, transcription; the reader without the key had 632; 652 on the enlarged image; tu gives *nature*.
- sq (p12.08 group 9) - read: open square, no value; checked: image, decode, transcription; an empty square, without the cross of the box that stands for h on the sheet; both readers an empty square; the sense wants l (*qu'il*), kept as a hole `[?il]`.
- 477 (p12.09 group 5) - read: 477; checked: image, decode, transcription; a clean 477 on the page, not on the sheet; both readers 477; one digit from 577 pe (*peine*), marked `{+pe}ine`.
- 17 (p12.13 group 2) - read: 17; checked: image, decode, transcription; the first digit is an upright with a flag and no bowl, as the 1 of 17 at p12.02 group 1 and unlike the 5 of the 415 beside it; the key-aware reader had 17, the reader without the key 57; 57 is not a letter number on the sheet and i gives *affoibli-*.
- III (p12.02 group 3) - read: III (set1 N); checked: image, decode, transcription; the sign is crossed by the flourish of the clear *Il* in the line above and is not a different sign; n gives *faisants*.
- A (p12.03 group 4) - read: A (set2 R); checked: image, decode, transcription; written over, matched to the R sign of the sheet; r gives *pour*.

For the six letters of `minimumnz/` (issues #1286-#1296; read: as the contributor transcribed; checked: the contributor's second AI session, not the images, not by a person, and not the images here):

- 526 (Schröder 19 January, p22.01 group 3) - read: 526 (the sheet's *Majesté*); checked: decode, second AI transcription; the sense wants *me* 516 (*son mémoire*), one digit off; hole [?mémoire].
- 34? (Gioë 23 January, p25.01, last group) - read: an overwritten 3 with two more strokes; checked: both AI readers, who considered 344 and 347; no value; hole [?bien].
- Xbar, sq, blot (Gioë 23 January, p25.04, p25.07, p25.06) - read: a barred X (r in `dudout/key_K55_additions.tsv`), an open square (l in `new_values.tsv`), a blot between *personne* and *lle*; checked: both readers; holes [?sieur], [?qu'il], [?elle].
- 123 (Gioë 23 January p25v.01, 30 January p33.03 and p33.12, 6 February p42v.18) - read: 123; checked: both AI readers on the 23 January group (the first digit like the 1 of 17, not 323); no value on the sheet.
- 671/673, 341/343 (Gioë 23 January p25v.01-.02 and nearby) - read: 671 twice and 341 once, where the second reader first wrote 673 and 343; checked: enlarged crops by the contributor.
- 320 (Schröder 23 January, p26.10, group 2) - read: 320; checked: both readers; the sheet's 370 *du* is one digit off; kept as written, hole {+du}ché.
- 8 (Schröder 23 January, p26.04) - read: an isolated figure-eight, m on the sheet; the sense wants r (*intérêts*); hole [?intérêts]; see also the 8 slips in `new_values.tsv`.
- 273 (Gioë 30 January, p33.09) - read: 273 by both readers, 276 *Espagnols* on the sheet one digit off; hole.
- 18 (Gioë 30 January, p33.13) - read: 18 (c) by both readers, *partie* wants e; hole [?partie].
- ?C (Gioë 6 February, p42v.6) - read: the barred sign of the sheet's second row, c; checked: image, key sheet (30 Dec 2026, AI agent); *changement* read.
- 579 (Gioë 6 February, p42v.20, group 3) - read: 579 *po*, 576 *pa* wanted (*parlement*); checked: image (30 Dec 2026, AI agent), a plain 579, so the slip is the clerk's; read under the rule of 14 Nov 2026, marked p{+a}rlement.
- 365? (Gioë 13 February, p51v.04) - read: 368 *di*, last digit small; checked: image (30 Dec 2026, AI agent); the word (*disent*) is not finished; hole.

For the Reetz letter of 24 June 1675 (issue #1303; read: as the contributor transcribed; checked: the contributor's fresh AI sessions on 251 left and 252 left, the contributor's image comparison of 534 and 18, not by a person, and not the images here); the full list is `minimumnz/1675-06-24_reetz_transcription_doubts.tsv`:

- LAM? (H02) - read: lambda, a blot leaves only the lower loop; checked: decode, the contributor's independent reader, not the image; b gives *subsides*; hole.
- 14/18 (L23) - read: 18 after 658; checked: decode, the contributor's image comparison (closed lower eye of 8, not 14), not the image here; no value; hole with 658.
- FRAMEDQ/pbar? (R05) - read: pbar? for the a of *aucun*; checked: decode, the contributor's independent reader, not the image; the b value is not applied to this instance; hole.
- AL? (T12) - read: AL? (t), where *ceux* wants x; checked: decode, the contributor's independent viewer ("loop-h-bar"), not the image; hole.
- 532/534 (L16) - read: 534 (mo of *moitié*); checked: decode, the contributor's image comparison (angular eye, right-projecting crossbar, low hook), not the image here; 534 stands in three words.
- pbar/pbar2 (L08, L14) and L2?/pbar? (L15) - read: as the contributor wrote them (double-bar p grouped with L11 and L21); checked: decode, the contributor's independent reader, not the image; L15 *a* of *il n'en a* stays a hole.

## Escalation

- [x] siblings: the whole copybook surveyed page by page (survey_A/B.tsv); the leaves around images 108-109 opened; the Høeg letter of 2 Jan reads with the same key.
- [x] clear-pages: no decipherment in the copybook; the clear Meyercron letter of 20 Feb (images 67-70) is a near-parallel of the Lindenow letter of 22 Feb (image 71), noted as a crib, not a decipherment.
- [x] known-keys: all 309 images of TKUA "Chiffer" 1670-1709 dated and the 1670s keys tested on every family (keyhunt.md); only image 55 reads.
- [x] print: web searches 26 Oct 2026 (Biermann 1675 cipher; Meyercron 1675 despatches; Just Høeg 1675 letters; Danish diplomatic ciphers): no edition of these letters or their ciphers found. Not on DECODE, Tomokiyo or Lasry.
- [x] key-rebuild, Reetz family: done in part by the contributor (minimumnz, issue #1303), whose working key reads the 24 June letter at 203 of 237 sure words; the construction from the February and March letters (83, then 106, then 124 entries) was supplied on 5 Dec 2026 and replayed in round 14: `minimumnz/reetz_early/`. Not yet: a key for the other keyless families and a held-out test of the Reetz key on a letter that did not shape it.
- [ ] key-rebuild: not yet for the other families (image-55 gaps from use, now with six more letters of Gioë and Schröder read in `minimumnz/`: 123, 163, 273, 419, 279 have contexts in `new_values.tsv`; ciphertext-only rebuild for the keyless families).
- [ ] retry: not yet. Write-up sweep, 9 Dec 2026: the open K55 codes (123, 163, 273, 419, 279, the open squares) were not retried: they need the Gioë originals (Rigsarkivet received reports 63-57, legation copybook 63-142) or the untranscribed Gioë letters of 9 March - 24 June, and no scan was at hand in the session (Rigsarkivet hosts refused by the session's network).

## Files

- `fetch.sh` downloads the scans (`sh fetch.sh book 48573952 255`, `sh fetch.sh keys 48691476 309`);
  images are git-ignored.
- `contact.py`, `crop.py`: contact sheets and crops for reading the scans.
- `key.tsv`: the image-55 key; `decode.py`: applies it to a transcription.
- `minimumnz/1675-06-24_reetz_*`: the Reetz letter of 24 June 1675 (transcription, doubts, the contributor's working key, decryption, ledger, reading, translation, holes); `minimumnz/decode_reetz.py` applies that key, `minimumnz/count_reetz.py` recounts the sure words.
- `transcription_p104-105.txt`, `ct_1675-03-23.txt`: the 23 March cipher; `reading_1675-03-23_meyercron.md`.

- `liliencron_cvg/`: Craig Vander Galien's Liliencron edition (26 dispatches, partial key v3.0); `replay/replay_liliencron.py` recounts it.

## Readings contributed by Brice Dudout (28 Oct 2026)

`dudout/` holds 26 further letters read with the image-55 key (frozen independently on 26 Oct 2026):
Høeg 13 Feb - 5 June 1675 (7) and Meyercrone 16 Feb - 21 June 1675 (19, including 23 March, which can be compared
with `reading_1675-03-23_meyercron.md`). See `dudout/README.md`.

## 14 Nov 2026: reading audit, sections I (full texts) and J (readability)

- The 26 letters contributed by Brice Dudout (`dudout/texts/`) were read as sentences one by one. Each French
  reading (`*_reading.md`) is coherent from end to end; what is open in them is a handful of name codes left as ‹n›
  (‹261›, ‹94›, ‹543›, ‹514›, ‹163›, ‹254›, ‹37›, ‹349›, ‹53›, ‹4989›, ‹280›, ‹32›, ‹35›, ‹145›, ‹256›, ‹59›, ‹29›,
  ‹266›), several with the contributor's gloss in braces. None breaks a sentence. `python decode.py` in `dudout/`
  was rerun on every transcription and reproduces every `*_decryption.txt` byte for byte. Each entry of
  `outcome.texts` now carries `reading_review` (grade A) and `read_share` (the decoder's own count, tokens with a
  value over cipher tokens; lowest 0.976, the 42-token letter to Høeg of 5 June).
- The decryption files are raw decoder output (unspaced, sign 9 printed as `{r|t|a}`); the sentences are in the
  reading files, which settle spacing, accents and the r/t/a choice from context. The contributor's English
  translations are complete in sense but lightly condensed in places (for example the 13 April letter drops
  "il y a deja quelque temps"); they were left as contributed.
- Document A (23 March 1675, Meyercron) had no `outcome.texts` entry of its own. Added: `transcription_p104-105.txt`,
  `reading_1675-03-23_meyercron.md` (line-by-line decipherment and reading) and a new English translation,
  `reading_1675-03-23_meyercron_en.md`. `decode.py` rerun: 263 cipher tokens, 262 resolved (99.6%).
- Profile corrected: `outcome.notes` said "only one letter of the copybook read so far" and the
  `fraction_read_source` said the other letters were not transcribed; both were out of date.
- Not done: the eleven Høeg letters of 2 Jan - 9 Feb read in this folder (`reading_1675-01-02_hoeg.md` ...
  `reading_1675-02-09_hoeg.md`) are still not in `documents[]` or `outcome.texts`, and the 26 Dudout entries use doc
  ids that `documents[]` does not list. Each of the eleven needs a `documents[]` record, a review and a separate
  English translation file (each reading file carries an English paragraph).

## 7 Dec 2026: further K55 letters contributed by Brice Dudout (Gioë in England, Schröder, Meyercrone)

`dudout/gioe/` (ten letters to Gioë in England, 23 Jan - 11 June 1675, 451 of 515 cipher words sure, 0.876) and
`dudout/schroeder-meyercrone/` (Schröder 19 Jan, 23 Jan, 6 Feb and Meyercrone 6 Feb 1675, 79 of 100 sure), read in
part with the image-55 key unchanged, on 17 Nov 2026. Six of these letters (Gioë 23 Jan, 30 Jan, 6 Feb, 13 Feb;
Schröder 19 and 23 Jan) were published first by minimumnz (5 Dec 2026); for those, ours is an independent
confirmation. Note: `dudout/key_K55.tsv` (frozen, hash-checked by `dudout/decode.py`) still labels 154 "d'Espagne";
the sheet and `key.tsv` give the Swedish ambassador, which the readings use. The file is left unchanged.
