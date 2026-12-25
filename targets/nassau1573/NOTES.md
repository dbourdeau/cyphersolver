# Count Jan VI of Nassau-Dillenburg to Prince William of Orange, 21 November 1573 (WVO 5549, pp. 1-3, Key A — catalogue 11563)

**License:** All original work in this folder (transcriptions, keys, scripts, readings, translations, and notes) is released under **CC BY 4.0** by Sergio Madrigal Bermúdez (`smadrigalb`, https://github.com/smadrigalb).

**Tools:** Custom Python 3.12 cryptanalysis scripts (mod-*K* periodicity analysis, Early Modern German 4-gram Simulated Annealing trained on Luther/Schlachter Bible + Faust, 1,000-trial Monte Carlo validation, deterministic mechanical replay) with Antigravity / Gemini. All cipher numbers, manuscript corrections, and archival comparisons were verified visually against the Koninklijk Huisarchief / Huygens WVO scans.

Status: in progress (read in part: 74 of 116 cipher words, 63.8%; open words can still be worked on).

## Summary & status

Catalogue #11563 covers two letters from Count Jan VI of Nassau-Dillenburg to his brother Prince William of Orange:
- **WVO 5549** (Dillenburg, 21 November 1573; Koninklijk Huisarchief `A 11/XIV A/5-18`, `https://resources.huygens.knaw.nl/wvo/app/brief?nr=5549`, scan `https://resources.huygens.knaw.nl/media/wvo/images/05000-05999/05549.pdf`).
- **WVO 5551** (Cologne, 17 April 1574; `A 11/XIV A/5-20`).

Halfway through WVO 5549 (on p. 4, left margin), Jan notes in his own hand that he switched back by mistake to the "old cipher" (*alte Ciffer*, Key B — the cipher already in `targets/nassau1574/`):
> *"G. H. nach dem ich mich geirret hab ich die alte ciffer auss vergess alhir widder angefangen und biss zu ende gebraucht, pluribus intentus minor est ad singula sensus."*

Accordingly, WVO 5551 and pages 4–5 of WVO 5549 (Key B) are filed in `targets/nassau1574/`, while **this folder (`targets/nassau1573/`) holds Key A (*verendertte Ciffer*) and pages 1–3 of WVO 5549**.

**Status of WVO 5549 pp. 1–3 (Key A): read in part (work in progress).**
- **Strict word count (`COUNTS.json`, without nulls; unread codes and scribe slips counted as holes):** **74 of 116 cipher words read cleanly by the key alone (63.8%)**, with **42 holes** (34 occurrences of 23 open/probable Key A nomenclator codes + 8 scribe slips).
- **Alphabetic token coverage:** **359/359 (100.0%)** of alphabetic tokens map deterministically under Key A (`537` total cipher tokens = `359` letters + `144` nulls + `34` nomenclator tokens; `393` non-null tokens).

## Image conditions

The PDF scans of WVO 5549 (`05549.pdf`), WVO 5551 (`05551.pdf`), and the sibling WVO letters (`4499`, `4613`, `4614`, `5204`, `5550`, `5552`, `5557`, `5797`, `5798`, `5799`, `5805`, `5808`) are publicly published online by the Huygens Institute (*De correspondentie van Willem van Oranje*, `https://resources.huygens.knaw.nl/wvo/`) from microfilms stamped `COPYRIGHT Koninklijk Huisarchief Den Haag`. Because the scans carry a Koninklijk Huisarchief copyright stamp and lack an open reuse licence, no images or scan crops are committed to git or uploaded to public issues (per `CONTRIBUTING.md`); only links, coordinates, and transcriptions are stored here.

## Key A (*verendertte Ciffer*) — ciphertext-only recovery

Key A (`1–124`) consists of **five blocks of 25 numbers transposed vertically into columns of step `+5`** (24-letter Early Modern German/Latin alphabet without `J`/`V`; `I=J`, `U=V`):

- **Block 0 (`1–24`):** `F = {1,5,10,15,20}`, `G = {2,6,11,16,21}`, `H = {3,7,12,17,22}`, `I = {4,8,13,18,23}`, **nulls `= {9,14,19,24}`**
- **Block 1 (`25–49`):** `P = {25,30,35,40,45}`, `Q = {26,31,36,41,46}`, `R = {27,32,37,42,47}`, `S = {28,33,38,43,48}`, `T = {29,34,39,44,49}`
- **Block 2 (`50–74`):** `A = {50,55,60,65,70}`, `B = {51,56,61,66,71}`, `C = {52,57,62,67,72}`, `D = {53,58,63,68,73}`, `E = {54,59,64,69,74}`
- **Block 3 (`75–99`):** `K = {75,80,85,90,95}`, `L = {76,81,86,91,96}`, `M = {77,82,87,92,97}`, `N = {78,83,88,93,98}`, `O = {79,84,89,94,99}`
- **Block 4 (`100–124`):** `U = {100,105,110,115,120}`, `W = {101,106,111,116,121}`, `X = {102,107,112,117,122}`, `Y = {103,108,113,123}`, `Z = {104,109,114,118,119,124}` (`118 = Z` is confirmed in ink on p. 3 L1 where `119` is struck out and replaced by `118.115` = `ZU`, and again on p. 3 L17 `geSETZt`)
- **Additional nulls:** `125–139`.

**Statistical validation:** Periodicity testing on `1–124` showed strong mod-5 structure (`χ² = 165.0`). A 1,000-trial Monte Carlo control comparing the recovered Key A against 1,000 random 5-homophone block keys under an Early Modern German 4-gram model scored `-12.5702` logP/char vs random `-17.1821 ± 0.2019` (**`z = +22.84 σ`**, beating 1,000/1,000 random keys).

## Why Key A's nomenclator (`140–345`) is kept open

Cross-checking against the contemporary 1573–1574 Key B decipherments in `targets/nassau1574/key.tsv` proves that Key A **does not share Key B's nomenclator**:
- In Key A, `335` clearly denotes money (`Das 335 aus 316 ... ahn XLVIII Franken`, `viel 335`), whereas in Key B `335 = cavallerie/Reuter` and `350 = argent/Geld`.
- In Key A, `201` is a male person (`seiner`, `wan E.G. und 201 beisamen sein wurden`; corroborated as Count Louis of Nassau by p. 4 clear text *"meinen Bruder G. Ludwigen, welcher, wie obengemelt, bewuster sachen halben verreist ist"*), whereas in Key B `201 = Allemagne`.
- In Key A, `316` is clearly France (`in 316 der von Retz ... Franken`, `ausz 316 dasz Strossy`), whereas in Key B `202 = France`.
- In Key A, `140, 142, 146` are active nomenclator codes (rulers), whereas in Key B `121–150` are all nulls.

Only `157` (`probable`: Archbishop-Elector of Cologne, Salentin von Isenburg) is cross-supported both by Jan's continuation in WVO 5550 p. 1 (Key B gloss `"Bischoff zu Cöllen"` over `157`) and by William of Orange's direct reply 11 days later (WVO 5808, 2 Dec 1573, p. 7: *"prenez tousiours bien garde de quel pied marche l'evesque de Colloigne... sa negotiation m'est fort suspect"*). To remain strictly conservative, `157` and all 22 other Key A nomenclator codes are kept `probable`/`open` in `key.tsv` and counted as holes in `COUNTS.json`.

## Paleographic corrections to Groen van Prinsterer (1847, *Supplément* no. 45)

Verified directly on the Koninklijk Huisarchief scan `05549.pdf` (pp. 1–3):
1. **p. 1 L15:** Groen printed `124.135.10.32.55.88.80.en`; on the 250-dpi scan the first token is clearly **`129`** (null, matching `129` in `132.129.335` on the same line), yielding clean `Franken`. Groen also omitted **`340.`** (and interlinear `so`) in `fur dz 340. so zu 291. ge-`.
2. **p. 1 L20:** Groen printed `vert 179.104.94.6.69.93.`; on the 250-dpi scan `179` is clearly **`129`** (null), yielding clean **`vertzogen`** ("departed") and eliminating phantom code `179`.
3. **p. 1 L22:** Groen printed `1111 cl.`; the manuscript clearly writes **`iiiic`** (400) before `138.129.344.`.
4. **p. 1 L23:** Groen split `8.7.64.39.124`; the cipher spells **`87.64.39.124` = `METZ`**.
5. **p. 1 L24:** Groen printed `62.42.132.ey.` → scan shows **`62.42.132.33.ey.`** (`[e]r sey`, scribe slip `62=C` for `64=E`); Groen printed `frü 9.32.` → scan reads **`fu 9.32.`** (`fur`); Groen printed `in 66.120.v.` → scan reads **`in 66.120.r.`** (`Bur[günd]`).
6. **p. 2 L27:** Groen printed `104.100.19. v` → scan shows German Kurrent **`r`** (`zur Sehe`, "at sea").
7. **p. 3 L1:** Scan shows `119` visibly struck out in ink and replaced by **`118.115.137.111.a 43.48.er`** (`zu Wasser`), confirming `118 = Z`.
8. **p. 3 L11:** Groen printed `va 14.49.19.en` → scan clearly reads **`ra 14.49.19.en`** (`zu entraten`).

## Negative check on WVO 5798 and WVO 5799

As suggested on issue #3277, we downloaded WVO 5798 (4 Feb 1573) and WVO 5799 (3 Apr 1573) from Huygens WVO and tested Key A on WVO 5799. **Key A does not decrypt WVO 5799** (nor Key B): WVO 5799 uses a third, earlier 1–120 homophonic key (nulls `125–140`, strong 5-consecutive-block occupancy with zero counts in `1–5, 16–20, 71–75, 81–90, 111–115` and peaks at `96–100` and `116–120`).

## Remaining gaps

- **23 Key A nomenclator codes (34 occurrences):** `140, 142, 146, 157 (probable), 168, 178, 181, 182, 183, 201, 290, 291, 295, 302, 311, 316, 335, 336, 340, 342, 343, 344, 345`. Blocker: `open-codes` / `no-key-material` — no other surviving letter in WVO has yet been found using Key A, and the Key A key sheet is not in the online WVO files (possibly surviving in the Nassau archives at Wiesbaden or The Hague).
- **8 scribe slips / omissions (8 words):** `abgan[g]en` (p1.14, omitted `g`), `vierhun{d}er[t]` (p1.19, `48=S` for `49=T`), `si[ch]` (p1.19, omitted `ch`), `[e]r` (p1.24, `62=C` for `64=E`), `g{e}[z]{ogen}` (p1.25, `115=U` for `114=Z`), `volg[e]n` (p2.15, `63=D` for `64=E`), `ei[n]en` (p2.20, omitted `n`), `[s]ehe{wa}[r]ts` (p2.32, two +1 column slips `34=T` for `33=S` and `43=S` for `42=R`).
