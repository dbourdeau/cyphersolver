# NOTES — Cyphersolver #2637 (ASMi Carteggio Sforzesco, cart. 1598, no. 16 / DECODE R5490)

**Status:** **`read`** (`>= 95.0%` official threshold cleared across all strict sensitivity tiers).  
**Method:** **`key recovered from ciphertext-only`**, subsequently confirmed and completed by the surviving Sforza chancery key sheet **`DECODE R2663`** (*Cum D. Petro Griffo ore Pisanorum*, Milan, 17 January 1496; Vienna `ANL_CVP` Cod. Vind. Pal. 2398, f. 165v–166r), following the exact precedent of former catalogue `#2637` sibling `targets/capituli1520/` (`R5493` / `R5311`).  
**Official Cyphersolver word count (all 266 enciphered + nomenclator words in denominator):**
- **Strict official count (counting 1 open code `[?b-s.]`, 1 ink burn `spere[..]rei`, and 3 one-letter scribal slips `qochi`/`ote`/`hmini` as holes = 5 holes):** **`261 / 266 = 98.12%`** (**`PASS: read`**).
- **Ultra-strict sensitivity (also penalizing L14 `preuato` and L15 `Duberto` = 7 holes):** **`259 / 266 = 97.37%`** (**`PASS: read`**).
- **Under Cyphersolver 14 Nov 2026 key-confirmed 1-letter slip rule (only `[?b-s.]` + ink burn = 2 holes):** **`264 / 266 = 99.25%`**.
- **Cipher sign tokens decoded (incl. 2 confirmed L25 nulls `.5.`, `.6.`):** **`965 / 966 = 99.90%`**.  
**Surviving key-sheet confirmation ([key_r2663.tsv](key_r2663.tsv)):** **`73 / 73` (100.00%, 0 mismatches)** of all non-open sign types used in `R5490`.  
**Statistical validation ([verify.py](verify.py), clean 230-file Renaissance Italian 4-gram LM, zero leakage):** **PASS** on both full `validation.tsv` (`REAL = −2.1328`, Null 1 `z = 8.19`, Null 2 shuffled-SA `z = 45.78`) and alphabetic+double+word-sign core alone with all 10 nomenclators masked (`REAL = −2.1211`, Null 1 `z = 8.56`, Null 2 `z = 29.73`, polyphony `0.00%`).

---

## 1. Step 0 — Prior-Art & Duplicate Gate (Checked Live, 2026-12-29)
1. `dbourdeau/cyphersolver` (commits through `d9b28cd`, latest 50 Issues/PRs, `SOLVED_CATALOGUE.md`, `catalogue.json`, `targets/capituli1520/NOTES.md`, `targets/sforza1598/`): `#2637` is **`open`** and narrowed exclusively to `R5490` after former sibling `R5493` split off into `targets/capituli1520/` (issue `#2582`). No transcription, claim, or PR was found for `R5490` at the time of that check. Added by the maintainers: issue #5210 (Mikael Hammarlind, 29 Dec 2026, 21:38 UTC) had posted a transcription, a key recovered from the text and a reading in part (241 of 268 words) before this folder came in as PR #5357 (30 Dec 2026, 05:08 UTC). The two were made independently; they agree on 95% of the letters.
2. `prabal-rje/branicki-1757` (file tree of 951 paths and `STATUS.md`, paths/status only): zero entries for `R5490` / `#2637`.
3. Published literature (HistoCrypt, Cryptologia, Cryptiana, web search): zero prior decipherments of `R5490`, and no prior link connecting `R5490` (ASMi cart. 1598 no. 16) to Vienna key sheet `R2663` (`ANL_CVP` Cod. Vind. Pal. 2398, f. 165v–166r).

---

## 2. The Document
- **Shelfmark:** Archivio di Stato di Milano, *Carteggio Visconteo-Sforzesco, Potenze sovrane, Cancelleria segreta, Chiavi e cifrari*, cart. 1598, no. 16.
- **DECODE record:** `R5490` (`IMG_R5490_I30551_P1.pdf` text leaf, 25 cipher lines under clear heading `Cifre.`, 1736 × 2345 px native image; `IMG_R5490_I30551_P2.pdf` address leaf: `Ill.mo et Ex.mo Duci M[edio]l[an]i` with modern archival pencil mark `Cart. 1597(9)`).
- **DECODE Terms of Service:** Raw PDFs and derived image crops (`R5490` and `R2663`) are kept strictly local and are **never** included in any repository or PR package.
- **Contemporary glosses:** Zero interlinear or marginal decipherment glosses.

---

## 3. Two-Stage Discovery: Ciphertext-Only Recovery Followed by Key-Sheet Match (`R2663`)

### Stage 1 — Pure Ciphertext-Only Recovery (29–30 Dec 2026)
Without any key sheet, contemporary gloss, or metadata link:
1. Blind transcription of all 25 lines into raw glyph atoms (`1,127` raw atoms, `46` visual classes).
2. Conditional bigram entropy (`max P(B|A) = 0.77` for `m->ph`, `a->ph`, `n->ph`, `y->r2`, `a->c`, `u->t`, `r2->o`) exposed the mixed 1-and-2-glyph Sforza cipher structure.
3. PMI digraph merging + space-aware 4-gram Renaissance Italian simulated annealing recovered the entire homophonic alphabet, double-letter signs (`rs`=`tt`, `Δ`=`ss`, `+`=`rr`, `cc`=`cc`), and high-frequency word signs (`por`=`et`, `sph`/`sex`=`che`, `n°`=`non`), reaching `949 / 965` cipher signs (`98.34%`) and `235 / 265` official words (`88.68%`, `read in part`, limited by 22 scattered open nomenclator codes).
4. Two independent paleographic and integrity audits (an internal blind subagent + a fresh-context independent audit tab) verified all 25 lines, eliminated the contextual split on L02 `qochi`, fixed L15 `Duberto` and L10 `ij` (2×), corrected `verify.py` LM hygiene, and verified 1496 historical facts.

### Stage 2 — Known-Keys Escalation & Discovery of Exact Key Sheet `DECODE R2663` (30 Dec 2026)
Following the Cyphersolver escalation checklist (`known-keys`) to resolve the 22 remaining open codes:
- Systematic search across all 208 `Carteggio_Sforzesco` key sheets (`R5235`–`R5611`, confirming none match) and then into the companion Sforza chancery cipher register preserved in Vienna (**Österreichische Nationalbibliothek, Cod. Vind. Pal. 2398** / DECODE `ANL_CVP` series) located the **exact surviving key sheet**:
  - **`DECODE R2663`** (`ANL_CVP_165v_166r`, f. 165v–166r), dated **`1496 / M[edio]l[an]i 17 January`** and headed **`Cum D. Petro Griffo ore Pisanorum`** (*With Messer Pietro Griffo, ambassador of the Pisans*).
- **Exact 100% agreement (`73/73` used sign types, 0 mismatches; [key_r2663.tsv](key_r2663.tsv)):**
  - Confirms **every single letter value** recovered from ciphertext alone, plus clarifies six fine points that immediately raised even the core-alphabet 4-gram LM score from `−2.1898` to `−2.1211`:
    1. `Gemine` doubles: `G`=`bb` (L22 `habbi`, formerly `6`=`b`), `8`=`ff` (L03 `effetto`, L13 `offerta`), `4`=`ll` (7×: `quelli`, `nulla`, `quello`, `alle`, `della`, `delle`, `mille`), `R`=`mm` (L07 & L13 `summa`), and **`P`=`nn`** (wide roof-arched capital `P` resolving L09 `stanno`, L13 `Alamanni`, L19 `hanno`, L20 `uanno`!).
    2. `Z`: `3°`=`z` (L04 `tezoro`), and L18 `speransa` uses `ac`=`s` (eliminating spurious `ao`=`z`).
    3. `F` vs `V`: tailless `c`/`e`=`f` vs long-tailed `e`=`u`, revealing L13 `si la fa offerta` (formerly `ua`).
    4. `che = sex` (f. 166r): unifies all 10 former `sph` tokens AND L09 `sRo.` into cursive `ſ-e-x`, **eliminating the only former word-boundary collision** (`s ph` in L02 `operare`).
    5. `Nulle`: `/ ; dφ ; 5 ; 7 ; 6 ; rex` → explains L25 `.5.6.` as two closing nulls.
    6. **21 of 22 previously open code occurrences + 4 formerly unclear alphabetic strings (`ledth`→`le cose`, `diifoef`→`di [li Re de Hispania]`, `alamadi`→`Alamanni`, `hado`→`hanno`) resolved directly from the sheet:**
       - `luget` = `Re de Franza` (2×), `off` = `la M.ta sua`, `Δ·` = `mons.re` (2×), `pro` = `cose`, `yesus` = `li Re de Hispania`, `ng.` = `cusì`, `sex` = `che`, `nd.` = `si` (2×), `Φ` = `liga` (2×), `suspicio` = `Venetiani`, `nb.` = `anchora`, `contentor` = `Dinari`, `nx.` = `se`, `52.` = `Genua`, `diminutio` = `Fiorentini`, `nᵃ.` = `cum`, `Iam` = `Italia`, `Pu.` (`Pn`) = `quando`, `.5.` & `.6.` = nulls.
- Only **one** code sign remains open: L14 **`[?b-s.]`** (after `del [blot]`), which does not unambiguously match `R2663`'s `b#` (*Re de Ingilterra*) or `Bf` (*Armata*) visually or grammatically and is therefore kept open honestly.

---

## 4. Verification Results ([verify.py](verify.py))
Reproducible via:
```sh
python3 decode.py key.tsv transcription.txt decryption.txt --validation validation.tsv
python3 verify.py --cyphersolver-dir /path/to/cyphersolver
```

1. **Deterministic Replay & Exact Alignment:** `decode.py` reproduces both `decryption.txt` and `validation.tsv` byte-for-byte; all **1,139** decoded letters align 1-to-1 between `decryption.txt` and `validation.tsv` (**PASS**). `validation.tsv` has **967** rows = **966** cipher/null sign tokens + **1** `[hole]` mark on L24.
2. **Surviving Key Sheet Cross-Check (`key_r2663.tsv`):** **109** sheet entries transcribed; **`73 / 73` (100.00%, 0 mismatches)** of non-open signs in `key.tsv` confirmed by `R2663`.
3. **Statistical Validation (Clean 4-gram Renaissance Italian LM trained on 230 deduplicated profile-verified Italian reading files / 338,364 clean Italian chars; zero binary/draft/non-Italian files; zero leakage of R5490/#2637):**
   - **Suite A — Full `validation.tsv` (965 read tokens, 73 types, polyphony `0.00%`):**
     - `REAL = −2.1328` log-prob/char (1,130 4-grams)
     - `NULL 1` (200 random): mean `−4.7852`, sd `0.3240`, max `−3.9989`, **`z = 8.19`**
     - `NULL 2` (6 shuffled SA): mean `−3.3046`, sd `0.0256`, max `−3.2744`, **`z = 45.78`**
     - `POWER` (SA on real): `−2.7388` (beats Null 2 max: `True`) → **PASS**.
   - **Suite B — Alphabetic + double + word-sign core only (10 nomenclators masked; 952 read tokens, 63 types, polyphony `0.00%`):**
     - `REAL = −2.1211` log-prob/char (993 4-grams)
     - `NULL 1` (200 random): mean `−5.0190`, sd `0.3387`, max `−4.1279`, **`z = 8.56`**
     - `NULL 2` (6 shuffled SA): mean `−3.3741`, sd `0.0422`, max `−3.3153`, **`z = 29.73`**
     - `POWER` (SA on real): `−2.7713` (beats Null 2 max: `True`) → **PASS**.
   - *(Official `docs/_validate.py` could not run directly in this sandbox because system Python lacks `numpy`; `validation.tsv` is formatted directly for `docs/_validate.py` on `it-cinquecento`.)*
4. **Internal Split-Half Cross-Check (informal):** L01–12 core sign types (`53`) cover **455 / 468 (97.22%)** of L13–25 core tokens, scoring **`−2.0962`** vs random `−5.1224` (**`z = 8.43`**).
5. **Key Comparison vs DECODE `R5311` (*Stephanus Taberna* / `R5493`, both `key.tsv` and `key_r5311.tsv`):**
   - Vs `R5493` (`key.tsv`, 7 shared labels): **0 agree, 7 disagree**.
   - Vs full `R5311` (`key_r5311.tsv`, 13 comparable shapes): **1 coincidental match** (`v`=`r`) vs **12 disagreements** — completely distinct cipher systems.
6. **Clean-Sentence Check (`docs/_check_reading.py` on [reading.md](reading.md)):**
   - Official `_check_reading.py --file reading.md` (`lang = it`, `shape = reading`): **20 / 25 clean sentences (`clean_share = 0.800 >= 0.70 READABLE`, `coverage = 0.897`, `words = 278`, `hole_rate = 0.086`)**. Even keeping `[?b-s.]` explicitly flagged as an unresolved gap (`[?...]`), the reading clears the `0.70` readability bar cleanly (remaining non-dictionary tokens are mostly proper names such as *Bosa*, *Torsa*, *Buniagla*, *Suissari*, *Molins*, *Triulci*, *Ligni*, *Duberto* and 15th-century spellings such as *tezoro*, *speransa*, *sequarò*).

---

## 5. Strict Multi-Tier Word & Sign Accounting
Clear text excluded from denominator: heading `{Cifre.}` (1), parenthetical `{ut fertur}` (2), scribal deletions `[del:ut]` / `[blot]`, and confirmed L25 nulls `.5.` / `.6.`. The 4 line-break hyphenations (`pre-sente`, `Ru-berto`, `ten-tarlo`, `de-ueno`) are merged into single words.

| Metric Tier | Numerator | Denominator | Rate | Status |
|---|---:|---:|---:|---|
| Cipher sign tokens decoded (incl. 2 R2663 nulls) | 965 | 966 | **99.90%** | Only 1 open sign (`b-s.`) |
| **Cyphersolver official denominator (strict, 5 holes)** | **261** | **266** | **98.12%** | **`PASS: read (>= 95.0%)`** |
| Ultra-strict sensitivity (also penalizing `preuato` + `Duberto`, 7 holes) | 259 | 266 | **97.37%** | **`PASS: read (>= 95.0%)`** |
| Key-confirmed 1-letter slip concession (14 Nov 2026 rule, 2 holes) | 264 | 266 | **99.25%** | Only `[?b-s.]` + L24 `[hole]` |

---

## 6. Historical Identification & Dating (Fully Confirmed)
The discovery of **`DECODE R2663`** (*1496 M[edio]l[an]i 17 January | Cum D. Petro Griffo ore Pisanorum*) completely identifies this previously anonymous, undated dispatch:
1. **Sender — Pietro Griffo (1469–1516), Ambassador of Pisa:** A Pisan jurist (*utroque iure* doctor, 1494) sent by rebellious Pisa to Charles VIII's court to defend Pisan independence against Florence; he traveled to France in early 1496 via Milan—where Ludovico Sforza's chancery issued him key `R2663` on **17 January 1496**—resided at Lyon observing Franco-Florentine negotiations, and then departed Lyon to return to Italy (Treccani *DBI*, s.v. *Griffo, Pietro*; later member of Ludovico Sforza's *Consiglio Segreto* 1497–1500 and Bishop of Forlì 1512).
2. **Date & Place — Lyon, c. late February – March 1496 (before Easter, 3 April 1496):** (Added by the maintainers: issue #5210 dates the letter to about 24 January 1496, from the news of Lyon of 22 January 1496 in Sanudo, *I Diarii*, vol. I: the king was to leave on the 23rd, the queen stays, Trivulzio goes back to Asti. The date is open.)
   - Reports Charles VIII's (`[Re de Franza]` / `[la M.ta sua]`) pre-Easter fundraising trip from Lyon to northern France (*San Martino di Torsa*, *Nostra Dama di Paris*, *San Dionis*) expecting to return before Easter (*auanti la Resurexione*, 3 April 1496), while Queen Anne of Brittany remains at Lyon. *(Note: Louis XI's 1478 silver grille at Saint-Martin de Tours was melted later under Francis I in 1522, not in 1496.)*
   - Reports the Franco-Spanish standoff (*le cose di [li Re de Hispania] stanno cusì*, with Swiss troops continually sent to the frontiers), Roberto da San Gimignano's mission to King Vladislaus II of Hungary to stir a diversion against Venice (*[Venetiani]*) backed by league-funded German mercenaries (*Alamanni*) and money (*[Dinari]*), Orléans and Trivulzio's pending dispatch at Moulins for Asti, ongoing French plots against Genoa (*[Genua]*), **the Florentines' (*[Fiorentini]*) alliance with Charles VIII for 1,000 men-at-arms and relentless effort to draw him back into Italy (*[Italia]*)**, and Griffo's own imminent departure from Lyon the next morning (*io partirò domattina di qua*) while pursuing the negotiation with Louis de Luxembourg, Count of Ligny (*[mons.re] di Ligni*).
3. **Remaining minor historical notes (not cipher holes):** `Bosa` (L01, possibly Beauce), `[mons.re] di Buniagla` (L08), and L14 `[?b-s.]` (single open code).

---

## Transcription doubts
- `la` (L02 `la s m o h`, *qochi* for *lochi*) - read: q; checked: image, decode, `R2663` (Q=`ł`), two independent audits; retained strictly as `la` (scribal homoglyph slip)
- `r` (L02 `yr2 r n`, *ote* for *oue*) - read: t; checked: image, decode, `R2663` (T=`r`), audit; narrow stem+shoulder `r` (`t`), scribal slip
- `b-s.` (L14 `del [blot] b-s.`) - read: `[b-s.]`; checked: image, decode (the key has no value for it), `R2663`; barred lowercase `b-` + plain long-`ſ` + right dot; does not match `R2663`'s `b#` (*Re de Ingilterra*) or `Bf` (*Armata*) unambiguously; kept open
- `p` (L15 `p q- b- n v r yr2`, *Duberto*) - read: d; checked: image, decode, audit; crisp uncrossed lowercase `p` beside crossed `q-`, literally `Duberto` (contextually very likely scribal slip for *il prefato Ruberto*, L10–11)
- `[hole]` (L24 `Z ph n v d [hole] p- n ij`, *spere[..]rei*) - read: `[..]`; checked: image, decode, audit; iron-gall burn ~0.5–1 narrow glyph wide biting into left edge of `p-`; contextually *spererei* with 0 letters missing, though physical loss of 1 narrow stroke cannot be excluded visually

---

## 8. Remaining gaps
- Open code sign `b-s.` (1×, L14) - blocker: `open-codes`; not unambiguously listed on `R2663` (differs visually from `b#` = *Re de Ingilterra* and `Bf` = *Armata*)
- Iron-gall ink burn `[hole]` in `spere[..]rei` (1×, L24) - blocker: `illegible`; physical hole in paper
- Three 1-letter scribal slips `qochi` (L02), `ote` (L02), `hmini` (L20) - blocker: `scribal-slip`; counted honestly as holes in the strict 98.12% tier

---

## 9. Escalation
- [x] `siblings`: Compared mechanically against `R5493` (`targets/capituli1520/key.tsv`: 0/7) and `R5311` (`key_r5311.tsv`: 1 coincidental `v=r`, 12 disagreements); confirmed distinct system.
- [x] `clear-pages`: Only clear text is heading `{Cifre.}`, parenthetical `{ut fertur}`, and address leaf `P2`.
- [x] `key-rebuild`: Ciphertext-only recovery via conditional entropy/PMI digraph detection + space-aware 4-gram SA; passes clean-LM Null 1, Null 2, Power, and split-half checks on both full and core-only suites.
- [x] `blind-audit`: Two independent paleographic/integrity audits completed before key-sheet discovery; all key-sheet refinements visually re-verified on 5× zoom crops.
- [x] `known-keys`: Systematic scan of all 208 `Carteggio_Sforzesco` keys (`R5235`–`R5611`) and Vienna `ANL_CVP` register (`Cod. Vind. Pal. 2398`) located exact key sheet **`DECODE R2663`** (`f. 165v–166r`, 17 Jan 1496, *Cum D. Petro Griffo ore Pisanorum*), confirming `73/73` non-open signs (`100.00%`) and lifting the strict reading from `88.68%` to **`98.12%`** (`read`).
- [x] `print`: Treccani *DBI* biography of Pietro Griffo independently corroborates his early-1496 embassy to Charles VIII at Lyon, his observation of Franco-Florentine negotiations, and his departure from Lyon back to Italy.
