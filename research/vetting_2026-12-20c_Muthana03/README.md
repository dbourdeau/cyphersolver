# Vetting, Muthana03 (2026-12-20, batch c)

Ten leads vetted under `research/VET.md`, reserved in issue #2869. Muthana03 ran the batch with Claude Code: Anthropic
Opus 5.5 coordinated, and three Opus 5.5 sub-agents each took a group of leads. `python research/vet.py --check vetting.json`
prints `result: pass`. Each lead has its own note in `notes/<id>.md`. No person has checked the readings.

**Revised 21 Dec 2026 after review (rebased on main):** leads 7054, 7053, 7274, 7049 and 7045 were promoted to the
catalogue on main on 18-19 Dec and are no longer leads, so their blocks are removed from `vetting.json`. Their findings
are kept in the table below and in `notes/<id>.md` for the catalogue entries (7274: reading in part with the inv. 270
keys in issue #2871; 7049: survey in issue #2875). `vetting.json` now holds 1564, 4015, 3863, 9312 and 8969, and
`python research/vet.py --check vetting.json` prints `result: pass` on the rebased branch.

| Lead | Verdict | In short |
|---|---|---|
| 7054 | duplicate (block removed; promoted on main) | Santinelli to Queen Christina, Vienna 1659 (Riksarkivet K 413): the same letter as `targets/santinelli1659` (in progress). First written as open; corrected the same day. Bildt (1899) names it and says he had no key; no known Christina key fits. |
| 7274 | open (block removed; promoted on main) | Van der Tocht to Fagel, Wittstock 1676 (NA 3.01.18 inv. 270, scans 0048-0049). About 97 groups in about twelve runs, not glossed. The `targets/tocht1676` key gives fragments only and is recorded as held. |
| 1564 | open | Gosellini to Ferrante Gonzaga, 8 May 1555 (Estense). The image host answers again; 12v-13r seen at 3,051 px. Four bare digit runs (about 115 digits). Goselini's printed Lettere cover only 1573-83. |
| 7049 | partly_read (block removed; promoted on main) | Bourdeaux, Berlin 1806-07 (NA 2.01.08 inv. 260). Four more despatches (nos. 65 and 81 of 1806, 65 and 97 of 1807) each have a period clear copy filed next to them, in addition to nos. 57 and 94 in `targets/bourdeaux1806`. The despatches not opened are still unchecked. |
| 4015 | duplicate | Letter B (dispatch no. 12, unit 261375 images 21-22) is catalogue 5490. The slip on image 9 right is not covered by 5490 and has not been seen. |
| 7053 | unvetted (block removed; promoted on main) | Elizabeth Stuart to Louise Juliana, 1636. Ciphertext seen and bare. Akkerman's edition vol. II (OUP 2011, subscription) was not opened. |
| 7045 | unvetted (block removed; promoted on main) | Seure/Nicot, BnF NAF 6638. Gallica answered with a Cloudflare check (HTTP 403), so the leaves were not seen. Falgairolle 1897 does not print nos. 4-5. |
| 3863 | unvetted | Reichswehr exercise message, 1933 (NARA T405). The note headed "Aufgenommen" on frame 1093 needs a reader of Kurrent. |
| 9312 | unvetted | Polish telegram 44044, 1920 (WBH). Seen: 124 four-digit groups. Borzęcki p. 209 n. 43 (PISM PDF) is behind a bot check. |
| 8969 | unvetted | Radiogram 39, 1920 (WBH). Both sheets seen: 72 groups. Bitwa o Ukrainę part 3/1 was not opened. |

Count as submitted: 2 open, 1 partly_read, 2 duplicate, 5 unvetted. Blocks left after the review: 1 open (1564), 1
duplicate (4015), 3 unvetted (3863, 9312, 8969).

Routes that worked, with no login: Riksarkivet IIIF (lbiiif.riksarkivet.se), Nationaal Archief scans, the Biblioteca
Estense IIIF host (edl-jarvis.cultura.gov.it), NARA catalogue TIFFs, Wayback copies of the WBH PDFs, archive.org OCR.

Routes that blocked, all left alone with no bypass attempted:
- gallica.bnf.fr: Cloudflare check.
- pism.pl: Incapsula check.
- Rigsarkivet: arkivalieronline and api.rigsarkivet.dk reset the connection.
- Akkerman's edition: subscription.
- Nationaal Archief: some scans answered 404.

What is left:
- 7053: open Akkerman vol. II.
- 7045: view images 41 and 47-55 of NAF 6638.
- 3863: a Kurrent reading of frame 1093.
- 9312: Borzęcki n. 43.
- 8969: Bitwa o Ukrainę 3/1.
- 7049: the remaining despatches.
- 4015: the slip on image 9 right.
