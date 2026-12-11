# dedem1799 (DECODE R1895): the code groups transcribed, the code identified, and a partial table (Brice Dudout, 1 Dec 2026)

Status: in progress (transcribed and code identified; not read: about 27 % of the groups and 18 % of the characters of R1895 have a value, short fragments only, far below the 95 % rule).

Work by AI agents (Claude Opus) run by Brice Dudout, 1 Dec 2026. Text only: no image, crop or derivative. The DECODE
images of R1895 stay private (cite "DECODE R1895", https://de-crypt.org/decrypt-web/RecordsView/1895); the Nationaal
Archief scans (2.01.08, inv. 204A, 346) carry no stated licence and are treated as private; shelfmarks and scan
numbers are enough to find every leaf. The working files are in French, as frozen; hashes in the `*.sha256` files.

## 1. R1895 transcribed (the gap in NOTES.md)
`R1895/R1895-chiffre.txt` (v1, blind, from the DECODE images, 3 pages, 385 groups, each with its mark x ~ " = ‡ or
none) and `R1895/R1895-chiffre-v2.txt` (v2, checked against the NA scans of the same letter: the duplicate is inv. 346
scans 0651-0653, the original received 17 Aug 1799 is scans 0642-0643 and 0645; differences in `R1895-v2-ECARTS.md`).
The third DECODE image is not another letter: the cipher ends after three lines and the letter goes on in Dutch clear.

## 2. The code: one marked three-digit code with French and Dutch parts
- **A period decipherment worksheet** (NA 2.01.08 inv. 204A, scan 0240, end on 0241): a French letter "Pera &
  Constantinople, 25 January 1799" with doubtful groups noted under the words and the corrected value above.
- **Its cipher and signed clear** are in inv. 346: letter no. 24, scans 0541-0542 (589 groups) and 0542-0543 (clear).
  Blind transcription frozen and pre-registered before comparison (`N24/PREREG-N24.md`): 17 of the 20 worksheet pairs
  fall in order. Alignment: 524 of 588 groups; French table of 353 entries (103 sure, 135 probable),
  `N24/table-N24-v2.tsv`.
- **The Dutch part**: the Dutch clear next to the cipher of 3 Dec 1798 (inv. 346, scans 0508-0510, same date and
  addressee) is that cipher's plain text, checked by a test pre-registered before reading it (`INV346-AUTRES/PREREG-A5.md`,
  `RESULTAT-A5.md`): 16 of 17 sure groups of the French table fall on the same syllable in Dutch. Dutch table v2
  (`A5/table-NL-v2.tsv`, pre-registered changes in `PREREG-NL-attaque.md`, blind control on letter no. 32 in
  `CONTROLE-N32/`, "mixed" as declared in advance). Merged table: `table-346-v1.tsv`.
- **Structure**: the mark is part of the group (510= ant, 510x pu). Each mark covers a slice of the alphabet ("=" A-D,
  "~" D-L, "x" mostly M-T, '"' T-Z, unmarked = names and key words), and within a mark the values rise with the number
  in short cycles of 30-80, French and Dutch mixed; homophones (que = 437x / 513x / 514x) and code words (412 = la France,
  581" = la Porte, 82 = the Batavian Republic). R1895 uses the Dutch part, which is why the French pairs of the
  worksheet do not read it. A letter of 1802 (Belgrade) has a new mark (^) and is probably another code.
- Eight other cipher passages of inv. 346 (Dec 1798 - 1802) transcribed blind: `INV346-AUTRES/`.

## 3. R1895 with the tables (not a reading)
`R1895/RESULTAT-R1895-v3.md`: one pre-registered pass gives isolated syllables and one clear phrase, "de belangen van
de Bataafsche Republiek"; the first line probably repeats a formula of the 1798 letter, "In groote Secretesse dient, dat
om…". The content is known in outline from the Agent's register (inv. 58) and his reply of 23 Aug 1799 (inv. 120):
forced departure, a stop at Bucharest, assurances of the Porte. Next step: a second Dutch plain text (Van Dedem's
drafts, NA 1.02.20).
