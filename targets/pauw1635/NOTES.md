# Articles of the Franco-Dutch treaty in cipher, Paris, about January 1635 (Pauw and De Knuyt)

A French text of about 3,390 numbers, between other papers of Adriaan Pauw and Johan de Knuyt, the States General's ambassadors in Paris. Two copies: Nationaal Archief, NL-HaNA 1.01.02 inv. 4563 (register of secret letters), scans 0266 to 0271, transcribed here; and inv. 3907, scans 0359 (right) to 0361 (left).

**This text was not lost, and no first reading is claimed.**

- It stands in clear in inv. 3907 on the leaves around the cipher (scans 0358 right, 0359 left, 0361 right), and again in inv. 4563 just before it (scans 0264 to 0266 left).
- Nearly all of it is in print, almost word for word, in the treaty signed in Paris on 8 February 1635 (Du Mont, *Corps universel diplomatique*, VI, part 1): article I (the armies), article IX (peace and truce), and a secret article of the same day (the last paragraph).

This folder adds the key, a transcription and the match between the three.

## Date and sender

The cipher copy has no date and no signature. It lies next to a letter of Pauw and De Knuyt of 9 February 1635 (inv. 3907 scan 0357) and before the Prince of Orange's reply of 12 January 1635 (scan 0362) on the command of the armies and the watchword, both dealt with in the text. The States answered on 12 January a letter of the 5th. So it is probably the draft sent from Paris on 5 January 1635; this is our inference.

## System

23 letters (a b c d e f g h i k l m n o p q r s t u w x y), three consecutive numbers each, from 10 to 78: 10-12 = a, 13-15 = b, and so on. A stroke parts the words. Some numbers standing alone are whole Dutch words (85 *van*, 80 *te*), larger numbers and signs are names. No shift.

## Key

Read off a letter of Pauw and De Knuyt to the Prince of Orange, Paris, 10 December 1634, whose cipher postscript has the decipherment of the time between the lines: inv. 4563 scans 0164 to 0166 (also inv. 3907 scans 0210-0211). Names from other glossed letters in the register are in `key.tsv` with their scan.

## Test

Rule, measures and the two cipher copies were hashed locally before the scripts were run (`verification/hashes.txt`); there is no public registration. The key was taken from scans 0164-0165 (left). Known beforehand, and written in the protocol: the held-out glosses had been copied by the same agent, the clear French had been seen, and a few words of scan 0269 had been worked out by hand.

| comparison | true key | best of 200 shuffled keys | mean |
|---|---|---|---|
| held-out glosses, scans 0165 (right) - 0166: 267 letters | 0.940 | 0.300 | 0.177 |
| long text against the clear copy of inv. 3907: words found letter for letter | 588 of 706 (83.3%) | 33 | - |

The controls keep the blocks of three and shuffle the letters. The second figure is strict: a difference of spelling between cipher and clear copy (*avec* / *aueq*, *estre fait* / *faict*), a slip or a sign counts as a miss.

## Second copy of the glosses

After the test, another Claude agent copied the glossed lines again from the images; it states that it opened no earlier copy, key or note (`data/glosses_reader_L2.txt`). Compared with `scripts/compare_glosses.py`:

- Numbers and signs: 653 in each copy, no difference. The division into 135 glossed words is the same.
- Glosses: 5 of 135 differ in a letter. Four are one abbreviation written out differently (*voors.* / *voorss*). The fifth, scan 0165 right, is *uijtterste*: the image has two t, so the second copy is right and ours (*uijterste*) is wrong. The cipher itself has one t.
- Key: no value changes. On the second copy the true key gets 0.950 on the training part and 0.937 on the held-out part (0.940 above); the best of 200 shuffled keys gets 0.293 and 0.299.

The hashed gloss files are left as they were, with that error.

## Count

With the frozen key alone: 770 words, elided words counted apart. 21 have a slip of the cipher clerk (*recetoir* for *recevoir*, *oayx* for *payx*), and 23 are signs or number codes that the glossed page does not give (*ao* the States, 244 Germany, the numbers of troops). That leaves 726 of 770 (94.3%), so the profile says "read in part" for the decode. The clear copies settle the rest. The clerk wrote two short passages twice.

## What the comparison shows

- **"d.... mil hommes".** Both clear copies leave a blank after the d. The cipher has 19.tit: the letter d and the sign for thousand. The printed treaty has "dix mille".
- **The watchword.** The cipher text says that the King's chief commander shall write seven watchwords a week in a note for both armies. The printed article I has no such clause. The ambassadors' letter of 9 February 1635 says that the giving of the word was left out of the treaty.
- **The secret article.** The marginal note asks the ambassadors to accept the last paragraph on the King's word, or at most as a secret article. In print it is a secret article, outside the treaty.

## Transcription

Two Claude agents copied the numbers blind, without the key: the same on all 3,390 groups. A third copied the clear pages of inv. 3907 without seeing the cipher. The register's clear copy was only compared by eye. No person has checked any of this.

- 14 (scan 0266, "au mois de") - read: 14; checked: image, transcription; a cross above it; the clear copies have "Mars".
- 19 (scans 0266 and 0267, before tit) - read: 19; checked: image, decode, transcription; the letter d.
- tit (scan 0267 right, line 2) - read: tit, inked over; checked: image, transcription; perhaps struck out.
- 65 (scan 0267 left, line 18) - read: 65; checked: image, decode, transcription.
- 50 (scan 0268 right, line 12) - read: 50; checked: image, decode, transcription; the 0 is a blot.

## Prior art, 23 December 2026

- This repository, its issues and pull requests: nothing on inv. 3907 or 4563, Pauw or Knuyt. `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl` has no line for either number.
- DECODE, public search: no record for Pauw or Knuyt. Searches for 3907 and 4563 return only record numbers of other documents.
- Print: Du Mont VI/1, machine text of the archive.org scan `corpsuniverseldi06dumo`; the page images were not opened. Aitzema and Groen van Prinsterer were not opened.

## Remaining gaps

- Inv. 3907 was not collated number by number.
- The same key serves in other letters of the register: Pauw, 8 September 1634 (scans 0123-0126); January and February 1635 (scans 0258, 0262, 0272-0275). They were looked at in reduced images: every cipher group seen has its gloss. A letter of the States to the Prince, 19 June 1635 (scans 0355-0357), has its cipher in the margin beside the clear text, with several of the same word codes; it is not analysed here.
- The search for more cipher used machine transcriptions, which miss pages.

No image is copied here.
