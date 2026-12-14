# Le Matin, Petite correspondance, ten notices in the "B. B." Caesar-15 cipher (March–August 1895; catalogues 9648–9657)

Status: read in part (14 Dec 2026). Read with known key (`targets/lematin1895auffay/key.tsv`, Caesar shift +15, plain `a` = cipher `p`).

Ten personal notices in *Le Matin* (Paris), *Petite correspondance* (p. 4, view `f4` of each issue on Gallica via `openapi.bnf.fr` IIIF), all using the same Caesar shift of 15 established for catalogue 9658 (`targets/lematin1895auffay/`, 19 August 1895):

| Catalogue | Date | Heading | Gallica ark (f4) | Cipher words | Sure | Holes | State |
|---|---|---|---|---|---|---|---|
| 9656 | 1895-03-23 | Bb. | `bpt6k556189b` (col. 1) | 3 | 3 (100%) | 0 | read |
| 9657 | 1895-05-04 | B. B. | `bpt6k5562328` (col. 3) | 4 | 3 (75.0%) | 1 | read (short-text floor) |
| 9648 | 1895-05-11 | B. B. | `bpt6k556239x` (col. 1) | 3 | 3 (100%) | 0 | read |
| 9649 | 1895-05-19 | B. B. | `bpt6k556247h` (col. 1) | 3 | 2 (66.7%) | 1 | read (short-text floor) |
| 9650 | 1895-06-08 | Ai écrit | `bpt6k5562676` (col. 1) | 4 | 3 (75.0%) | 1 | read (short-text floor) |
| 9651 | 1895-06-11 | B. B. | `bpt6k556270w` (col. 3) | 5 | 5 (100%) | 0 | read |
| 9652 | 1895-06-16 | Ktcto | `bpt6k556275s` (col. 1) | 8 | 5 (62.5%) | 3 | read in part |
| 9653 | 1895-07-01 | AVAIS | `bpt6k5563015` (col. 5) | 7 | 3 (42.9%) | 4 | read in part |
| 9654 | 1895-08-03 | T. F. 19 | `bpt6k556355d` (col. 2) | 4 | 3 (75.0%) | 1 | read (short-text floor) |
| 9655 | 1895-08-17 | B. B. | `bpt6k5563698` (col. 1) | 5 | 5 (100%) | 0 | read |

Total: **35 of 46 cipher words verbatim (76.1%)**, 267 cipher letters; 8 of 10 notices meet the read bar (4 at 100%, 4 under the 2-hole short-text floor for texts under 40 cipher words), and 2 (`9652`, `9653`) are `read in part` due to 3 and 4 printing/writer slips respectively.

Public Gallica / BnF IIIF views consulted; no ordered reproductions or private agreements were involved; no scans are committed.

## Contents (short)

A recurring lovers' correspondence in *Le Matin* (mostly signed `B. B.` / `Bb.`, with related unsigned or coded notices `Ai écrit`, `Ktcto`, `AVAIS`, and `T. F. 19` in the same shift-15 cipher). The writer is repeatedly on military duty (*de semaine*, 23 Mar) or confined to quarters (*consigné*, 11 May and 1 Jul; had *permission*, 1 Jul), writes to an uncle (*à oncle*, 8 Jun; *ce que oncle a dit*, 11 Jun), mentions *Feydau* after September (8 Jun), arranges meetings (*neuf heures*, 4 May; *dimanche minuit*, 16 Jun; *samedi*, *fenêtre onze et demi*, 3 Aug), and pleads for forgiveness (*Pardon*, 19 May and 17 Aug).

## Verification

- **Statistical validation (`python3 docs/_validate.py lematin1895bb`)**: 267 tokens, 23 types (11.61 tokens/type), model `fr-modern`: reading `-2.629` vs. random keys `-7.530` (sd `0.562`, max `-5.574`, **z = 8.7**, p = 0.005, n = 200) and shuffled refit `-4.244` (sd `0.110`, max `-4.099`, **z = 14.7**); random-start annealer reaches `-2.715`. **Verdict: pass.**
- **Key replay (`python3 docs/_replay.py lematin1895bb`)**: 257 of 267 units exact (96.3%), 10 marked, **0 unmarked** (`result: reproduces`).

## Transcription doubts

- `Epgsdc` (1895-05-19 and 1895-08-17) - read: `Epgsdc` (*Pardon*); checked: image, decode; the BnF OCR had `Epgsde` (*Pardop*), the facsimiles clearly print `c` (*n*) at the end in both issues.
- `Utnspj` (1895-06-08) - read: `Utnspj` (*Feydau*); checked: image, decode; the BnF OCR had `Utrispj`, the facsimile clearly prints `n` (*y*).
- `tbqgphhtg` (1895-06-16) - read: `tbqgphhtg` (*embrasser*); checked: image, decode; the BnF OCR had `tbqgpiilitg`, the facsimile clearly prints `hh` (*ss*).
- `B. B.` (1895-05-11, 1895-05-19, 1895-08-17) - read: `B. B.`; checked: image, decode; the BnF OCR had `8.8.`.
- Printing/writer slips confirmed in the newspaper type: `ctjuivtjgt` (4 May, `iv` for handwritten `w` = *h*), `idydjgh` (19 May, missing `j` = *u*), `hteitbt` (8 Jun, missing `qg` = *br*), `sxbpcrut` / `upx` / `atiige` (16 Jun), `Tgpx` / `Ddx` / `idjy` / `Ipxlt` (1 Jul), `qtctugt` (3 Aug, `q` for `u` = *f*, `u` for `i` = *t*).

## Prior art

Catalogue vetting (13 Dec 2026) found no match in DECODE, Cryptiana, Lasry's keys, HistoCrypt, or Cryptologia. The Caesar-15 key was recovered for catalogue 9658 in `targets/lematin1895auffay/` (13 Dec 2026), which noted these sibling groups in OCR without transcribing or reading the ten notices. `prior_solution` is `"unknown"`.

## Remaining gaps

- 11 printing/writer slips across 6 of the 10 notices (`neuf[ he]ure`, `to[u]jours`, `septem[br]e`, `dimanc[h]e`, `[?j'ai]`, `lettr[e]`, `[I]rai`, `[?Oui]`, `touj[ours]`, `T'ai[m]e`, `[f]enê[t]re`) - blocker: illegible; confirmed in the printed newspaper type on the Gallica facsimiles.

## Escalation

- [x] siblings: all ten catalogue entries (9648–9657) share the shift-15 key of `targets/lematin1895auffay` (catalogue 9658)
- [x] clear-pages: clear French text surrounds every cipher word
- [x] known-keys: `targets/lematin1895auffay/key.tsv` applied unchanged
- [x] print: all ten notices transcribed directly from the Gallica page-4 facsimiles
- [n/a] key-rebuild: full 26-letter Caesar-15 key
- [n/a] retry: all 11 slips verified in the printed type on the facsimiles
