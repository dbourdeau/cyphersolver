# Paris, BULAC, MS.PERS.110: the secret alphabet of the *Asrār-i Qāsimī*

Status: in progress (28 Dec 2026). The deciphering is done: read with known key, 762 of 787 enciphered words (96.8%). The key is written in the volume and small letters under the signs give most of the reading, so nothing was broken here. No page, ledger entry or DECODE edit has been made; these wait for Daniel Bourdeau's go-ahead. Not checked by a person who reads Persian.

- Scans: <https://archive.org/details/MS.PERS.110>. Page numbers "n7" are the archive.org image numbers; n162 = f. 82, n168 = f. 85.
- The book: *Asrār-i Qāsimī* (Secrets, for Qāsim), a Persian book on tricks, talismans and marvels by Ḥusayn b. ʿAlī Wāʿiẓ al-Kāshifī. Author on n5-n6, title on n7, date of composition AH 907 (1501-2) in words on n161. This agrees with the BULAC record.
- The copy: 86 leaves, nastaʿliq, 15 lines to the page. Its date is unclear: f. 81v has 125[0], f. 82 has 1[2]23 (1808), which BULAC thinks more likely; a seal has 1238 (1822).

## What is in cipher

Single words inside ordinary Persian: animals, parts of the body, plants, minerals, liquids. Verbs and most of the text are in clear.
On n7, lines 2-3, the author says that words which wisdom forbids stating openly are written "in a special pen" (بقلم خاصه) to keep outsiders away.
There are 787 enciphered words, 3,128 signs, on 128 pages from n7 to n160; 448 different words or senses.

## Earlier notices

- **It was deciphered in the 1520s.** The author's son ʿAlī (Ṣafī) rewrote the book in clear, shortened, for Durmish Khān; the work is the *Tuḥfa-yi khānī*. W. Ivanow, *Concise Descriptive Catalogue of the Persian Manuscripts in the Curzon Collection* (1926), no. 639, pp. 437-438, says the father's book was "transcribed in a secret script, called ʿilm-i-kashifi". Ivanow reports this of the work; it is not a note about the Paris copy.
- W. Ivanow, *Concise Descriptive Catalogue of the Persian Manuscripts in the Collection of the Asiatic Society of Bengal* (1924), no. 1525, p. 712: a copy "partly written in special magical script", some of it deciphered between the lines at the beginning.
- E. G. Browne's catalogue of Cambridge manuscripts, Q. 3 (9): "cabbalistic secret writing" to disguise words (`research/sweep_2026-11-15_arabic/part_C.md`).
- P. Lory, "Kashifi's *Asrār-i Qāsimī* and Timurid magic", *Iranian Studies* 36/4 (2003) 531-541, read in the HAL preprint: mentions "a graphic code, a sort of secret alphabet"; prints no key.
- Lithograph, Bombay 1885, Princeton copy, HathiTrust njp.32101046490411: prints the words in the same signs, without the small letters.
- **Not seen:** M. Subtelny's chapter in *Islamicate Occult Sciences in Theory and Practice* (Brill, 2020), which may give the alphabet; any printed text of the *Tuḥfa-yi khānī*; the Tehran copies; the "code-opener" copies sold on Persian sites. So we do not claim that this key is unpublished.
- DECODE: the harvest files kept in this repository name no such record. DECODE itself was not searched.

## The key (`key.tsv`)

One sign for each of the 28 Arabic letters; م has two forms. پ چ ژ گ are written as ب ج ز ک. Words are kept apart.
The alphabet is written out with its letters on n162 and again on n168. The two agree, but n162 leaves out ی and the sign for ه differs a little.
Many letters come in families told apart by dots or strokes: ب ت ث (circles under a bar), ج ح خ, س ش (strokes down or up), ط ظ, and ر د ذ ز (cross-bars).
27 of the 28 letters occur in the words; ظ does not.

### The same alphabet in BULAC MS.PERS.93

Paris, BULAC, MS.PERS.93 (archive.org item `MS.PERS.93`) has the alphabet twice more, as a bare table: n215 and the upper half of n250. Pointed out by a sibling session, compared sign by sign on 28 Dec 2026 (by eye, one model).
**It is the same alphabet: all the signs that can be seen agree in their basic shape.** On n215 ر seems to have two cross-bars and the first ه is blotted and written again; on n250 ی is mostly lost in the fold.
The tables differ from this volume in small things:

- ذ has two cross-bars and a dot; the key here gives it one. The text here has both forms: two cross-bars in 9 words, mostly without the dot (for example n30, n68, n84, n152). So these are ذ with a lost dot, not a wrong letter. One word (n76 ذهبی) has the dot and is now entered as ذ.
- ب has a dot above the bar; و is a tall upright with a foot, not a zigzag; خ and غ have the dot above.
- Only the open form of م is given.

No doubtful word is settled by it. Other texts in MS.PERS.93 are dated 1878, so it need not be older than this copy or independent of a common source. The second alphabet on n250, headed Syriac letters, is a different one. The recipe cipher in that volume is a separate target.

## How it was read, and the checks

Five model readers took the pages in shares. Each gave the letter of every sign by its shape, the small letter below it, and the word. `words.tsv` holds the result, `build.py` counts it.

| Check | Result |
|---|---|
| Signs that are not in the key | none among the enciphered words; 10 signs are unreadable or blotted |
| Key against the small letters, n7-n129 | 1,920 of 1,966 agree (97.7%) |
| Words that make sense | 762 of 787 (96.8%): 696 sure, 66 probable |
| Read words spelled exactly as they should be | 617 of 762 (81.0%); 195 of 3,073 letters differ |
| Second reading of six pages without seeing the first | 209 of 212 signs agree |
| 1885 lithograph: scans 24, 37 and 38 compared with n39-n41 and n64; scans 9, 27 and 58 looked at | agrees where compared; it repairs four faulty words (below) |

- The small letters usually copy the scribe's mistakes, so they are not independent of the signs. On n130-n161 they were not taken down separately (`=` in the table).
- The second reading was by the same model, so it does not replace a human check.
- **No plain-text copy was found.** The lithograph is a second witness of the cipher. It helps in clear only where it prints a word openly: "old wine" (شراب عتیق), enciphered on n41, stands there in ordinary letters.
- Notes in the margin give some of the words in clear, for example زبل بقر, خمر عتیق, دیک (خروس سفید), بورق ارمنی, شقایق النعمان, عقرب (گوگرد).

## Mistakes of the scribe

- Signs of one family are exchanged: س/ش, ر/د/ذ, ج/ح/خ, ض/ص.
- The د for ذ in this list is mostly a lost dot (see MS.PERS.93 above).
- ک for م, ل for ن, ی for ه and ث for س or ت also occur.
- Letters are left out, often at a line end; some are supplied in the margin with a mark like ۲.
- Four words repaired from the lithograph: n39 l. 14 شحم ک = fat of fish (سمک); n40 l. 11 کبی = of a dog (کلبی); n64 l. 2 ادام حو = sweet almond (بادام حلو); n64 ll. 10-11 کبود = liver (کبد).

## Cover names

Under the cipher some words are the usual cover names: مشتری (Jupiter) for tin, زحل (Saturn) for lead, عقرب (scorpion) for sulphur. Only the last is explained on the page (n143, margin). علم with "yellow" is perhaps orpiment.

## Not this cipher, and not counted

- Talisman figures, nets, circled signs and strings of strokes, among them n7, n9-n12, n20, n22-n27, n45, n47, n48, n50, n51, n68-n70, n101.
- The "pen of David" on n17-n18, another alphabet, used for three names: شمعون, زیتون, سیمون.
- Sample alphabets on n163-n168, headed Hebrew, *rayḥānī*, Davidic, Syriac, Greek, Coptic or Nabataean, of the angels, Chaldean and others. Not transcribed.

Some recipes name poisons or drugs. Only the single words are recorded here, not the instructions.

## Files

`key.tsv` the key; `words.tsv` every word with place, signs, small letters, reading, grade (H sure, M probable, L doubtful, X not read) and remark; `transcription.txt` and `decryption.txt` written by `python build.py --write`. Rows marked `correction` or `added` are not counted as words.

## Remaining gaps

- 5 words not read (n64 l. 12, n84 l. 4, n93 l. 2, n112 l. 14, n159 l. 14) - read: the letters; checked: key, small letters, context; blocked: too short or garbled by the scribe
- 20 doubtful words (grade L in `words.tsv`) - read: a likely word; checked: key, small letters, margin; blocked: workable, most could be settled in the lithograph or another copy
- two lines above the opening (n1) and two in the margin of n64 - read: letters only, no words forwards or backwards; both have a run ب ر ر; checked: key; blocked: no key material, they look like formulas added by a reader
- a marginal note on n160 says a leaf was missing in the book copied, so the text there has a gap; blocked: needs another copy

## Escalation

- siblings: Bombay lithograph compared for n39-n41 and n64 only
- clear pages: margin notes used
- known keys: the key in the volume, n162 and n168
- print: Lory 2003 and Ivanow 1924 and 1926 read; Subtelny 2020 not seen
- key rebuild: not needed
- retry: doubtful words looked at again on n39-n41, n45 and n64
