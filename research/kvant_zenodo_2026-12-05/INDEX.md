# Seven Riksarkivet deposits by Viktor Kvant (issue #1314, 5 Dec 2026)

Viktor Kvant (GitHub Precatio, with AI agents) filed on issue #1314 seven Zenodo deposits (all CC BY 4.0, dated 2026-12-05;
each holds a PDF report, key table(s), a dual-reader corpus, decodes, a locked plan, null-distribution JSON and a solver). The
data files (not the PDFs, not the solver scripts, which were not run) were downloaded on 5 Dec 2026 into one folder per
item; the SHA-256 list of each deposit is kept where it came with the deposit. His figures below are his own, **not re-run**,
and no transcription has been compared with the images here. None of the seven is a target yet: each is filed as a
candidate for a target with a profile, to be taken one at a time with an own replay (as done for `fredrik1765`,
`hopken1735`, `bonde1676` and `bonde1675code246` in the same round).

| folder | item | deposit | his method and result | what we saw in the files | repository overlap found | next step |
|---|---|---|---|---|---|---|
| `celsing1763` | Gustaf Celsing, Constantinople 1763, SE/RA/2119/2119.1/I/11/43 (R0003897) | 10.5281/zenodo.24869538 | 4-digit codes 1000-2999 with 1-digit nulls, unsegmented; 261 codes; held-out 00177 SM 0.7197; blind 1-letter run fails (z +0.77) | key, corpus, plan, results | none by shelfmark; `hopken1739` NOTES mention Celsing; catalogue has an entry naming him | replay key on held-out page; find the clear copy used |
| `lilliecrona1657` | Gustaf Lilliecrona at Czehryn, June-July 1657, SE/RA/2113/2113.2/1a (40006078) | 10.5281/zenodo.24869549 | **blind, zero glosses**: sv17 3.549 bits vs 50 nulls median 5.71 (z +81); 217 glossed blocks agree 0.6622; 3-cycle grid | `blind.log` shows the decode as Swedish letter stream (`...CONFERENCEMEDHMIGHATLEGIÖRAST...`) | none | best candidate: a ciphertext-only key; segment and count words, then target |
| `sternbach1655` | Sternbach and Vellingk, Transylvania, 1655-57, R0003531-32 | 10.5281/zenodo.24869553 | two systems; Sys 1 German/Latin held-out SM 0.77/0.75; Sys 2 pure numbers 0.894 | keys and decodes (`avkodade_C_sys1.json`) | leads.json id 2243 (Szilágyi, Erdély és az északkeleti háború II, 1891, pp. 204, 209, 275, 484-485) is a different volume: Rákóczi's own sign-cipher postscripts in R0003533 (SE/RA/2119/2119.5/4), not the envoys' dispatches in R0003531-32 (corrected 8 Dec 2026 after Precatio's comment on issue #1314, checked against the lead record). Still open: whether Szilágyi 1890-91 prints any of the five bare C pages (archive.org text not reachable from here, not checked) | compare with the printed text |
| `stanislas1715` | King Stanislaus Leszczyński, Zweibrücken, 24 May 1715, SE/RA/2115/III/8/326 (40008936) | 10.5281/zenodo.24869555 | +10 French syllabary, 193 symbols; held-out SM 0.8819; a separate 3-page personal letter (643R-644) not in the clear copy | `foljebrev_643H_644_avkodat.txt` reads as French (`...que la seule confiance et ... pour les interests de vostre majesté ... Le tres bon Frere Amy, Voisin et Allié, à Deuxponts le 24 de Mai, Stanislas Rey`) | catalogue/leads mention a Leszczyński cipher only as a sought key (`research/leads.json` line 21089) | **target `targets/stanislas1715` (10 Dec 2026)**: own replay; five key values corrected from the clear memorial; the personal letter cut and counted, 210 of 239 cipher words (87.9%), read in part; status in progress |
| `stenbock1714` | Magnus Stenbock in Copenhagen captivity, 1714, K 255 (A0073659) | 10.5281/zenodo.24869566 | 338-code Swedish nomenclator, Viterbi-EM; held-out 178L 0.6896, 192R 0.7132; audit of 42 struck final-line blocks | `slutrader.json`, `resultat.json` | `targets/stenbock1713` is a different volume (Ericsberg, Stenbock 1713); no overlap by shelfmark | compare the key with `stenbock1713`; count words |
| `texeira1670` | Queen Christina's Azzolino collection, K 419, Rome, "praes. 13 Aug 1670" (R0003795 image 291) | 10.5281/zenodo.24869570 | **blind**, sv17 3.34 bits vs 50 nulls median 5.63 (z +56.9); 25 odd-ending two-digit letter pairs | `komplett.txt` reads as 17th-century Swedish with holes (`... h.e. ... h.k.m. ... Her Sparre ... lagmansdömet ...`); `FORKONTROLL_TRYCK.md` documents a print search (Arckenholtz I-IV etc.) | none in the repository | with `lilliecrona1657`, the other ciphertext-only break; segment, count, then target |
| `bender1712` | Karl XII, Bender, 1712, Ericsbergsarkivet vol. 292 (A0040373) and Riksregistraturet 657 (A0039152) | 10.5281/zenodo.24869577 | 226-code key from glosses; held-out 94.3% exact on 317 groups; blind decodes of 238-239 and 241 checked against the registry's clear copy of the King's letter of 18 June 1712 | `granska_lasningar.md`, `konceptkontroll.md`, `steg6.json` | `targets/stenbock1713` cites Ericsbergsarkivet; check it; the Bender field-chancery codes appear in catalogue entries (Funck, Perman, von Müllern) | the registry copy is an independent clear text: the cleanest verification of the set |

## Cautions

- All items rest on his figures. Each needs an own replay (key on transcription, compared with the clear copy or gloss where
  one exists) before a profile is written. The same round did this for #1311-#1313: the F1 held-out ratio of `fredrik1765`
  came out at 0.7145 against his 0.7202, and his Bonde table agrees with KEY_v10 on 126 of 156 shared numbers.
- Prior art is only partly searched: his deposits claim no hit in DECODE and in this repository; not repeated here
  (DECODE needs a login). Tomokiyo, Lasry and the printed editions are not searched for any of the seven.
- "Newly deciphered" and "first" are his words; none is adopted. The contributor offered to split any item into its own
  issue or PR.
