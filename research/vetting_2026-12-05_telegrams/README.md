# Vetting, dbourdeau (2026-12-05)

Batch "telegrams": 19th-20th-century cipher and code telegrams. Run by a Claude Opus 5.5 subagent in a project
session of 5 Dec 2026, in the worktree `cypher-vet-1205`. No browser was used. Images went to a scratch folder
outside the repository.

Open issues and pull requests: the 31 open items were listed through the GitHub REST API and their titles and
bodies searched for every lead id and the main names (Jukowsky, Illies, Carnillies, Bonillas, Lobo, Motono, T405,
Fahrabteilung, Gyantse, Meshed, Bushire). Nothing matched. The search API hit its rate limit (shared IP), so the
list was searched instead. Leads 3862 and 3863 are reserved by Jacob Houtrouw until 26 Dec 2026. The reservation
covers the decipherment attempt only, so vetting them is allowed.

## Verdicts

| Lead | Verdict | Why |
|---|---|---|
| 2467 | unvetted | Abhilekh Patal: AWS WAF challenge to scripts plus a login. File 19/45 is known by its title only. |
| 2468 | unvetted | Abhilekh Patal blocked. The Meshed/Bombay Russian telegrams are known by title only. |
| 2469 | unvetted | Abhilekh Patal blocked. The Gulf foreign-telegram collection is known by title only. |
| 2470 | unvetted | Abhilekh Patal blocked. Bushire/Butcher Island intercepts: check Room 40 readings once the file is open. |
| 2471 | unvetted | Abhilekh Patal blocked. These may be plain Chinese telegraph code. |
| 2472 | unvetted | Abhilekh Patal blocked. A file about releasing the Siamese telegrams; copies are not confirmed. |
| 2473 | unvetted | Abhilekh Patal blocked. Jukowsky is probably Sergey Zhukovsky, the pre-1917 Russian code expert for Persia. |
| 2474 | unvetted | Abhilekh Patal blocked. Tibetan code message of 1943. |
| 2879 | partly_read | Motono telegram of 7 Nov 1874: red kana from the 1874 grid are written over every group. Whether the kana read as Japanese needs a reader of Meiji katakana. |
| 3996 | not_cipher | Illies & Co, 1 Aug 1914: a commercial code telegram (German dictionary words plus artificial five-letter words). View 0230 is only a literal translation of the German words. The code book is not identified. |
| 2581 | open | Koç MHC 3352, 25 Jun 1921: 45 four-digit groups, with nothing written over them. The other four sheets are clear text. The lead is narrowed to 3352. Daniel's 14 Nov hold (1921 is after the pre-1920 scope) may still apply at promotion. |
| 3862 | open | T405 frame 1056: 86 letters, no decipherment on it or on frames 1053-1057. **Correction:** the date reads 28 Nov 1933 (received 29.11.33, Division no. ?32/33). Frame 1055 answers it ("732/33 v. 28.11.33"), but the enclosure holding the answer is not filed beside it. |
| 3863 | unvetted | The pencilled "Aufgenommen:" note on frame 1093 reads tentatively as the clear text of an exercise message ("Übungsspruch für Geheimschriftverkehr ... bei dortiger Stelle [ent]schlüsseln erfolgt? Division 3"). With ch = q, its tail fits frame 1094's letters but for two i's. A reader of Kurrent should confirm it. If it is confirmed, the lead is read. |
| 3850 | unvetted | Known only from Narváez 2019, fig. 14, which this pass could not open. The SRE digital-publications portal is Radware-blocked to scripts. |

Count: open 2, partly_read 1, not_cipher 1, unvetted 10.

## Routes

- **Worked:** Waseda repository API (`waseda.repo.nii.ac.jp/api/records/<recid>`, PDF via a signed redirect). JACAR
  raw item PDF (path in `/das/image/<ref>`, JBIG2 pages rendered with Calibre's `pdftoppm`). Koç CONTENTdm IIIF and
  `dmGetItemInfo`. NARA frame TIFFs. DECODE `decode_search.py`. Cryptiana `unsolved.htm` and `GL.htm` over https
  (plain http now redirects).
- **Blocked to scripts:** www.abhilekh-patal.in (HTTP 202, empty body, `x-amzn-waf-action: challenge`; the images
  also need a reader's login). portales.sre.gob.mx/acervo (Radware browser check).

## What is left

- 2467-2474: a Chrome pass with a registered Abhilekh Patal login.
- 2879: a reader of Meiji telegram katakana for the red interlinear kana; the 大隈重信関係文書 volume for 本野盛亨.
- 3863: a reader of Kurrent for the two notes on frame 1093. 3862: BayHStA Kriegsarchiv DS 30 (Wehrmacht-
  Handschlüsselverfahren, 1933) is the likely description of the system. Look on T405 roll 1 for the enclosure sent
  with frame 1055.
- 3850: Narváez 2019 p. 344 (SRE portal in Chrome, or a library copy); AHGE-SRE leg. 507 exp. 6.
