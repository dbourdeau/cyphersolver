# Louis XIII → Châtillon and Brézé, 30 June 1635, BnF Français 3758 — Louis XIII, 30 juin 1635

Status: read. 323 of 328 cipher words, with the letter printed by Aubery in 1660 beside the signs. First key and reading: George Lasry (10 October 2026), read in part. Print found and sign table completed: Andrew Sabo (issue #4402, 27 December 2026). Page: docs/louis1635.html.

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 3758 — Louis XIII, 30 juin 1635): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## The print of 1660 and the completed table (27 December 2026)

Antoine Aubery, *Mémoires pour l'histoire du cardinal duc de Richelieu*, vol. 1 (Paris 1660), pp. 494-496, prints the whole
letter in clear ([Gallica, views 506-508](https://gallica.bnf.fr/ark:/12148/bpt6k8727915k/f506.item)). Andrew Sabo (lessoteric), with
Claude, found it, wrote out every cipher passage of ff. 114r-117r and set it beside the print. Files in `sabo/`, CC BY 4.0:
[table](sabo/key_table.md), [signs with their text](sabo/passages.txt), [whole letter](sabo/reading.md), [English](sabo/translation.md).

- George Lasry's letter values are confirmed. About 20 to 30 signs for letters and about 45 word codes are new.
- The word codes run in alphabetical order from 58 upward (*comme* 58 ... *un* 218). This does not depend on the print.
- Count: 328 cipher words, 5 holes: *Vign[o]les*, *vo[z]*, *incommoditez* (probable), and two places with signs not read.
- 71 is *encore* and also *ennemi*, 100 is *les* and once *me*; perhaps a dot that cannot be seen.

Where the manuscript is better than the print:

- The print leaves the lieutenant general's name blank. The manuscript has V-I-G-N-L-E-S (24 96, crossed q, crossed o, l, 61, s): *Vignolles*. Richelieu's *Mémoires*, July 1635, name "Vignoles" and Rambures beside Chaulnes for the same army (contributor's reference; they give no rank).
- The print has "ennemy du Sieur de Rembure". The manuscript has 74 62, *et du*: *et du sieur de Rambures*.
- The end differs: the manuscript goes on with *et en eussent tiré encore d'advantage*.

Checked in the review: pp. 495-496 of the print and f. 115r of the manuscript were opened on Gallica. The blank, "ennemy du",
the seven signs of the name and 74 62 are as described, and the signs of f. 115r agree with the copy. The other leaves were not
compared. The clear dates of f. 117r (15 and 14, where the report has 20 and 17) agree with the print.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 10/10 pages transcribed; 6/6 cipher pages deciphered in part
- Ciphertext-only: No
- Sender: Louis XIII
- Recipient: Châtillon and Brézé
- Date: 30 June 1635
- Key: 53 mapped signs: 40 letter signs, 13 in nomenclature.
- Ciphertext: 967 elements, 722 identified (74.7%).
- Contents: Royal campaign instructions, the use of time and forces, cooperation with the Prince of Orange, and the need to cipher important dispatches.
- Method category (our classification): key recovered based on adjacent plaintext; extent: partial

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 3758 — Louis XIII, 30 juin 1635
Contents: Royal campaign instructions, the use of time and forces, cooperation with the Prince of Orange,
and the need to cipher important dispatches.
10/10 pages transcribed; 6/6 cipher pages deciphered in part
Ciphertext-only: No
Sender: Louis XIII
Recipient: Châtillon and Brézé
Year: 30 June 1635
Key: 53 mapped signs: 40 letter signs, 13 in nomenclature.
Ciphertext: 967 elements, 722 identified (74.7%).
Plaintext in another folio of the same volume: Actual historical plaintext copies appear in
blank/facing-page areas: PDF128 right lower and PDF129 left for f115r; PDF131 left (f116v) copies
selected f117r passages, including the Orange/route instructions and the warning about an intercepted
dispatch.

Excerpt and Translation
Excerpt
f117r
Quand vous m’escriprez quelque chose d’importance souvenez vous que ce soit en chiffre. Car sy la
despesche du xviiᵉ fust tombée entre les mains des Ennemis, ilz eussent appris [?] et en eussent
tiré ?duantage.
Translation
When you write something important to me, remember to put it in cipher. For if the dispatch of the
seventeenth had fallen into the enemies’ hands, they would have learned [?] and gained an [?] advantage
from it.
```

## Links

- No link in the report.

## Images

- `lasry_p104_2.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p103_1.png.

## Spot-check (13 Oct 2026)

- Batch B. Image checked: none (no Gallica link; fr. 3758 ark not resolvable offline, gallica.bnf.fr behind Cloudflare)
- Folio matches the report: unclear; cipher present: yes
- What we checked: his f117r crop: clear "quand vous mescriprez quelque chose dImportance souvenez vous que ce soit en chiffre" then 48(car) XX(y) 96(la) 61.. 54 du xvii(e) ... = "car sy la despesche du xviie" fits his codes at the start; rest not decodable from crop, many key values marked ?
- Verdict: **partly confirmed** (method key recovered based on adjacent plaintext, extent partial). The check is a sample, not a re-solution.
- Notes: 74.7% identified; key values heavily queried. Same volume as chatillon1635 (fr. 3758). Clear copies of some passages on facing pages.

## Notes and corrections

Fr. 3758 is also part of [targets/rohan1636](../rohan1636/NOTES.md).

## Verification 5, 23 Oct 2026

The plain-bar sweep scored `lasry_entry.md`, George Lasry's report entry (metadata, one excerpt and its
translation), which is not a reading of the document. His full decryption (BnF cipher research, 10 Oct 2026) is not in
the repository and is his to publish; the contemporary interlinear decipherment is on the Gallica images only. The
entry stays an **external pointer** to his decipherment, with a note saying so; not scored or reviewed here.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF (`lasry/report/42_francais-3758-louis-xiii-30-juin-1635.pdf`), extracted with
`research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the
full Readable text by folio). The page showed it at the top; since 27 December 2026 the whole letter from `sabo/` has its own section on the page too. Measured: whole text 0.908 (v10_relabel.measure),
deciphered passages 0.582. His status: 10/10 pages transcribed; 6/6 cipher pages deciphered in part. Outcome then: read in part. He translates the excerpt only
(`lasry/report/translation_excerpt.md`).

## Remaining gaps

- Two places with signs not read: before *vers* (f. 115v) and before *qu'outre* (f. 115r) - blocker: open-codes; the print has nothing there, so they may be nulls.
- *incommoditez* (f. 117r) - blocker: open-codes; two signs stand only here, and the print has other words.

## Transcription doubts

- 71 for *ennemi* (ff. 114r, 117r) - read: 71; checked: image, decode (by the contributor)

## Escalation

- [x] siblings: the volume belongs to Lasry's BnF survey; no sibling key on DECODE known (24 Oct 2026)
- [x] clear-pages: the clear copies in the volume were used by Lasry
- [x] known-keys: Lasry's key, completed in `sabo/key_table.md`
- [x] print: Aubery 1660, vol. 1, pp. 494-496 (found 27 Dec 2026; the note of 24 Oct 2026 that no edition was known was wrong)
- [x] key-rebuild: every sign but five has a value
- [x] retry: all passages written out again by the contributor
