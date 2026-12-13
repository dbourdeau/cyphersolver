# M. de Villeroy → M. de La Verrière, 19 July; year not written, BnF Dupuy 61 — Villeroy, f258r

Status: no write-up of our own (result by George Lasry, presented on docs/villeroy258.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Dupuy 61 — Villeroy, f258r): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 2/2 pages transcribed; Deciphered
- Ciphertext-only: No
- Sender: M. de Villeroy
- Recipient: M. de La Verrière
- Date: 19 July; year not written
- Key: 127 codes, 98 homophones, 29 in nomenclature; unmarked numbers ≥ 121 are nulls
- Ciphertext: 1164 elements, 1147 identified (98.5%)
- Contents: Villeroy presses for the Rome mission to leave without delay, warns of Spanish forces and unrest in Paris, and discusses Mayenne and a possible truce.
- Method category (our classification): key recovered based on adjacent plaintext; extent: complete

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Dupuy 61 — Villeroy, f258r
Contents: Villeroy presses for the Rome mission to leave without delay, warns of Spanish forces and unrest
in Paris, and discusses Mayenne and a possible truce.
2/2 pages transcribed; Deciphered
Ciphertext-only: No
Sender: M. de Villeroy
Recipient: M. de La Verrière
Year: 19 July; year not written
Key: 127 codes, 98 homophones, 29 in nomenclature; unmarked numbers ≥ 121 are nulls
Ciphertext: 1164 elements, 1147 identified (98.5%)
Interlinear plaintext: Numerical letter only: Historical interlinear decipherment on
f258r,colourPDF527/Gallica525.
Key elsewhere: Volume unknown: original key image in the local Nevers archive. Matches 82 entries
used in the numerical letter on f258r.
Gallica f258r

Excerpt and Translation
Excerpt
f258r
Monsieur, je ne sçay ce que vous pensez faire d’attendre si long temps à faire partir ceux qu[i]
doivent aller à Rome. On s’abuze si on pense de pouvoir faire autrement, et ces longueurs
prejudicient infiniment, et semble par là qu’on ne desire qu’on effectue […]
Translation
Sir, I do not know what you think you will achieve by waiting so long to send off those who must go to Rome. It
is a mistake to think that things can be done otherwise; these delays cause immense harm, and make it
appear that there is no desire to carry out […]
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b103164206/f525.item>

## Images

- Further images in the report, not copied here: p053_1.png, p054_2.png.

## Spot-check (13 Oct 2026)

- Batch A. Image checked: https://gallica.bnf.fr/ark:/12148/btv1b103164206/f525.item
- Folio matches the report: yes; cipher present: yes
- What we checked: f258r all-numeric letter "A Monsieur de la Verriere" with contemporary interlinear decipherment: "Monsieur je ne scay ce que vous pensez faire d'attendre si long temps a faire partir (corrected 12 Dec 2026, issue #1939: an abbreviated word stands before d'attendre in the interlinear; the figures 60 90 50 107 77 44 94 give "faire d'atten-") ceux qui doivent aller a Rome. On s abuze si on pense de pouvoir faire autrement ... longueurs prejudicient infiniment" = his excerpt; numbers not re-decoded by me from his key
- Verdict: **confirmed** (method key recovered based on adjacent plaintext, extent complete). The check is a sample, not a re-solution.
- Notes: Foot note "Du chiffre de Monsieur de La Verriere"; docket "Depesche de M. de Villeroy a M. de Verriere". Reading essentially exists interlinearly (could be counted as read from existing decipherment).

## Verification 12 Dec 2026 (ajbeling, issue #1939)

AI agents compared the heading and the first two lines of figures on f. 258r (106 figures) with the Gallica image (f525) and the key picture; no person checked the images. Recorded:

- The key picture in Lasry's report is a period manuscript key sheet (red Bibliotheque nationale stamp; alphabet with homophones, lists of names, towns and provinces, "Nulles 121 ... et tous les autres nombres au dessus", doubled letters marked with breves), not a table drawn up by Lasry; our image credit is changed accordingly (the report's own caption is his and stays). Where the sheet comes from is not settled (his report: "original key image in the local Nevers archive", volume unknown).
- The interlinear above line 1 reads "pensez [abbreviated word] d'attendre", not "pensez de l attendre": our spot-check quote was a misreading (corrected above).
- Heading and line 1 carry a breve on 10 and 23 (doubled letters rr, tt); 131, 127 and 172 are nulls by the sheet's rule (>= 121); one figure first misread as 82 is 52 in "faire"; the clerk added a caret with 51 (i) over 111 in "Monsieur".
- The outcome.method label is not changed here (maintainer decision, with Lasry).

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF, extracted with `research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the full Readable text by folio). The page shows it at the top. Measured: whole text 0.991 (v10_relabel.measure), deciphered passages 0.994 (bare ? counted as unread). His status: 2/2 pages transcribed; Deciphered. Outcome: read.
