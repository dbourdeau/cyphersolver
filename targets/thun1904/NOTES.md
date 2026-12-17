# Josef Filip von Thun-Hohenstein to the head of the Moravská Ostrava police, 7 July 1904 (catalogue 4663)

Status: attempted, open. Not deciphered: complete recto and verso diplomatic transcription (52 three-digit groups, 41 distinct, 4 clear German words, red-pencil divider bar map, and full Kurrent verso endorsement), bundled 1915 glossed sibling transcription (`sibling_1915.txt`), online archival sweep across Czech, Austrian, and Polish portals, exact hypergeometric and Monte Carlo key-identity proof against the contemporarily deciphered 7 May 1915 sibling (`p = 1.799e-06` distinct triplets; conditional contiguous-bigram `p = 0.00457`), and reproducible equal-effort matched German controls (`reproduce_controls.py`). Substitution hypotheses are underdetermined at `N = 52` (`0/20` cardinality-matched controls), and ~33 of 41 code groups are unseen in the 1915 sibling.

## Source, provenance, and complete diplomatic text

- **Archive:** Zemský archiv v Opavě, fond *Policejní ředitelství Moravská Ostrava* (NAD 67), `sign. 5971, kart. 116`.
- **Correspondents:** Count Josef Filip von Thun-Hohenstein (k.k. Silesian Provincial President, Opava / Troppau) to the head of the k.k. Police Commissariat in Moravská Ostrava (Mährisch-Ostrau), 7 July 1904.
- **Exhibition PDF:** `https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf` (`55` pp., `17,925,346` bytes, SHA-256 `1f98353504f9fdfbe3f4d6f961373b2f3bbbd21d191caa733b1d2e4e717a0310`).
- **1904 Recto (`p. 51`, `1307x1224` native JP2 XObject):** Form `D. S. Nr. 759 deutsch-böhmisch 1904`, `Eingangs-Nr. 635`, `Von Troppau`, `Aufgabe-Nr. 54`, `Taxworten 65`, `Worten 64` (52 triplets + 4 clear words + 8 address words), dispatched `7/7 1904 8:05 V.Mittag`, received `8:50 V.Mittag` on line `1719`.
- **Red-pencil divider bar map (`p. 51`):** Beyond short horizontal lookup ticks beneath individual groups, the receiving officer drew tall vertical red divider bars (`|`) separating lexical units:
  - L1: `... 493 | 522`
  - L2: `... 607 | 562 | 871 | 642 | 003 | 401 |`
  - L3: `... 836 607 | 679 109 | 420`
  - L4: `... 899 390 | 556`
- **1904 Verso (`p. 52`, `1224x1308` native JP2 XObject):** Registry `5971 / Pr.`, `pr. 7/7 904`, violet Police Commissariat stamp, and 4-line Kurrent administrative endorsement across `Bemerkungen`: `Dem Auftrage [or Ansuchen] wurde / entsprochen, somit / Ad acta / 11/7 904` [paraph]. No decipherment is present.

## Online archival and periodical sweep

- **ZAO Opava (`digi.archives.cz/da/permalink?xid=0a067251f407376b344b98c149a8a41e`):** Automated HTTP fetch returned a Radware anti-bot challenge (`Radware Page`; not bypassed). Web search across `digi.archives.cz` and `peva.gov.cz` found no digitized item-level regest for `sign. 5971` beyond the exhibition PDF and Oct-Nov 2025 press interviews.
- **ÖStA/AVA Vienna (`archivinformationssystem.at`):** Direct HTTP probes confirmed exact Cisleithanian Interior Ministry (*MdI Präs*) codebook dossiers with **zero digital surrogates attached online**: `A 38.57` (`ID=4473577`, Trient 1884), `A 39.23` (`ID=4473622`, *Neuer Chiffreschlüssel, Ergänzung und Korrektur, 1893*), `A 39.24` (`ID=4473623`, Fiume/Triest/Dalmatien 1893), `A 39.37` (`ID=4473636`, Präsidialanweisung Nr. 9, 1897), and `A 39.38` (`ID=4473637`, Steiermark/Graz 1897).
- **NA Prague (`vademecum.nacr.cz`), Polish State Archives (`szukajwarchiwach.gov.pl`), and ÖNB ANNO:** Zero digitized 1893-1915 Cisleithanian police 3-digit codebooks located; July 1904 press searches confirm ongoing coal-basin police/labor surveillance between Troppau and Mährisch-Ostrau without identifying `5971/Pr.`.

## 1915 glossed sibling key-identity proof and structural alignment (`sibling_1915.txt`)

The contemporarily deciphered 7 May 1915 sibling (`sign. 1159, kart. 163`, PDF `pp. 53-54`, `28` triplets, `24` distinct, signed `Landespräsidium`, full transcription and alignment in `sibling_1915.txt`) establishes the system:

- **Exact hypergeometric and seeded Monte Carlo contiguous-bigram proof (`reproduce_controls.py --sibling-stats`, `100,000` trials, seed `20261216`):**
  - Training (`N = 43, V = 34`, run lengths `[21, 11, 10, 1]`, `39` contiguous pair positions) vs. 1915 (`N = 28, V = 24`, `27` contiguous pair positions): `8` shared distinct triplets (`178`, `193`, `266`, `366`, `522`, `607`, `679`, `836`, `11/43` positions), exact hypergeometric `p = 3.791e-07`; `2` shared contiguous ordered pairs (`266 178`, `836 607`), unconditional MC `0/100,000` (`p <= 1.0e-05`), conditional MC given the 8 shared distinct types `569/100,000` (`p = 0.00570`).
  - Full (`N = 52, V = 41`, run lengths `[21, 11, 10, 7, 3]`, `47` contiguous pair positions) vs. 1915 (`N = 28, V = 24`, `27` contiguous pair positions): `8` shared distinct triplets (`12/52` positions), exact hypergeometric `p = 1.799e-06`; `2` shared contiguous ordered pairs (`266 178`, `836 607`), unconditional MC `0/100,000` (`p <= 1.0e-05`), conditional MC given the 8 shared distinct types `456/100,000` (`p = 0.00457`).
  - This is strong statistical evidence that both dispatches share one 3-digit code (8 shared codes in 52 and 28 groups); it does not by itself show that nothing else varies between them, and it is not a proof that the key is the same.
- **Locked 1915 anchors and ordering test:** Repeat-spacing alignment locks `488` = *und* (pos 12, 24), `522` = *von* (pos 25), `193` = *reist / Reise* (pos 13, 26), and `765` = *zurück* (pos 17, 27; verified as European crossed `7` on Plate 3). Although those four anchors increase numerically (`193 < 488 < 522 < 765`), single-pass `000=A..999=Z` alphabetical order is contradicted by `918`/`952` in Clause 1 (no `Z`-word), `073` in *Verdächtige Personen*, and `936` for *halten* after `765` (*zurück*).
- **Cross-document transfer (sparse, not counted in `fraction_read`):** `522` (*von*) sits after a tall red divider bar at 1904 L1g9 (`493 | 522`); `193` (*reist/Reise*) sits at L5g1 between `{morgens}` and `{nach}`; in L3 (`836 607 | 679 109 |`) the red bar after `607` confirms `836 607` as a single two-group unit separable from `679`.

## Structural diagnostics and matched German controls (`reproduce_controls.py --full`)

Pre-registered split (Lines 1-5 train `N = 43`, Lines 6-7 holdout `N = 9`) was recorded as an RFC 3161 timestamp request on 16 Dec 2026 11:28:21 GMT; the timestamp files are not in this folder, so the stamp cannot be verified here and the claim is unchecked. With no reading the split has no bearing on the result. Full-telegram (`N = 52, V = 41`) controls use `lang/corpora` `de-gutenberg` normalized with `lm.norm(..., "modern", spaces=False)` under the `de-modern` order-4 character LM (`lang/lm.py`), with identical effort (`restarts = 2`, `iters = 1200`) across real text, 20 shuffled negative controls, and 20 cardinality-matched synthetic controls (`--full` writes zero files by default). Because `V = 31..53` exceeds the 26-letter German alphabet while `d1` (`V = 9`) compresses it, 1-to-1 monoalphabetic controls are omitted and only cardinality-matched `K = V` homophonic and 10-bucket compressed controls are reported:

| Stream (`N`, `V`, `IC`) | Real LM | Shuffled Mean (Max) | z vs Shuffled | Deterministic 2-Digit Best | Cardinality-Matched Controls (>=80%) |
|---|---:|---:|---:|---:|---:|
| `triplets` (`52`, `41`, `0.0128`) | -2.196 | -2.007 (-1.788) | -1.38 | n/a | `K=41` homophonic: **0/20** (mean 0.107) |
| `P12` (`52`, `36`, `0.0173`) | -2.347 | -2.059 (-1.852) | -3.04 | -6.749 (`affine(21*n+22)%26`) | `K=36` homophonic: **0/20** (mean 0.130) |
| `P23` (`52`, `31`, `0.0256`) | -2.430 | -2.127 (-1.883) | -2.09 | -6.235 (`affine(11*n+20)%26`) | `K=31` homophonic: **0/20** (mean 0.141) |
| `P13` (`52`, `33`, `0.0264`) | -2.239 | -2.058 (-1.738) | -1.10 | -6.548 (`affine(3*n+8)%26`) | `K=33` homophonic: **0/20** (mean 0.147) |
| `cont_2digit` (`76`, `53`, `0.0109`) | -2.282 | -2.365 (-2.095) | +0.53 | -7.170 (`affine(9*n+10)%26`) | `K=53` homophonic: **0/20** (mean 0.112) |
| `d1` (`52`, `9`, `0.1192`) | -2.357 | -2.571 (-2.108) | +1.07 | n/a | 10-bucket compressed: **0/20** (mean 0.201) |

Every cardinality-matched substitution test recovers `0/20`: substitution hypotheses are **underdetermined at `N = 52`** without the physical k.k. Interior/Police codebook or additional glossed sibling telegrams in the same key.

## Remaining gaps

- ZAO Opava outgoing cleartext *Konzept* (fond *Zemská vláda slezská v Opavě, Prezidiální spisy*, 6-7 July 1904) and NAD 67 *Präsidial-Einreichungsprotokoll* entry `5971/Pr.` plus glossed sibling telegrams in *Sv. I/1* (`pomůcka č. 874 / ev. č. 875`, `kart. 116-163`) - blocker: needs-physical-access; not digitized online.
- Centrally issued Cisleithanian Interior Ministry 3-digit *Chiffreschlüssel* / *Satzbuch* (`AT-OeStA/AVA Inneres MdI Präs A 39.23`, `A 39.24`, `A 39.37`, `A 39.38`, `A 38.57`) and crownland copies in MZA Brno (`fond B 14`) and NA Prague (`PM`) - blocker: no-key-material; confirmed online with zero digital surrogates.

## Transcription doubts

- `445` (1904 recto, Line 4 group 3, vs. `475` in `research/sweep_2026-12-07_500_opava_telegram/TRANSCRIPTIONS.md`) - read: `445`; checked: image (16x Plate 1), decode (n/a - not deciphered), transcription (Pass A and Pass B agree); both digits 1 and 2 show the writer's closed angular `4` without the top bar or crossed diagonal stem of `7`.
- `Dem Auftrage` vs. `Dem Ansuchen` (1904 verso, Line 1 of Kurrent endorsement) - read: `Dem Auftrage [or Ansuchen] wurde entsprochen, somit Ad acta 11/7 904`; checked: image (16x high-contrast Plate 2), decode (n/a), transcription (tall medial loop fits `Auftrage`; `Ansuchen` noted as paleographic alternative).
- `765` (1915 sibling recto `p. 53`, positions 17 and 27) - read: `765`; checked: image (16x Plate 3 against `2` exemplars `266`/`522` and `7` exemplars `178`/`607`/`073`/`779`), decode (matches repeated *zurück*), transcription (agrees with sweep `TRANSCRIPTIONS.md`).

## Escalation

- [x] siblings: inspected `poctete_si_ZAO_2025-26.pdf` `pp. 50-54`, bundled `sibling_1915.txt`, compared the key with the contemporarily deciphered 7 May 1915 sibling `sign. 1159, kart. 163` (`p = 1.799e-06` distinct, conditional contiguous-bigram `p = 0.00457`), and cross-swept 1880-1918 Central European entries in `catalogue.json` and `targets/`.
- [x] clear-pages: transcribed complete 1904 Kurrent verso (`Dem Auftrage wurde entsprochen, somit Ad acta 11/7 904`; no decipherment) and 1915 verso (`Befolgt / Ad acta / M. Ostrau 8/V 1915`).
- [ ] known-keys: physical archival lookup of `AT-OeStA/AVA Inneres MdI Präs A 39.23`, `A 39.24`, `A 39.37`, `A 39.38`, `A 38.57` (Vienna), ZAO Opava (*Zemská vláda slezská*, NAD 67 `5971/Pr.` & `kart. 116-163`), MZA Brno (`fond B 14`), and NA Prague (`PM`) remains open (`needs-physical-access`).
- [x] print: searched ÖNB ANNO, Czech digital libraries, and Oct-Nov 2025 press interviews; no printed edition or codebook found.
- [x] key-rebuild: tested full triplets, `P12`/`P23`/`P13`, continuous 2-digit pairs, deterministic affine/Gronsfeld shifts, and 10-bucket streams via `reproduce_controls.py` (`0/20` cardinality-matched controls at equal `restarts=2` effort; underdetermined at `N = 52`).
- [x] retry: dual-pass visual transcription, three 16x paleographic plates, and independent sweep-transcription comparison completed across all 52 (1904) and 28 (1915) groups.
