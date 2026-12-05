# Biermann copybook 1675 (Unsolved Catalogue no. 465)

Status: in progress (every image-55 letter to Høeg and Meyercron read, eleven here and 26 by Brice Dudout in `dudout/`; Gioë in England: 12 January and five more letters read in part, Schröder 19 and 23 January read in part, see `minimumnz/`; the other Gioë and Schröder letters and the letters without a key open)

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

## Remaining gaps

- Letters under the image-55 key to Gioë in England and Schröder not yet read: Gioë 9 March, 27 April, 4 May, 15 May, 22 May, 1 June, 5 June, 11 June and 24 June (the survey lists cipher on most of them), Schröder 30 January (2 lines) and 6 February (3 lines) - blocker: not-attempted; every Høeg and Meyercron letter of this family is read (eleven here, 26 more in `dudout/`), the Gioë letters of 12, 23, 30 January, 6 and 13 February and the Schröder letters of 19 and 23 January are read in part (below), so these are what is left of it.
- Codes 123, 163, 273, 419 and 279, `34?` (23 January Gioë, `bien`), `365?` (13 February Gioë), `?C` (6 February Gioë, *changement*) and the open square `sq`, the barred X and the `blot` - blocker: open-codes; probable values are proposed in `new_values.tsv` (123 the King of England, from six places; 163 the States of Holland; 273 the Spaniards; 419 *flotte*; 279 the Swedes) from one or two contexts each and none is on the sheet; the sheet as transcribed here (`key.tsv`) gives 279 as *Traktat? / Vertrag?* and Dudout's table as *Suédois (Svenske ?)*. They need a second source: the originals of the Gioë reports (Rigsarkivet received reports, box 63-57, and the legation copybook, 63-142, named by the contributor and not opened here) or further letters.
- The six letters of `minimumnz/`: the transcriptions are an AI model's from the public scans, checked by a second AI session (blind in four letters), with no person having looked at the scans; a person's check of the doubtful signs (`34?`, `365?`, `?C`, `sq`, `blot`, the 320 of the 23 January Schröder, the 579 of the 6 February Gioë) is open - blocker: not-attempted; a person has not looked at the scans.
- Gioë, 12 January 1675: codes 123 and 488, the open square, 31, and an r that is not written in *par* - blocker: open-codes; 44 of 49 words sure. `new_values.tsv` proposes values for three of them; the other Gioë letters to England are the place to confirm them.
- Letters without a surviving key (Lilienkron, Gioë in Moscow, Reetz in Spain, Lindenow in Sweden, Klingenberg (since read in part with a rebuilt key: `targets/klingenberg1675/`), Lincker, Meyercron 2 Jan, Høeg 21 June, Lente 21 June) - blocker: not-attempted; the whole key volume was swept and nothing fits (keyhunt.md), so the next move is a key rebuild from the ciphertext (large volumes per family) plus the cribs listed above.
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
| Gioë 6 Feb (#1293) | 205 | 67 | 63 | 0.940 |
| Gioë 13 Feb (#1296) | 90 | 30 | 27 | 0.900 |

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
- ?C (Gioë 6 February, p42v.6) - read: a C sign more curved than the sheet's; no value; hole [?changement].
- 579 (Gioë 6 February, p42v.20, group 3) - read: 579 *po*, 576 *pa* wanted (*parlement*); hole p{+a}rlement.
- 365? (Gioë 13 February, p51v.04) - read: 365 or 363, both readers prefer 365; neither on the sheet; hole.

## Escalation

- [x] siblings: the whole copybook surveyed page by page (survey_A/B.tsv); the leaves around images 108-109 opened; the Høeg letter of 2 Jan reads with the same key.
- [x] clear-pages: no decipherment in the copybook; the clear Meyercron letter of 20 Feb (images 67-70) is a near-parallel of the Lindenow letter of 22 Feb (image 71), noted as a crib, not a decipherment.
- [x] known-keys: all 309 images of TKUA "Chiffer" 1670-1709 dated and the 1670s keys tested on every family (keyhunt.md); only image 55 reads.
- [x] print: web searches 26 Oct 2026 (Biermann 1675 cipher; Meyercron 1675 despatches; Just Høeg 1675 letters; Danish diplomatic ciphers): no edition of these letters or their ciphers found. Not on DECODE, Tomokiyo or Lasry.
- [ ] key-rebuild: not yet (image-55 gaps from use, now with six more letters of Gioë and Schröder read in `minimumnz/`: 123, 163, 273, 419, 279 have contexts in `new_values.tsv`; ciphertext-only rebuild for the keyless families).
- [ ] retry: not yet.

## Files

- `fetch.sh` downloads the scans (`sh fetch.sh book 48573952 255`, `sh fetch.sh keys 48691476 309`);
  images are git-ignored.
- `contact.py`, `crop.py`: contact sheets and crops for reading the scans.
- `key.tsv`: the image-55 key; `decode.py`: applies it to a transcription.
- `transcription_p104-105.txt`, `ct_1675-03-23.txt`: the 23 March cipher; `reading_1675-03-23_meyercron.md`.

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
