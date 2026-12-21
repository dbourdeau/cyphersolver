# Barberini to Nuncio Ceva, Rome, 1633: 22 later cipher letters of Francia 346

Archivio Apostolico Vaticano, Segreteria di Stato, Francia 346. DECODE records R5626, R5635, R5636, R5637, R5640, R5642, R5643 and R5645 to R5659: 22 records, 35 cipher pages.

Status: in progress. This folder is a contribution from outside (prabal-rje), sent as a pull request. The maintainer sets the status, the class and the reading review.

## What the documents are

- Letters of 1633 from Rome to Francesco Adriano Ceva, extraordinary nuncio in France. Their clear endorsements name Cardinal Barberini.
- They belong to the same dossier as `targets/ceva1632` (DECODE R74 to R84), and to catalogue entry 880 (DECODE R5625 to R5686).
- Of entry 880, this folder covers 22 records. R5625 is a letter in clear. The 17 records R5667, R5668 and R5672 to R5686 use other signs and stay open.
- Our repository also has pages for the other 22 records of the entry. They are not in this pull request (`README.md`, "The other records in our repository").

## The system

It is the cipher of `targets/ceva1632`.

- A lone 6 is a word space. The ten pairs 2x are nulls.
- Two-digit codes stand for letters and syllables.
- Three-digit codes stand for words and names.

`key-and-key-free-read/key.tsv` gives every code, its value on the pages, its grade, the source of the value and a ledger mark.

## The key

| Source | What it gives |
| --- | --- |
| The published key: George Lasry, Beáta Megyesi and Nils Kopal (2020); DECODE key note of 24 October 2020 | 61 pair codes: 40 letter codes for 19 letters, and 21 syllable codes |
| This ledger, `targets/ceva1632/cipher.py` | the form (6 and 2x); 23 three-digit values, of which the first pass kept 22 |
| This ledger, `targets/ceva1632/NOTES.md`, re-read of 22 to 23 October 2026 | 5 more three-digit values (541, 171, 473, 497, 491); 104 is Olandesi, not Svedesi; pair 88 is del, not quel; pair 33 is gli |
| This ledger, the readings of R75 and R84 (`R75-R84_reread_log.md` and the two reading files) | 19 values read off the decipherments of 1632 and not adopted; the second pass shows them as conjectures |
| Our own | no value of the decode |

- **The 28 values.** The first pass used 28 three-digit values from this ledger: 22 from `cipher.py`, and 6 from the re-read (the 5 new values and 104). The column "ledger mark" of `key.tsv` marks each one `one of the 28`.
- **The check of 14 November 2026.** Each of the 28 values, and pairs 88 and 33, equals the value in the ledger file that its source cell names. The one exception is 129: `cipher.py` keeps regno, the re-read log drops it, and the graded pages leave it open. The ledger's `targets/ceva1632/` files did not change after 13 November.
- **The second pass** grades each value: 14 certain, 7 probable, 25 conjecture. `README.md`, "The grades of the code values", gives the test.
- The ledger's `R75-R84_reread_log.md` drops 129 (regno) in favour of 171. `cipher.py` keeps 129. The first pass used it; the graded pages leave it open.
- The published key gives no three-digit code a value.

## The transcription

- A machine transcription of the DECODE images. Each page had three model passes: a draft, a source check and a reconciliation.
- No person verified it against the images.
- It holds 35 cipher pages, 539 rows and 28,643 read digits, with marks for doubtful digits and gaps.
- `TRANSCRIPTION.md` gives its known challenges and its counts for each record, and says where the rows are.

## What came first

The order of events is part of the result. `key-and-key-free-read/README.md` gives it in full.

1. A key found from the ciphertext alone, on 13 records, fixed at 01:27 on 12 November 2026 (UTC−3). The 13 records are R74 to R78 and earlier transcriptions of 8 records here: R5626, R5635, R5636, R5637, R5640, R5643, R5647 and R5648.
2. The published key, first opened from 01:40 to 02:00 the same day, to compare my fixed key with it. The comparison is in `francia-346-leaves/check.md` in our repository. I changed no value of my key after it: code 07 still reads l, where the published key has h.
3. A read of the 22 records with that unchanged key and no new fit, fixed at 17:00 the same day.
4. The published key applied to the 22 records, at about 17:05. The grade and the full decode came after it.

## The frozen key-free read

This is the part found without the published key. `check.md` grades it against the published key.

- Of the true letters that it shows, 98.8% are right (6,930 of 7,017). All 87 wrong letters are code 07: the key gives h, the key-free key gives l.
- But only 62.0% of its graded shown tokens are letter codes (7,017 of 11,324). The rest are syllables, nulls or false pairs of its cut.
- On the 8 records inside the key's fit: 99.0% right (3,091 of 3,122). On the 14 records outside it: 98.6% right (3,839 of 3,895).
- Its cut has no three-digit codes. So it reads none of the words and names.
- `key-and-key-free-read/` holds its key (`key-free-key.tsv`), its declaration (`DECLARE.md`) and the read (`READ-digit.md`). The two frozen files are edited copies; their note lists the kinds of edit. No number, rule or decoded row changed.
- The times rest on our own record. We add no hash tables to our files.

## The decode with the published key

- 10,919 code tokens. In the first pass, 10,081 had a value (92.3%). The graded pages give 515 three-digit tokens a value (142 certain, 131 probable, 242 conjecture) and leave 639 open. So 10,245 code tokens (93.8%) show a value. (`README.md`, "The numbers".)
- Each record page (`r5626.md` to `r5659.md`) gives a summary, a reading in Italian, an English translation, the names and the decode row by row.
- The readings are partial. Most sentences hold one or more holes. By the README read bar, we mark each document "decoded, not read" in `profile.json`. A reader's review can change this.
- Some ledger values do not fit these letters. For example, code 470 ("hor") stands where no "hor" can stand. Each record page lists such places.

## Earlier readers

- **Decipherment leaves of the time:** R5626 (f. 155r), R5637 (f. 212v) and R5646 (f. 269r). Brice Dudout's notes of 29 October 2026 (`research/dudout_2026-10-29/`) add R5655 (f. 324).
- `check.md`, section 7, aligns the decode with the three leaves: 58.0%, 71.1% and 78.7% of the shorter text align with equal letters. The leaves of other records give 31.7% to 48.9%.
- **DECODE:** on 12 November 2026, the public record pages of R5625 to R5659 give the status "N/A" and the cipher type "Unknown". They mark the ciphertext as private. The word "Decryption" appears on each page. Its documents need a login, and we did not open them.
- **This ledger:** entry 880 lists R5625 to R5686 as "N/A", with no decipherment filed. The notes of 29 October 2026 decode R5630, which is not in this set.
- **Print:** `README.md` names one study and no edition of these letters.
- **Clear drafts:** A. Leman (1920) used the Barberini library's minutes of Francesco Barberini's cipher despatches to Ceva. We did not check which letters those minutes hold. So clear drafts of some of these letters may have been in use in print since 1920.

## Reports in issue 501 that this folder does not apply

- **bdudout, comment of 13 November 2026:** four code values from the decipherment of the time on f. 155 of R5626, which that user reports as not in this ledger: 951 = Madrid, 749 = Commissarii, 444 = come (probable) and 901 = Legatione (probable). In the same place, that user reads pair 25 as a null.
- **bdudout, comments of 13 and 14 November 2026:** a second transcription and decode of R5640 (f. 237v), for comparison only. That user claims no reading from it.
- The maintainer's comments of 14 November record these values on catalogue 880 as that user's report.
- This folder does not use these values or that second reading. We make no claim on them, and we did not check them.

## Proposals in issue #1650 (9 Dec 2026, Jason Alan Merchant) - recorded, not adopted

Jason Alan Merchant (@jasonm-ai) offered a partial reading of R5640 (f. 237v, Barberini to Ceva, April 1633) and
values for open nomenclator codes, graded by his own evidence. Stronger: 99 nel, 494 quando, 457 haver, 718 lettera,
898 lettere, 448 esser, 330 Sig.r, 130 Pinerolo. Weaker: 458 havendo, 480 onde, 878 heretici, 943 ministri. He
reports that within each prefix the 4xx values run alphabetically (permutation p about 5e-5), and that a lone 2
before 6 behaves as a null.

Checked here (maintainer review, round 32), from the issue text only: his line-by-line decryption and full note are
GitHub attachments, which this session cannot fetch, so the per-token evidence was not seen.
- The values fit their contexts as quoted, but none is confirmed by a contemporary decipherment. As he says himself,
  each needs R5626 f. 155, R5630 or R5655 to confirm. They are not entered in any key file here, and the counts
  above do not change.
- 458 havendo next to 457 haver runs against strict alphabetical order (havendo < haver). Either the order is
  approximate or one of the two values is wrong.
- 26 as a null: `targets/ceva1632/cipher.py` puts every 2x pair, 26 included, in NULLS, while 6 is the word separator.
  He is right that the two rules conflict for 26. Not resolved here.
- R5640 stays as it is in the Remaining gaps below; the proposals are a lead for the open-codes gap.

Cross-check by Brice Dudout (@bdudout), issue #1650 comment of 10 Dec 2026 (round 33), recorded from the comment,
not re-run here. On his own transcription of R5640 f. 237v (frozen before these values were known; the "99" line
re-checked on the image), decoded with Lasry's key as in `ceva1632/cipher.py` (2x pairs as nulls, 6 as separator), he
forced each value at every token boundary where it can sit and compared parse costs:
- Fit in every viable context, no conflict with his nomenclator: 99 nel (1 place, "che non si tronchi nel bel
  principio"), 494 quando (2; "se" also fits, but quando sits between 493 questa and 495 quanto), 898 lettere (1),
  130 Pinerolo (1), 330 Sig.r (1; his earlier parse read 33 = gli there, without sense), 458 havendo (2, both before
  "io"), 480 onde (1).
- Doubtful or not testable: 457 haver (an infinitive does not fit one of its two places; the other leaves a residue),
  718 lettera (the preceding residue stays unread), 878 heretici and 943 ministri (each needs an extra null), 448 esser
  (no viable place in R5640).
- With the seven fitting values counted as probable, his share of R5640 read rises from 86.3% to about 90.3% (205/227),
  under 95%. None is confirmed by a contemporary decipherment, so nothing changes in the key files or counts here.
- His transcription of R5640 is not in this repository; it would let the cross-check be re-run. (A transcription of R5640 by him, posted in issue #501 on 14 Nov 2026, is in `research/dudout_2026-10-29/R5640_f237v_digits.txt`; whether it is the frozen one he used was not checked.)

## Issue #1650, round 34 (10 Dec 2026): Jason Alan Merchant's files and his check against the 1633 decipherments

His files are now in a gist: jasonm-ai/6c93e7522cd52beba7e2b4f5de5061a1, revision 6d2b7c6 of 10 Dec 2026, read here.
It holds `1-note.md`, `2-R5640-reading.md` (a graded reading in Italian and English with a value table),
`3-R5640-line-by-line.txt`, `4-joyeuse-f539-corrections.md` (applied in `targets/joyeuse`) and
`5-clerk-decipherment-check.md`. His R5640 reading is built on Brice Dudout's digits, and he did not compare them with
the image. He says he worked with AI assistants (Claude, with leads from Gemini).

**The check against the decipherments of the time (his comment of 10 Dec, 19:00, file 5).** DECODE gave him access to
the images. He transcribed the clerk's decipherment on R5626 f. 155r, R5646 f. 269r and R5655 f. 324r, and he aligned
each code with the word the clerk has at that place. He reproduces no image.
- Confirmed by the clerk, as he reports it: 130 Pinerolo (R5646 "ancorché Pinerolo restasse al Re di Francia"; R5655
  "il pensiero di Pinerolo"), 445 così (R5655 "il maneggio di così sant'opera"; R5646 "col sussidio così grosso"), 898
  lettere, 330 Sig.r, 943 ministri, 444 come, 440 ancorché, 489 qualche, 450 far, 347 Spagna, 348 Spagnoli, 403 Venetia,
  404 Veneti, 749 Commissarij, 901 Legatione, 951 Madrid, 101 officij and 710 confini. He also reports that the ledger's
  451, 481, 491, 493, 495, 110, 153 and 930 hold.
- New codes: 484 poiché (confirmed); 719 Nuntio and 933 S.M.tà [Christianissima] (strong); 113 perciò and 475 massime
  (likely).
- Not supported: 844 Gostavo (the clerk has "di q[…] Sig.ri" there); 931 Mons.r (the R5655 place reads "di una buona
  pace"). 317 stays open (blotted in the decipherment).
- 445: the 1632 reading "tanto" (`key.tsv`, from the R75/R84 readings of `targets/ceva1632`) is contradicted twice. That
  ceva1632 reading needs a re-check (lead, not done here).
  Answer to his question "where did you get *così* for 445?" (issue #1650, 11 Dec 2026): from him, not from us. *Così* is his own reported
  value (round 34 comment, three places: R5655 "così sant'opera", R5646 "così grosso", R5633 "se così giudicassero"; his file 6); no one here derived
  it. `key.tsv` row 445 says *tanto*, from `targets/ceva1632` R75 f. 82r (listed in `R75_reading.md` among the words carried by f. 82r alone,
  `e<445> sotopo`), where the figures are a code, not a clerk word. A clerk's *tanto* there against three 1633 *così* means a misplaced word
  in R75 or two values for one code. Not settled: 445 stays *tanto* in `key.tsv`, *così* is a lead, and R75 f. 82r on DECODE needs a re-look (not openable here).

**What was checked here.** The decipherment leaves need a DECODE login, so the clerk's text itself was not seen, and
his transcription of it is not verified. What could be checked was checked. In this folder's machine transcription
the codes stand where his quoted clerk words fall:
- R5646 f. 268r C10 `[910]busidio [445]groso` and C19 `[440][130]`.
- R5655 f. 323r C12 `noi[113]`, C13 `negio di[445] santopera`, C14 `[475]co nuoui acident`, C19-C20 `[450] [489]` before
  "cosa", `di [317]ho riconosciuto`, and C21 `di[347]` and `pensiero di [130]`.
- In Dudout's R5626 digits (`research/dudout_2026-10-29/R5626_f154r_digits.txt`), L02 has 451, 719, 933 and 484 in
  the order of the clerk's "fatta per il Nuncio da S.M.tà ... che poiché gli Spag.li".
- The ceva1632 cipher's three-digit codes run in alphabetical order (his structural point), and the new values sit
  in that order: 484 poiché between 481 però and 489 qualche; 475 massime next to 473 mentre (both m, the order holds by first letter only); 113 perciò in the 1xx p-r
  run.

**Status of the values.** They rest on a contemporary decipherment, as one contributor reports it, with the positions
checked here. They are recorded as probable leads. They are not entered in `key.tsv` and do not change the counts of
this folder. Adopting them means re-grading `key.tsv` and re-decoding the 22 record pages: a workable next step. For
R5640 (no decipherment survives), four of his proposed values now have outside support (130, 898, 330, 943). 99, 494,
457, 458, 480, 718, 878 and 448 still have none. On Dudout's count R5640 stays under 95%.

His gist also proposes 757 Casale, 953 Mantova and 175 Regina from three letters with no decipherment (context and
order only). They are recorded, not checked.

## Issue #1650, round 35 (10 Dec 2026): three more 1633 decipherments, and the final R5640 edition

From issue #1650 by jasonm-ai (Jason Alan Merchant), comment of 10 Dec 2026, 20:36 UTC, and his gist
jasonm-ai/6c93e7522cd52beba7e2b4f5de5061a1, revision c365c8e (10 Dec 2026, 20:37 UTC), new files
`6-clerk-decipherment-check-2.md` and `7-R5640-final-edition.md`. Copies of his gist's files on Francia 346 (1, 2, 3, 5,
6, 7) are now in `merchant_1650/`, unchanged. As before, the clerk's words are his own transcription of DECODE leaves
that we cannot open, so they are recorded as his report.

**The clerk's decipherments of R5629 f. 173r, R5633 ff. 189r-v and R5637 f. 212v (file 6).** On 173r and 189r-v the
clerk wrote the words between the cipher rows. He reports:
- 931 = Mons.r Bichi, four times in R5633 ("a M.r Bichi e comune", "a V.S. et a M.r Bichi", "né M.r Bichi con alcuno",
  "nella cifra a M.r Bichi"). This settles the round-34 "not supported" note on 931 (he had tried "Mons.r" alone).
- 718 = cifra, not lettera, twice in R5633 ("La cifra che io scrivo", "nella cifra a M.r Bichi").
- Confirmed: 457 haver (x3, R5629), 448 esser, 494 quando, 577 Cardinale (x2, R5637), 580 Card. Antonio, 998 nella,
  445 così (a third time), and again 440, 330, 450, 489, 474, 777 Crequi, 938 Monsieur.
- New, likely: 581 Card. Richelieu (twice), 109 Pontificato, 879 Imperatore (once).
- 317, 145 and 937 do not occur in these leaves and stay open.

**Checked here.** These three records are not in this folder; prabal-rje's machine transcription and decode of them
are in https://github.com/prabal-rje/branicki-1757/tree/main/francia-346-full (commit b647718, read 10 Dec 2026). In
those decodes each code stands where the clerk word he quotes falls:
- R5633 f. 189r C01 `[322][718] cheio scriuoa [931]e comunea` ("La cifra che io scrivo a M.r Bichi e comune");
  C14 `nz[931]alcuno`; f. 189v C06 `{~v.s.}eta [931]`, C11 `[931]con alcuno`, C17 `[998 ?nella]il[718] a[931]`;
  f. 189r C17 `dopodieci anidi [109][494] niuno piusi ricord`; and `al [330][581 ?cardinale richelieu] se[445]`.
- R5629 f. 173r C07 `[448]in gratia sua`; C03 `no[457] adato`; C18 and C22 `[457]ebe` (haverebbe); C06 `in personadel
  [580][457]`.
- R5637 f. 213r C02 `l ambasciaria [821][879]` and `de [330][577]`.
So the positions fit. The words themselves rest on his reading of leaves we have not seen.

**The final R5640 edition (file 7).** It is built on Brice Dudout's digits
(`research/dudout_2026-10-29/R5640_f237v_digits.txt`), with his value grades. He reports an image check (DECODE
IMG_R5640_I30863_P2): the last digit of Dudout's L19 is 0, not 6 (`...784 60`, not `...784 66`), which gives "di
Benavides" without emendation; "rottura", "proposito" and "una" are one-digit slips of the scribe; "noto" and "manca"
each sit on an ink-blotted digit, the second not recorded by Dudout. Not checked here (no access to the image). Dudout's
file is left as he posted it; the L19 reading is recorded here as Jason Alan Merchant's correction. On his own marks
the Italian of file 7 has 235 words: 179 from Lasry's key or values already firm here, 33 from values he tags as
confirmed by the clerk or the repository, 13 weak, strong, emended or blotted, and 10 holes or supplied words. That is
212 read of 235 total cipher words, 90.2%, if every value he tags as confirmed is accepted, and 76% without them. R5640
stays under 95%. 145, 317 and 937 stay open.

**Status of the values.** As in round 34: recorded as probable leads from one contributor's reading of the
decipherments, with positions checked here. `key.tsv` and the counts of this folder are not changed. Of the R5640 values the
round-34 list of R5640 values with no outside support loses 718 (now cifra, his report) and
457, 448 and 494 (now confirmed in R5629/R5633, his report). 99, 458, 480 and 878 still have none. Adopting the values
means re-grading `key.tsv` and re-decoding the 22 record pages: still the workable next step.

## Issue #1650 closed (17 Dec 2026): 445, R5635 and R5636, and the key file

**445.** Both readings are now in `key-and-key-free-read/key.tsv` (row 445) and in `targets/ceva1632/NOTES.md`: *tanto* on R75 f. 82r (1632), which Jason Alan Merchant checked on DECODE on 13 Dec 2026 ("alla quale è tanto sottoposto"), and *così* over 445 in the 1633 interlinear decipherments R5655 f. 324r, R5646 f. 269r and R5633 f. 189r (his report). His reading is that 445 = *così* and the 1632 copy paraphrases. Not settled here; the record pages keep *tanto*.

**R5635 (f. 205r, Rome 12 Mar 1633) and R5636 (ff. 211r-v, Rome 2 Apr 1633): his decodes.** Gist jasonm-ai/c1c4837c5f94811b0182d4539554b1a2, revision d61c813 (`R5635_f205r_digits.txt`, `R5636_ff211r-v_digits.txt`, `ceva1633_converged_key.tsv`, `edition_R5635_R5636.md`), read 17 Dec 2026, not copied here. Neither letter has a clerk decipherment. His digits are a re-read by eye of the DECODE images (R5635 19 of 20 rows, R5636 all 40 rows), with Claude; his key is Lasry 2020 plus 1633 values of mixed grades. **Decoded, not read**: he says so himself, and many of the values are "plausible", not confirmed. Each decode beats ten shuffled-key controls on his own scorer (R5635 -2499.7 against a best control of -2654.4; R5636 -5128.2 against -5442.2); not re-run here.

Compared here with prabal-rje's transcription in `transcription/` (row by row, digits only; his marks `[d?]` and `[a|b?]` taken at their first reading, unresolved runs left out):
- R5635: 20 rows, 19 differ. In 9 of them prabal-rje's copy has unresolved runs (C06, C10-C13 and C20 are mostly unresolved) that the new copy fills. On the 11 rows without unresolved runs, 762 of his 791 digits align (96.3 %); the commonest differences are a 1 in prabal-rje's copy where he reads 5 (9 times) and a 5 he adds (4).
- R5636: 40 rows, 32 differ (he counts 28; the difference is in how rows with only marks are counted), 7 of them with unresolved runs in prabal-rje's copy. On the 33 rows without them, 2,518 of his 2,550 digits align (98.7 %); the commonest differences are dropped 5s, 1 against 5, and dropped or doubled 6s. This fits his account (the long-s-shaped 5 of this hand read as 1 or dropped).
- Neither copy was checked against the images here. The machine copy in `transcription/` is left as it is.

His open codes (547 audienza?, 858 gennaro?, 300, 134, 583, 713, 845, 538, 197) are recorded as his proposals. His point that 197 cannot be *religione cattolica* in R5636 f. 211v C11-12 (*plenipotentiari dell'<197>basciata*) is noted; 197 stays a conjecture.

**`key.tsv` re-graded (17 Dec 2026).** Every value he proposed in this issue (rounds 32 to 35) now has a row, marked `issue #1650 lead` in the last column: the clerk-reported values (rounds 34 and 35) as *probable lead, not read*; the values from context and code order only (99 nel, 458 havendo, 480 onde, 878 heretici, 757 Casale, 953 Mantova, 175 Regina) as *conjecture lead, not read*; 844 with his note against *Gostavo*. Codes the pages do not use have `-` in the page columns. No value on the pages, no page and no count changed: adopting the leads still means re-decoding the 22 record pages.

## Remaining gaps

- 639 three-digit tokens have no value after the second pass (803 after the first) - blocker: no-key-material; the published key and the ledger give no value for these codes.
- Four pages in three records do not read: R5642 f. 246r, R5656 f. 337r and R5657 ff. 342r–v - blocker: not-attempted; on these pages 8 is rare and 6 is common, so the transcription may read some 8s as 6. A declared correction of misread digits failed its own check on a page that reads. This folder keeps the first transcription. Our repository decodes a second machine reading of these pages (`francia-346-full/rereads.md`). No person read the images.
- R5643, R5658 and R5659: most cipher rows hold no read digit - blocker: not-attempted in this folder; the same second machine reading covers these pages.
- Ledger values that do not fit these letters, such as 470 - blocker: open-codes.
- The 1633 clerk values reported by Jason Alan Merchant (rounds 34 and 35) are in `key.tsv` as leads (17 Dec 2026), not used by the pages - blocker: workable; check the clerk leaves on DECODE, then re-decode the 22 record pages with the values that hold.
- His decodes of R5635 and R5636 (gist c1c4837, rev d61c813): decoded, not read - blocker: workable; an image check of his digit copies and confirmation of the plausible values.
- The 17 records in other signs (R5667, R5668, R5672 to R5686) - blocker: not-attempted; a test before the key found another system.
- Prabal Gupta's report of 12 Dec 2026 on R5667 and R5672-R5686 (issue #2102; recorded in catalogue 880 as a report, extent not counted) - blocker: workable; issue closed under the four-day rule on 20 Dec 2026 with these items still owed by him: (1) for each record, how many cipher words (or letters) read as Italian over all of them; (2) the key-fitting code or log for R5673, R5676 p. 2 and R5678 p. 1, and the file that applies the frozen key, with the key table and the rule for alternates; (3) whether any key value was chosen after he saw the clear Italian around the cipher (ciphertext-only or adjacent plaintext). The method label stays open until his preprint and solver are public. The DECODE misbinding (the decipherment of R5678 p. 1 bound into R5677 p. 3) is queued as a DECODE correction; nothing of his goes to DECODE.

## Escalation

- [x] siblings: the 13 records of the key-free fit (R74 to R78 and 8 records here); `targets/ceva1632` for the published key and the ledger's values
- [x] clear-pages: the decipherment leaves of R5626, R5637 and R5646, as a check only (`check.md`, section 7); not used for any value
- [x] known-keys: the published key of Lasry, Megyesi and Kopal (2020), with the ledger's values
- [ ] print: not searched for this pull request; the minutes that Leman (1920) used are not checked
- [x] key-rebuild: a key from the ciphertext alone, before the published key (`key-and-key-free-read/`)
- [ ] retry: no person checked the transcription; a second machine reading of ten pages is in our repository, not in this folder

## Files

| File | What it holds |
| --- | --- |
| `NOTES.md` | these notes |
| `profile.json` | the profile |
| `README.md` | the summary of the decode, the numbers, the grades, the table of records and the marks of the decode |
| `check.md` | the grade of the frozen read against the published key, and the checks of 13 November |
| `r5626.md` to `r5659.md` | one page for each of the 22 records |
| `key-and-key-free-read/` | `key.tsv` (the key of the decode), `key-free-key.tsv`, `DECLARE.md` and `READ-digit.md` (the frozen key-free read), and a note |
| `TRANSCRIPTION.md` | the transcription: what it is, its known challenges, its counts, and where the rows are |
| `transcription/` | the digit rows: one file for each of the 35 cipher pages |

`README.md`, `check.md`, the 22 record pages and the files of `key-and-key-free-read/` come from our repository, https://github.com/prabal-rje/branicki-1757/tree/main/francia-346-full. These changes adapt them to this folder or correct them:

- **A correction kept from our draft:** `r5653.md`, English translation, C01–C07: "I have seen" became "I have [?seen]", to keep the doubt of the Italian "Ho [?visto]". Its summary now says "Rome has [?seen]".
- **The same correction in `r5648.md`:** English translation, f. 279v, C14–C17: "I have seen" became "I have [?seen]", for the Italian "Ho [?veduto]".
- **A new correction:** `key-and-key-free-read/README.md` called the key-free column "the last column". It now names the column.
- **`check.md`, the credit line:** "records R5626 to R5659 of this folder" became "records R5626 to R5659", because this folder holds 22 of them.
- **Links:** paths to files outside this folder now link to our repository.
- **`README.md`** keeps only the 22 records of this folder. It drops the sections on the records added on 13 November, and one short section points to them in our repository. Its credits and its list of files name this folder.
- **`key-and-key-free-read/`:** `key.tsv` gains the column "ledger mark". `key-free-key.tsv` is our public `francia-346-leaves/key.tsv` with one credit line added.

The scripts of the read, the grade and the decode are not in this folder.

## Credits

- **DECODE**, the database of historical ciphers of the DECRYPT project: records R5626, R5635 to R5637, R5640, R5642, R5643 and R5645 to R5659. https://de-crypt.org/decrypt-web/RecordsList
- **The archive:** Archivio Apostolico Vaticano, Segreteria di Stato, Francia 346.
- **The key:** George Lasry, Beáta Megyesi and Nils Kopal, "Deciphering papal ciphers from the 16th to the 18th Century", *Cryptologia* 45(6), 2021 (online 2020), doi:10.1080/01611194.2020.1755915.
- **The ledger's values:** `targets/ceva1632`.
- **The decipherment leaves:** Brice Dudout's notes of 29 October 2026.
- **The transcription, the key-free read, the decode and the readings:** prabal-rje.

DECODE's images are for research use only. They may not be redistributed or published without permission from the archive. This folder holds no image.
