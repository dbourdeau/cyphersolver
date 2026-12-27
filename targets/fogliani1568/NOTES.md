# Gasparo Fogliani → Not established in the checked postscript, 20 October 1568, BnF Français 3234

Status: no write-up of our own (result by George Lasry, presented on docs/fogliani1568.html)

**24 Oct 2026, DECODE check** (Claude Opus 5.5): George Lasry's permission of 24 Oct 2026 covers his decryptions on DECODE. Searched the full DECODE record list (10,606 records, fetched 24 Oct 2026 with the project cookie) for this shelfmark (Français 3234): no record, so DECODE holds no decryption of it; his full text exists only in his BnF cipher research report files. The excerpt state is kept.

## Source

This result is George Lasry's, obtained with ChatGPT Astra 6 and Anthropic Opus 5.5 and reported in "BnF cipher research" (10 October 2026), which he sent to Daniel Bourdeau on 13 October 2026 for publication here. The transcription, the key and the reading are his. This repository only spot-checked one sample against the Gallica image (below); it did not re-solve the cipher.

## His metadata

- Report status: 2/2 pages transcribed; 2/2 pages deciphered
- Ciphertext-only: Yes
- Sender: Gasparo Fogliani
- Recipient: Not established in the checked postscript
- Date: 20 October 1568
- Key: 27 symbols, 21 letter signs, 3 nulls, 3 unidentified
- Ciphertext: f103r–v: 422 elements, 418 identified (99.1%)
- Contents: Fogliani privately criticizes an unidentified person’s handling of the duke’s affairs and says that fuller disclosure would surprise his correspondent.
- Method category (our classification): key recovered from ciphertext-only; extent: complete

## His entry, as sent (excerpts and translations)

Quoted from the report; line breaks as extracted from the PDF.

```text
Français 3234
Contents: Fogliani privately criticizes an unidentified person’s handling of the duke’s affairs and says that
fuller disclosure would surprise his correspondent.
2/2 pages transcribed; 2/2 pages deciphered
Ciphertext-only: Yes
Sender: Gasparo Fogliani
Recipient: Not established in the checked postscript
Year: 20 October 1568
Key: 27 symbols, 21 letter signs, 3 nulls, 3 unidentified
Ciphertext: f103r–v: 422 elements, 418 identified (99.1%)
Gallica Gallica — f103r
Excerpt and Translation
Excerpt
f103r, cipher lines1–3; saved editorial reading — 103r
Io n[o]n posso mancare di dire a uostra alteza che mi pare che il [?] non habb[i?] fauorito le
cos[e] del signor duca di quel modo che mi pare che douea, essendo lui che gouerna come fa in
questi tempi, et se io pitessi dirle ogni cosa in poca scri…
Translation
I cannot fail to tell Your Highness that it seems to me that [?] has not [helped?] the duke’s affairs as he should
have, since he governs as he does at present; and if I could tell you everything in a short wri…

Excerpt
f103r, cipher lines R3–R5
…che gouerna come fa in questi tempi, et se io pitessi dirle ogni cosa in poca scrittura, uostra
alteza uedria che ha mostratto tenire poco conto di sua ecelenza, che mi ha fatto marauigliare
assai, perche non lo haurei mai pensato, e[t] se…
Translation
…who governs as he does at present; and if I could tell you everything in a short letter, Your Highness would
see that he has shown little regard for His Excellency. This has greatly astonished me, because I would never
have expected it; and if…
Excerpt
f103v, cipher lines V1–V2
io fossi in parte che io le potessi parlare, le direi cose che le parerebb[o]no strane, come parsero
a me quando soccesse il fatto. Io ho inteso in questo punto da una persona degna di fede et homo di
qualita…
Translation
I were somewhere I could speak to you, I would tell you things that would seem strange to you, just as they
seemed to me when the incident occurred. I have just heard from a trustworthy person and a man of
standing…
```

## Links

- <https://gallica.bnf.fr/ark:/12148/btv1b90602316/f104.item>

## Images

- `lasry_p008_1.png`: George Lasry's image from the report (credit: George Lasry, BnF cipher research; manuscript © BnF via Gallica).
- Further images in the report, not copied here: p008_2.png, p009_3.png, p009_4.png.

## Spot-check (13 Oct 2026)

- Batch A. Image checked: https://gallica.bnf.fr/ark:/12148/btv1b90602316/f104.item
- Folio matches the report: yes; cipher present: yes
- What we checked: f103r first cipher line "(3)0ny[o]yrn{ss}n*3y53 V6 9090 V6" decoded with his key = io non posso mancare di dire, matching his excerpt
- Verdict: **confirmed** (method key recovered from ciphertext-only, extent complete). The check is a sample, not a re-solution.
- Notes: Letter dated Paris 20 Oct 1568, addressed "Serenma Madama" (a duchess) - recipient could be named from the heading (likely Duchess of Mantua/Savoy etc.); dorsal note on facing page.

## Notes and corrections

The recipient is in the heading: the letter is addressed "Serenma Madama", a duchess. The report says the recipient is not established in the checked postscript.

## George Lasry's report PDF (24 Oct 2026)

Lasry sent his report on this item as a PDF, extracted with `research/reading_audit/lasry_pdf_extract.py` into `lasry/report/` (summary, key image, excerpt and translation, the full Readable text by folio). The page shows it at the top. Measured: whole text 0.982 (v10_relabel.measure), deciphered passages 0.99 (bare ? counted as unread). His status: 2/2 pages transcribed; 2/2 pages deciphered. Outcome: read.

## Verification of 11 Dec 2026 (issue #1897, ajbeling)

One AI reader, blind, no person checked the images. Compared the first three cipher rows of the postscript on f. 103r (about 170 of the 422 elements of f. 103r-v; rows 4-6 and f. 103v not checked) with the Gallica image: all signs give Lasry's letters; no text change and Lasry's key is not edited. Observations, none changing the sense: (1) the cipher starts with a stroke and the sign 3 (key: a) before "io"; it is not in Lasry's readable text, so null or unexplained; (2) the o in "n[o]n" is hidden by an ink blot; (3) "il [?] non": two signs (a dotted stroke and a small r-like sign) give no word, which agrees with the existing [?]; (4) the last sign of "habb[i?]" is cut by the sheet edge on Gallica, so the [i?] cannot be checked on that image; (5) in rows 1-3 d and u/v occur 7 times each, all sensible with distinct shapes (his evidence for dropping the ? on those two key signs; b, only in "habb", stays tentative). The profile's "3 unidentified" comes from Lasry's summary and is left.

## Earlier reading: Cabinet Noir (found 26 Dec 2026)

Descifrado's Cabinet Noir (https://github.com/el-descifrador/cabinet-noir, folder `fogliani-1568`, result no. 2; CC BY 4.0)
read this postscript first: a simple substitution broken from the cipher alone, the seven cipher lines on f. 103r-v read in
full. It was in version 1.0 of 29 September 2026 (Zenodo 10.5281/zenodo.23039567, by the project's own changelog), eleven
days before George Lasry's report of 10 October 2026, which does not cite it. Whether his work drew on it is not known here.
The verification of 11 December 2026 above did not use it; we first opened it on 26 December 2026.

The two readings agree in substance ("io non posso mancare di dire a Vostra Altezza che mi pare che il [IR] non habbi
favorito le cose del signor Duca ..."). Cabinet Noir takes the code IR as probably the Cardinal of Lorraine and the recipient
("Serenissima Madama", "Vostra Altezza") as very probably Renée de France, duchess dowager of Ferrara; both are offered
there as hypotheses and are not adopted here.
