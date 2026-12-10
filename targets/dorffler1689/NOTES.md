# dorffler1689: Simon Dörffler to King Charles XI of Sweden, Warsaw, 17 May and 22 July 1689, and 14 February 1690 (catalogue 1773; 19/103)

**Status:** Read in part (13 of 140 cipher words are holes, read share 0.907, under the 0.95 bar) with the known original Riksarkivet key (`key_original.json`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and independently blind-verified by an independent AI session (the contributor's tooling) on fresh high-resolution Riksarkivet IIIF crops (`VERIFY.md`). The despatch of 22 July 1689 (images 540 right and 541 left, same volume and key) added from PR #1640 in round 32, files in `p540/`: read in part, 113 of 121 cipher words (0.934), with `key_corrections.tsv` (223 *wie*, 225 *wir*). Both despatches: 240 of 261 cipher words (0.920). The cipher passage of the despatch of Warsaw, 14 February 1690 (volume 19/103, image 17 right; same key) added from PR #1750 in round 34, files in `v103p17/`: read, 50 of 50 cipher words, its four marginal groups placed by the insertion sign. All three despatches: 290 of 311 cipher words (0.932), read in part.

This target responds to the maintainer's 2 Dec 2026 note in `research/dudout_dorffler1773/original_key/README.md` (*"With the key held, 19/100-103 become candidates for a reading with the known key; no target has been opened"*).

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 17 May 1689
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`), images `00502` (right) and `00503` (left)
  - Image 502: <https://sok.riksarkivet.se/bildvisning/R0003596_00502>
  - Image 503: <https://sok.riksarkivet.se/bildvisning/R0003596_00503>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003596/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** As noted in `catalogue.json` (#1773), this despatch carries a contemporary Stockholm chancery interlinear decipherment in pale ink above most cipher lines. Crucially, however, our direct mechanical decoding with the original key reproduces the full text independently, exposes eight specific encipherer slips by Dörffler, and explains why the 1689 Stockholm clerk left a five-dash blank (`- - - - -`) on line `R09` (`57.136.16.34`, decoding literally to `qwact`/`qwaet` — a double slip for *bewacht* or *bewart*).

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20 (`1680- S. Dörfler (a=14)`), ordered copy RA-FF 2026/100525 (24 Nov 2026).
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (`data/key_original.json`, commit `5916c9a`, CC BY 4.0), copied from `research/dudout_dorffler1773/original_key/key_original.json` (sha256 `c75edf5c2b34e9442dfdc3bd050c8b578627dc32816f8923372ee134999b7db2`) into `key.tsv`.
- **System:** 334 numeric codes (`14–39` and `40–65` homophonic a–z; `66–145` syllabary `ba..zu`; `146–249` high-frequency German words and numbers; `250–348` diplomatic/military nomenclator). Nulls: `1–13`, `155`, and `>=349`.

## Prior-Print Check

Web searches for Simon Dörffler's 17 May 1689 despatch (`"Simon Dörffler" OR "Dörfler" "Marienburg" "1689" "Ehrenhard" OR "dreymahl hundert tausend" OR "Geldsäcken"`) returned no published edition or transcript.

## Encipherer Slips & Gutter Completions

Applying `decode.py` mechanically to `transcription_1689-05-17.txt` yields continuous 1689 German across all 24 cipher lines, with seven minor encipherer slips (an eighth, R02, withdrawn in round 32 when 223 and 225 were found exchanged) documented transparently in `reading_1689-05-17.md`:
1. `R02`: `225.17` (`wied`) for `223.17` (*wird*). **Withdrawn in round 32 (9 Dec 2026):** `key.tsv` has 223 and 225 exchanged (see "The key: 223 and 225" below); with `key_corrections.tsv` (225 *wir*), `225.17` is *wird* as written, so this is not a slip.
2. `R07`: `86` (`ga`) missing final `r` (*gar*).
3. `R08`: `ge.ma.c.h` missing final `t` (*gemacht*).
4. `R09`: `57.136.16.34` (`qwact`; the verifier reads `18` = `qwaet`) where the 1689 Stockholm clerk left `- - - - -`; likely a slip for *bewacht* (`67.136.16.22.34`) or *bewart* (`67.136.58.34`), kept explicitly uncertain (`[?bewacht]`).
5. `R10`: `87.113.27.106.54` (`genimman`) for *genommen* (`113` for `114` *no*, `106` for `107` *me*).
6. `R12`: `14.25.32.58` (`alrr`) for *alter* (`32` missing leading `1` of `132` *te*), and `112` (`ne`) for `111` (`na`) in *nahmens*.
7. `L04`: `1.162` (written `1162` = null `1` + `162` *durch*, or doubled initial `1`).
8. `L05`: `283.143.47` (`creditzig`) — digit transposition of `238` (*sieben*) for *siebenzig* (70,000 gulden).

Seven tokens at the inner binding of `503L` (`132~`, `122~`, `35~`, `87~`, `122~`, `211~`, `131~`) are partly clipped by the gutter and marked in brackets.

## Historical Significance

In May 1689, following the collapse of the Palatine marriage negotiations for Prince Jakub Sobieski (blamed in the clear opening on Louis XIV's devastation of the Palatinate), Dörffler uses cipher to report a **secret domestic and financial rift between King John III Sobieski and Queen Marie Casimire (*Marysieńka*)**—a couple celebrated in popular historiography for their romantic correspondence. According to Warsaw court whispers, the Queen had secretly siphoned off a vast sum—rumored at **300,000 thalers**—from the royal treasury stored at **Marienburg (Malbork)**, bribing the treasury officer (who then fled), without the King yet knowing the full scale of the loss. Simultaneously, the royal steward (*Oeconomus*) of Marienburg, a German former tailor named **Ehrenhard** promoted to an office once held by senators, had lost over **70,000 gulden** through imprudent grain sales—prompting Sobieski's intended audit trip to Prussia, which the Queen actively worked to block. Dörffler adds that the Queen was expected to deploy part of the diverted Marienburg funds at the provincial *sejmiki* (*Landtage*) to buy the support of the leading Polish nobles (*Capita Nobilitatis*).

## Contributor

Transcribed, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>), with independent blind verification by an independent AI session (the contributor's tooling). Original key transcription by **Mike German (Steps Ventures)** (CC BY 4.0).

## Checked here (maintainer review, round 20, 7 Dec 2026)

- `key.tsv` equals `research/dudout_dorffler1773/original_key/key_original.json` on all 334 values.
- `decode.py` re-run on a copy reproduces `decryption_1689-05-17.txt` byte for byte; the transcription holds 414 code groups, 128 distinct (the `{}` bridges left out, the `~` marks dropped).
- Images `R0003596_00502` and `00503` viewed at 1800 px (Riksarkivet IIIF): the 13 + 11 cipher lines with the Stockholm clerk's interlinear decipherment above them; the gloss agrees with the reading where legible (*Geld Säcken*, *Reisauss genommen haben*), the clerk's dashes after *Schatz* are on 502, the gloss is clipped with the digits at the right gutter of 503, and the clear close (*Warschau d. 17. Maji 1689*) is on 503 left. The R02 digits agree with the transcription. The other lines were not recounted digit by digit.
- Class: the contributor called it "read"; counted by the README rules it is **read in part**. Cipher words: 140 (the reading has 155 words, 15 are clear bridges). Holes by words: 7 with a group clipped at the gutter (*S[te]lle*, *Senato[re]s*, *Verka[u]f*, *[Re]uision*, *Land[ta]gen*, *[ge]than*, *[von]*, the tilde groups of the transcription), *[sieben]zig* (283 for 238, two digits transposed, not clipped); *ga[r]*, *gemach[t]*, *ge[nomme]n*, *al[te]r* (letters or a digit missing in Dörffler's enciphering, so not one-digit slips); *[?bewacht]*: 13, so 127 of 140 = 0.907. *wied* for *wird* (225 for 223; superseded in round 32: with 223 and 225 exchanged, 225 is *wird* as written, not a slip) and 112 for 111 in *nahmens* are one-digit slips against the surviving period key, seen on the image, and count as read. The gutter holes may close on a flatter scan or the volume.
- The model name and version of the contributor's verifying tool and a local file path were removed from `NOTES.md` and `VERIFY.md`; `profile.json` credits the tool generically.

## The despatch of 22 July 1689, images 540 right and 541 left (PR #1640, Andrew Aymeloglu, 9 Dec 2026)

All the cipher of Dörffler's despatch from Warsaw of 22 July 1689 (19/102, the same volume and key as 17 May 1689) stands
on the right page of image 540 and the left page of image 541. Andrew Aymeloglu (GitHub: @aaymeloglu) filed it as a new
folder `dorffler1689p540`; the round-32 review merged it here as document `1689-07-22-p540`, files in `p540/` (his notes
as `p540/README.md`, method in `p540/VERIFY.md`, the blind passes, edits and counts in `p540/work/`).

- **What it says:** a royal rescript has told Dörffler to go carefully in what touches the Elector of Brandenburg's
  interest at the Polish court and to hold back what he had said in the Elector's favour; he had thought it needless to
  say more, having learned what the lords and the King declared on the security of Ducal Prussia to the Elector's
  ministers at the last diet. Six weeks earlier the Imperial minister at Stockholm, Count Nostitz, had told Baron
  Zierowsky that Brandenburg's conduct in the Holstein affair looked suspect to Sweden; that distrust is now lifted by the
  treaty concluded at Altona. (The identifications of Zierowsky and Nostitz and the Altona settlement are the
  contributor's and were not checked against a reference work.)
- **Method:** two AI passes of both pages, a third on the disputed lines, majority rule fixed and the text frozen and
  hashed before decoding; `key.tsv` with `key_corrections.tsv` (neither 223 nor 225 is written on these pages). Mike
  German's one-pass transcription agrees on 330 of 340 groups. No person compared the transcription with the images.
- **Count:** 121 cipher words, 105 as the key gives them, 8 with a one-digit slip inside a word, 8 holes:
  **113/121 = 0.934**, read in part. The holes: five words garbled in Dörffler's enciphering (*zwischenst* for *selbst*,
  *letxrn*, *minirte*, *tgctaten*, *gehodan*), two whole-word groups one digit off (123 for 223 *wie*, 117 for 317
  *König*; the rule does not take a whole-word group, and Mike German's transcription has 123 and 117 too), and the
  last group of L02 (31 and a digit in the binding fold; 314 is *Holstein*). `p540/work/counts.json` gives 0.95 because
  `verify.py` counts the two whole-word groups as slips; they are holes here.

### Checked here (round 32, 9 Dec 2026)

- `python3 p540/work/verify.py` passes; `p540/decode.py` reproduces `p540/decryption_1689-07-22.txt`.
- Images `R0003596_00540` and `00541` viewed at full size (Riksarkivet IIIF). The last group of L02 shows 31 and an
  upright running into the fold; it cannot be read on the scan, so it stays a hole.
- Every hole has an outside blocker (the writer's own errors, whole-word groups, the fold), so the despatch is read in
  part and written up as such on this target's page.

## 19/103 image 17 right, the despatch of 14 February 1690 (PR #1750, Andrew Aymeloglu, 10 Dec 2026)

The right-hand page of image 17 of volume 19/103 (R0003597) is the closing page of Dörffler's despatch from Warsaw of
14 February 1690 (it opens on image 16 right; images 16 right and 17 left are in clear) and holds its one cipher passage
(7 lines, 119 groups, four of them in the margin). Andrew Aymeloglu (GitHub: @aaymeloglu) filed it as a new folder
`dorffler1690`; the round-34 review merged it here as document `1690-02-14-v103p17`, files in `v103p17/` (his notes as
`v103p17/README.md`, method in `v103p17/VERIFY.md`, the blind passes and counts in `v103p17/work/`). Volume 19/103 has
no catalogue entry; the key is the one this folder reads, so the page belongs here (one key, one folder).

- **What it says:** during the Diet, the Crown Hetman is in league with the Sapiehas, the Crown Marshal, the Voivode of
  Posen and the Voivode of Płock, and others besides; it will be a great wonder if the King can thwart them all and bring
  the Diet to its end.
- **Method:** two blind AI passes (alike at all 119 groups), the rule for the marginal groups fixed before any reading,
  text frozen and hashed before decoding; `key.tsv` with `key_corrections.tsv` (223 once, 225 twice). Mike German's
  one-pass transcription agrees on 117 of 119 groups. No person compared the transcription with the image.
- **Count:** 50 cipher words (*Cron Feldtherr*, *Cron Marschalck* as two each), all as the key gives them: **50/50 =
  1.0**, read, with the four marginal groups (211.119.127.28, *von Posen*) placed after the fifth group of R03.

### Checked here (round 34, 10 Dec 2026)

- `python3 v103p17/work/verify.py` and `v103p17/work/margin_as_written.py` print the stated counts; `v103p17/decode.py`
  reproduces `v103p17/decryption_1690-02-14.txt`.
- Image `R0003597_00017` viewed at full size (4036 px, Riksarkivet IIIF). The four groups stand in the left margin
  before R03, closed by a tall bar; a hash sign stands above R03 over the gap after 157 (the interlinear hand's line
  runs through it). The interlinear decipherment reads *dem Cron Marschall dem Woiwoden von Poßen und dem von Plotzk*,
  the placed order.
- **The marginal groups: placement accepted.** Omitted words written in the margin and keyed by a sign are part of the
  writer's text, and three things agree: the sign over the gap after 157, the syntax (without *von Posen* the text has
  *dem Woywoden* of no place beside *dem von Plotzk*, and read where written the groups split *de|m*), and the
  decipherer of the time. Whose the sign is cannot be told; the class does not rest on the sign alone. Read where
  written, the count would be 47 of 51 (0.922).
- Print: the contributor's Google Books and archive.org searches found no edition (`v103p17/README.md`); not repeated.

## The key: 223 and 225 (round 32, 9 Dec 2026)

Mike German's transcription of the original key (`key.tsv`) has 223 *wir* and 225 *wie*. Andrew Aymeloglu (PRs #1639,
#1640) found that the two are exchanged, and the round-32 review accepted it: `key_corrections.tsv` (223 *wie*,
225 *wir*) is applied by `decode.py` after `key.tsv`, here and in `targets/dorffler1682/`. Grounds:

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

- 18 or 16 (R09, `57.136.16.34`, the verb after *Schatz*) - read: 16, giving *qwact*, proposed [?bewacht]; checked: image (the Stockholm clerk left dashes over these four groups, the blind second pass reads 18, *qwaet*, [bewart?]), decode (neither value gives a word); unresolved, a hole
- 23? (R03, `107.54.23.28.21...`) - read: 23 (i) in *Misverstandnus*; checked: image (the blind second pass queries the digit), decode, interlinear gloss (*Misverständnuß*); sure
- 2[3/8]4 (R07, `211.234.106...`) - read: as transcribed; checked: image (blind second pass: 3 or 8), decode (234 and 284 both fit *Thalern*), interlinear gloss; sure, the word is *Thalern* either way
- 283 (L05) - read: 238 (*sieben*) in *siebenzig*, two digits transposed; checked: image (the digits are as transcribed), decode (283 gives *credit*), interlinear gloss (the gloss supplies the sum, as the blind second pass notes); hole, two digits changed
- 1162 (L04) - read: null 1 then 162 (*durch*); checked: image (written 1162), decode (162 durch, 1 is a null); sure
- 225 (R02) - read: 225 (*wir*, so *wird*); checked: image (the 502 view shows 225), decode (*wird* with key_corrections.tsv), key; sure (until round 32 it was read as a one-digit slip for 223 under the key as transcribed)
- seven groups at the 503 gutter (`132~ 122~ 35~ 87~ 122~ 211~ 131~`) - read: partial words *S[te]lle* and so on, see Checked here; checked: image (clipped at the binding at 1800 px), decode (the groups spell the end of the word, the lost letters are supplied from the sense and the gloss); holes
- [p540] 36 (R06, 1st group) - read: 33 (s); checked: image, decode, transcription; image (the frozen majority reading is 36), decode (ge-w-p-ro-c-he-n > gesprochen; the clerk's line reads gesprochen), transcription (Mike German's one-pass transcription has 36); one-digit slip inside a word, transcription keeps 36
- [p540] 57 (R08, 10th group) - read: 56 (p); checked: image, decode, transcription; image (the frozen majority reading is 57), decode (s-q-re-c-he-n > sprechen; the clerk's line reads sprechen), transcription (Mike German's one-pass transcription has 57); one-digit slip inside a word, transcription keeps 57
- [p540] 123 (R11, 1st group) - read: 223 (wie); checked: image, decode, transcription; image (the frozen majority reading is 123), decode (ri auch der König > wie auch der König (223 is wie, see key_corrections.tsv); the clerk's line reads wie), transcription (Mike German's one-pass transcription has 123); one digit from the value wanted, but the group is a whole word, so it is counted as a hole; transcription keeps 123
- [p540] 117 (R11, 4th group) - read: 317 (könig); checked: image, decode, transcription; image (the frozen majority reading is 117), decode (pe > König; the clerk's line reads König), transcription (Mike German's one-pass transcription has 117); one digit from the value wanted, but the group is a whole word, so it is counted as a hole; transcription keeps 117
- [p540] 84 (R11, 9th group) - read: 54 (n); checked: image, decode, transcription; image (the frozen majority reading is 84), decode (i-fo > in; the clerk's line reads in), transcription (Mike German's one-pass transcription has 84); one-digit slip inside a word, transcription keeps 84
- [p540] 16 (L01, 9th group) - read: 18 (e); checked: image, decode, transcription; image (the frozen majority reading is 16), decode (Zi-c-ro-w-s-ki > Zierowski; the clerk's line reads Zierowsky), transcription (Mike German's one-pass transcription has 18); one-digit slip inside a word, transcription keeps 16
- [p540] 112 (L03, 15th group) - read: 212 (vor); checked: image, decode, transcription; image (the frozen majority reading is 112), decode (ne-ge-ko-m-me-n > vorgekommen; the clerk's line reads vorgekommen), transcription (Mike German's one-pass transcription has 112); one-digit slip inside a word, transcription keeps 112
- [p540] 56 (L06, 14th group) - read: 58 (r); checked: image, decode, transcription; image (the frozen majority reading is 56), decode (we-i-t-p-ung > Weitrung), transcription (Mike German's one-pass transcription has 56); one-digit slip inside a word, transcription keeps 56
- [p540] 54 (L07, 5th group) - read: 51 (l); checked: image, decode, transcription; image (the frozen majority reading is 54), decode (ein-ma-h-n > einmahl; the clerk's line reads einmahl), transcription (Mike German's one-pass transcription has 54); one-digit slip inside a word, transcription keeps 54
- [p540] 165 (L07, 14th group) - read: 105 (lu); checked: image, decode, transcription; image (the frozen majority reading is 165), decode (g-er-c-k-lich > glücklich; the clerk's line reads glücklich), transcription (Mike German's one-pass transcription has 185); one-digit slip inside a word, transcription keeps 165
- [p540] 24 or 34 (L02, 3rd group) - read: 34 (t); checked: image, decode, transcription; image (readers A, C), decode (ge-da-c-h-t), transcription (Mike German's one-pass transcription has 24); probable
- [p540] 24 or 28 (R02, 10th group) - read: 28 (n); checked: image, decode, transcription; image (reader A), decode (i-n-t-er-es-se), transcription (Mike German's one-pass transcription has 28); probable
- [p540] 177 or 127 (R05, 11th group) - read: 127 (se); checked: image, decode, transcription; image (reader B's second reading), decode (dess-se-n), transcription (Mike German's one-pass transcription has 127); probable
- [p540] 97 or 92 (R06, 5th group) - read: 92 (he); checked: image, decode, transcription; image (reader C), decode (c-he), transcription (Mike German's one-pass transcription has 92); probable
- [p540] 948 or 145 (R08, 8th group) - read: 145 (zu); checked: image, decode, transcription; image (reader C; the first glyph is under a clerk's stroke), decode (zu), transcription (Mike German's one-pass transcription has 141); probable
- [p540] 159 or 59 (R12, 3rd group) - read: 59 (s); checked: image, decode, transcription; image (readers A, B, C second reading; a blot stands before the 5), decode (securitati-s), transcription (Mike German's one-pass transcription has 59); probable
- [p540] 83 or 33 (R13, 17th group) - read: 33 (s); checked: image, decode, transcription; image (reader A's second reading), decode (er-s-c-hi-e-ne-n-e), transcription (Mike German's one-pass transcription has 83); probable
- [p540] 74 or 24 (R14, 17th group) - read: 24 (k); checked: image, decode, transcription; image (readers A, B), decode (er-k-la-re-t), transcription (Mike German's one-pass transcription has 24); probable
- [p540] 230 (R11, 5th group) - read: as written (*zwischen*-st), a hole; checked: image, decode; image (first reading 230, one reader also 280), decode (203, *selb*, is wanted: two digits exchanged; the clerk has no word here); not read
- [p540] 37.32 (R13, in *letxrn*) - read: as written, a hole; checked: image, decode; image (all passes), decode (39, z, and 132, te, are wanted: two errors in one word; the clerk has *letzten*); the digits are sure, the word is not
- [p540] 53.48.54.48.58.132 (L01, *minirte*) - read: as written, a hole; checked: image, decode; image (all passes), decode (58, r, where s is wanted, and the final r is missing; the clerk has *Minister*); the digits are sure, the word is not
- [p540] 31 and a stroke in the fold (L02, 16th group) - read: 31 (*q*), a hole; checked: image, decode; image (all three readers saw 31 and part of a further upright at the binding fold and none named the digit; one AI reviewer read it as a probable 4), decode (314 is *Holstein*, which the clerk has); a digit in the fold, not read
- [p540] 21 (L08, in *tgctaten*) - read: as written, a hole; checked: image, decode; image (all passes), decode (121, ra, is wanted: a digit dropped, which the slip rule does not take; the clerk has *Tractaten*); not read
- [p540] 76 (L09, in *gehodan*) - read: as written, a hole; checked: image, decode; image (all passes), decode (67, be, is wanted: two digits exchanged; the clerk has *gehoben*); the digits are sure, the word is not
- [v103p17] 25 or 75 (R02, 15th group) - read: 25 (l); checked: image, decode, transcription; image (reader A reads 25 with no alternative; reader B reads 25 first and allows 75 for the hooked top of the first digit), decode (ma-r-s-c-ha-l-c-k; 75 cu gives no word), transcription (Mike German has 25); sure
- [v103p17] 47 or 41 (R04, 12th group) - read: 47 (g); checked: image, decode, transcription; image (reader A reads 47; reader B reads 47 first and allows 41, a tail from the writing above hiding the top of the last digit), decode (g-ro-s; 41 b gives no word), transcription (Mike German has 47); sure
- [v103p17] 156 (R01, 9th group) - read: 156 (der); checked: image, decode, transcription; image (both readers read 156 and note a descender from the writing above passing between the 5 and the 6), decode (nun der Cron Feldtherr), transcription (Mike German has 186, lass, which gives no word); sure
- [v103p17] 81 (R06, 2nd group) - read: 81 (fa); checked: image, decode, transcription; image (both readers read 81), decode (fa-h-re-n), transcription (Mike German has 31, q, which gives no word); sure
- [v103p17] the place of 211.119.127.28 (margin beside R03) - read: after the 5th group of R03 (157); checked: image, decode, transcription; image (both readers, each on their own, describe a hash sign above R03 over the gap between 157 and 215 and no other sign), decode (dem Woywoden von Posen und dem von Plotzk; where written, de von Posen m Woywoden), transcription (Mike German has the four groups at the start of the line, as written); probable; round 34: the full-size image shows the groups in the margin, closed by a bar, and the hash over the gap after 157; the interlinear decipherment has the placed order, and the syntax needs von Posen after Woywoden; placement accepted
- [v103p17] a thin stroke after the last group of R01, at the edge of the page - read: not a group; checked: image, decode; image (both readers leave it out: thinner and paler than the digits, no dot after it), decode (as a 1 it would be a null); probable

## Remaining gaps

- Seven gutter-clipped groups on image 503 and the lost letters of *S[te]lle*, *Senato[re]s*, *Verka[u]f*, *[ge]than*, *[Re]uision*, *[von]*, *Land[ta]gen* - blocker: needs-physical-access (a flatter scan or the volume; the page curves into the binding and the interlinear gloss is clipped there too)
- *ga[r]*, *gemach[t]*, *ge[nomme]n*, *al[te]r*, *[sieben]zig*, where the enciphering dropped a letter or changed two digits - blocker: no-key-material (the key gives the surviving letters; the rest is supplied from the sense)
- The verb after *Schatz* on R09 (*[?bewacht]* or *[bewart?]*) - blocker: illegible (the Stockholm clerk left dashes too, and the two passes differ on one digit)
- A person's check of the 414 groups against the images - blocker: needs-physical-access (transcription by AI sessions only)
- [p540] five words garbled in the cipher itself (zwischenst, letxrn, minirte, tgctaten, gehodan) - blocker: no-key-material; the digits are agreed by all passes and no one-digit change gives the word: Dörffler's own enciphering errors
- [p540] two whole-word groups one digit from the word wanted (123 for 223 wie, 117 for 317 König) - blocker: no-key-material; the ink has 123 and 117 (Mike German agrees) and the one-digit rule does not take a whole-word group
- [p540] the last group of L02 (31 and a digit in the fold; 314 is Holstein) - blocker: needs-physical-access; the digit is hidden in the binding fold of the scan
- [p540] a person's check of the 340 groups against images 540 and 541 - blocker: needs-physical-access; the transcription is by AI sessions
- [v103p17] a person's check of the 119 groups and of the sign that places the marginal groups against image 17 - blocker: needs-physical-access for a person's check; the transcription is by AI sessions

Outside the documents counted here: the other coded pages of 19/103 (images 33 to 36 and later) are open; the volume has no catalogue entry.

## Escalation

- [x] siblings: the despatch of 22 July 1689 (images 540-541) added in round 32; the despatch of 14 Feb 1690 (19/103, image 17 right) added in round 34; 19/102 and the neighbouring volumes 19/100 (1772) and 19/103 hold more Dörffler despatches; the 6 Dec 1682 despatch is read in `targets/dorffler1682/`; the others stay open
- [x] clear-pages: the despatch has clear bridges and a clear close; the Stockholm interlinear decipherment is on the page and agrees where legible; it was consulted for the digits and not transcribed as a text
- [x] known-keys: the original key (Chifferklaver vol. 3, III:20) is the key applied, with 223 and 225 exchanged in the transcription (round 32, `key_corrections.tsv`)
- [x] print: the contributor's web searches found no edition; not repeated here
- [x] key-rebuild: not needed, the original key reads the cipher
- [x] retry: the clipped and slipped words were retried against the key and the gloss (see Transcription doubts); they stay holes

## Credits

Key: Mike German (Steps Ventures), transcription of the original key, CC BY 4.0. Transcription, decipherment, the seven encipherer slips (an eighth, R02, withdrawn in round 32 when 223 and 225 were found exchanged), reading and translation: minimumnz, with AI sessions (PR #1438); the despatch of 22 July 1689 (p540/) and the 223/225 exchange: Andrew Aymeloglu with Claude (PR #1640); contemporary decipherment: the Stockholm chancery. The despatch of 14 February 1690 (v103p17/): Andrew Aymeloglu with Claude, reviewed by Gemini and Codex (PR #1750).
