# VIOLETT dispatch 1332, Berlin to Chicherin

Status: in progress

**Provisional key recovery in progress.** A ciphertext-only fit found the same 24-column order on two transcriptions of the probable 510-position message. The projection preserves recognizable Russian phrases and the surname `MIHALQSKII`. The syntax, several names and passages of diplomatic substance require significant repairs. The document is classified as decoded, not read. [Literal output](decryption.txt) · [Tentative excerpts](EXCERPTS.md)

## Witness and transcription

Central Military Archive and Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660. Part 7, folio 854, PDF p. 14, gives the urgent dispatch to Chicherin, serial **1332**, dated **21 February 1921** in the inner dispatch heading, with the service figures **99510 VIOLETT**. The outer Berlin relay heading is dated **22 February 1921** and reads **289 W115** on the image checks. The catalogue has **299 W115**. The body fills the opening leaf through position 295 and has no sign-off there. [Opening facsimile](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=14) · [Catalogue 6820](https://cyphersolver.com/solve/6820.html)

Part 6, folio 839, PDF p. 139, top, is marked *ciąg dalszy* (“continuation”) under docket **1210**. It supplies 215 positions, then **99510** and the clear handwritten `brodowski ar` before the separate PALLADA dispatch 1323. That dispatch also ends with a clear **Brodowski** lower on the same leaf. The repeated placement suggests an intercept-side annotation. Brodowski’s exact role and the meaning of `ar` remain open. The matching figure group and the two complementary boundaries support a probable join of 510 positions. The continuation gives no serial. The 12-row [source ledger](evidence/source-groups.tsv) keeps both fragments traceable, with the seam after 295. [Continuation facsimile](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=139) · [Archive references and checksums](sources.tsv)

## Fixed order and uncertainty

The original search stream has **37 masks**. Image rechecking of that transcription gives **19 masks** after resolving 21 and introducing three, with no direct substitution of a previously specified letter. A separate image-first pass on both leaves has **29 masks** and differs at 87 positions from the rechecked version. The conservative image adjudication, with **71 masks**, differs at 53 positions from the rechecked version. Source differences include U/V, ambiguous low joins, and position 329, where the conservative reading favors O in `QADOS` and the rechecked fit has `QADVS`. The printed table records each reading, all visible group pitches and the probable seam. [Source ledger](evidence/source-groups.tsv) · [First reader’s doubtful glyphs](evidence/ink-doubts.tsv) · [Adjudication notes](evidence/ink-branches.tsv)

All four source variants apply and invert exactly with the same 24-column order. They all end in `MIHALQSKII`. The independent 29-mask variant projects `KOPIIAXLENINUX` exactly. The 19-mask variant begins `KOPIIRXLENINUX`. The conservative 71-mask variant also preserves `LENINU` and the surname. These comparisons use readings of the same photographed ink. A sentence-level reading of the full body remains open. [Position map](evidence/projection-map.tsv) · [Exact and conjectural spans](evidence/blind-spans.tsv)

## Search and replay

| Input and search | Observed result | Shuffled refits |
| --- | --- | --- |
| Original 37-mask version, widths 10–34 | Best observed width 24, **0.328926**. Width 32 was the next strongest observed width at **0.0882064**. | One refit per width during exploration. |
| Original version at selected width 24 | **0.371582** | 19 matched shuffles, maximum **0.0161022** |
| Rechecked 19-mask version at width 24 | **0.384524**, same order | Nine matched shuffles, maximum **−0.0544871** |

The selected-width comparisons are retrospective and condition on the chosen width, witness join and each input’s mask pattern. The shuffles preserve letter frequencies and mask positions. The package keeps the scopes of the jobs and their archived output. Run `python3 -IB replay.py` in this folder to read the rows in written order, apply and invert the key, check the all-position map and audit the saved numeric results. The companion rebuild generates the two fitted inputs, verifies the model sources and reruns all 80 trials. [Key](key.json) · [Evidence guide](RECOVERY.md) · [Full rebuild](search/REBUILD.md)

## Open points and credit

The two damaged surname spans align with nine of twelve letters of proposed `STECHKOVSKII`. The nearly literal Riga phrase and independent historical sources support Jan Kanty Steczkowski as a candidate. The evidence leaves the reported instructions and the connection with old debts open. `MIHALQSKII` is literal on all four variants. The identification with Pavel Mikhalsky of the Berlin mission is contextual. Brodowski’s clear annotation follows the probable continuation outside the cipher body. [Selected alignments](evidence/reading-probes.tsv) · [Historical comparisons and attribution](PRIOR_ART.md)

Andrew Beling with AI agents contributed the provisional order, the image transcriptions and the fragment interpretation. Daniel Bourdeau identified the witness and linked the probable continuation in the catalogue. The Polish radio intercept copyists preserved the cipher and service markings. The retained projection-first reading and older period comparisons have their own attribution. [Earlier work](PRIOR_ART.md)
