# Count Jan VI of Nassau-Dillenburg to Prince William of Orange, 21 November 1573 (WVO 5549, pp. 1-3, Key A — catalogue 11563)

**License:** Original ciphertext-only recovery, transcription, and scripts in this folder are released under **CC BY 4.0** (scripts **MIT**) by Sergio Madrigal Bermúdez (`smadrigalb`, https://github.com/smadrigalb); archival key-sheet recovery (`HHStAW Abt. 171 Nr. K 569, S. 17–18`), full nomenclator resolution, independent shuffle control (`control.py`), and WVO sibling sweep additions are released under **CC BY 4.0** (scripts **MIT**) by Kosuke Hatai (`hatai`, https://github.com/roiponn).

**Tools:** Custom Python 3.12 cryptanalysis scripts (mod-*K* periodicity analysis, Early Modern German 4-gram Simulated Annealing, repository-lexicon shuffle control `control.py`, deterministic mechanical replay) with Antigravity / Gemini. All cipher numbers, manuscript corrections, and archival key-book entries were verified visually against the Koninklijk Huisarchief / Huygens WVO scans and the Hessisches Hauptstaatsarchiv Wiesbaden (Arcinsys Hessen) scans.

Status: read in part (99 of 116 cipher words = 85.3% by exact key matches alone using original Key A sheet HHStAW Abt. 171 Nr. K 569, S. 17–18; 17 holes = 8 verified scribal slips in ink + 9 occurrences of the 7 uniform `-1` shifted codes `335–345`, marked `[?word]` as inferred because they stand one number higher at `336–346` on S. 18; full key-page transcription in `k569_key_a_pp17_18.txt`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Summary & status

Catalogue #11563 covers two letters from Count Jan VI of Nassau-Dillenburg to his brother Prince William of Orange:
- **WVO 5549** (Dillenburg, 21 November 1573; Koninklijk Huisarchief `A 11/XIV A/5-18`, `https://resources.huygens.knaw.nl/wvo/app/brief?nr=5549`, scan `https://resources.huygens.knaw.nl/media/wvo/images/05000-05999/05549.pdf`).
- **WVO 5551** (Cologne, 17 April 1574; `A 11/XIV A/5-20`).

Halfway through WVO 5549 (on p. 4, left margin), Jan notes in his own hand that he switched back by mistake to the "old cipher" (*alte Ciffer*, Key B — the cipher already in `targets/nassau1574/`):
> *"G. H. nach dem ich mich geirret hab ich die alte ciffer auss vergess alhir widder angefangen und biss zu ende gebraucht, pluribus intentus minor est ad singula sensus."*

Accordingly, WVO 5551 and pages 4–5 of WVO 5549 (Key B) are filed in `targets/nassau1574/`, while **this folder (`targets/nassau1573/`) holds Key A (*verendertte Ciffer*) and pages 1–3 of WVO 5549**.

**Status of WVO 5549 pp. 1–3 (Key A): read in part (16 exact-number nomenclator codes fixed and 7 `-1`-shifted codes marked `[?word]` from original key sheet `HHStAW Abt. 171 Nr. K 569, S. 17–18`).**
- **Strict word count (`COUNTS.json`, without nulls; scribal slips and inferred `-1`-shifted codes counted as holes):** **99 of 116 cipher words read cleanly by exact key matches alone (85.3%)**, with **17 holes** (`8` verified scribal slips/omissions in ink on `05549.pdf` + `9` occurrences of the 7 uniform `-1`-shifted military/supply codes `335–345`, marked `[?word]` in `reading_5549.md` and `probable` in `key.tsv`).
- **Alphabetic & nomenclator token coverage:** **359/359 (100.0%)** of alphabetic tokens and **25/34** exact-number nomenclator tokens (`16` codes `140–316`) are fixed under Key A, with the remaining **9/34** nomenclator tokens (`7` codes `335–345`) corresponding to `S. 18` nos. `336–346` (`537` total cipher tokens = `359` letters + `144` nulls + `34` nomenclator tokens; `393` non-null tokens).

## Image conditions

- **Koninklijk Huisarchief / Huygens WVO scans:** The PDF scans of WVO 5549 (`05549.pdf`), WVO 5551 (`05551.pdf`), and the sibling WVO letters (`4499`, `4502`, `4613–4615`, `5033`, `5204–5205`, `5207–5210`, `5214`, `5219`, `5224`, `5550`, `5552`, `5557`, `5559`, `5575`, `5797–5799`, `5805`, `5808`, `5810–5812`, `7205–7206`, `7208`) are publicly published online by the Huygens Institute (*De correspondentie van Willem van Oranje*, `https://resources.huygens.knaw.nl/wvo/`) from microfilms stamped `COPYRIGHT Koninklijk Huisarchief Den Haag`. Because the scans carry a Koninklijk Huisarchief copyright stamp and lack an open reuse licence, no images or scan crops are committed to git or uploaded to public issues.
- **Hessisches Hauptstaatsarchiv Wiesbaden (`HHStAW`) scans (provenance, access method, date, and terms of use):**
  - **How and when accessed:** On **25 December 2026**, an AI agent (Antigravity / Gemini) located the digitized Dillenburg key books `HHStAW Abt. 171 Nr. K 569`, `Abt. 171 Nr. C 667`, and `Abt. 171 Nr. Z 1807` via Arcinsys Hessen catalog references and downloaded the publicly accessible, unauthenticated JPEG scans directly over HTTPS (`curl`) from the Hessisches Landesarchiv digital image server (`https://digitalisate-he.arcinsys.de/hhstaw/171/...`), then inspected the scans visually with image-reading tools. The contributor (Kosuke Hatai) also opened Arcinsys Hessen (`https://arcinsys.hessen.de/`) in a web browser. No login, paywall, or anti-bot bypass was used.
  - **Terms of use relied on:** Public digitalisates on Arcinsys Hessen are governed by the *Nutzungsordnung des Hessischen Landesarchivs* (Hessisches Archivgesetz / HArchivG) and the German *Informationsweiterverwendungsgesetz* (IWG); no Creative Commons license is assigned to HHStAW scans. Under § 2 Abs. 5 of the *Nutzungsordnung*, scholarly/non-commercial consultation and citation require naming the holding archive (*Hessisches Hauptstaatsarchiv Wiesbaden*) and exact shelfmark (`Abt. 171 Nr. K 569`). Because no open image-redistribution license is granted, **no images or crops are committed to git**; instead, full entry-by-entry text transcriptions of the consulted key pages are provided in `k569_key_a_pp17_18.txt` (S. 17–18) and `targets/nassau1574/k569_key_b_pp11_13_16.txt` (S. 11–13, 16).

## Key A (*verendertte Ciffer*) — ciphertext-only recovery confirmed by original key sheet

Key A (`1–124`) consists of **five blocks of 25 numbers transposed vertically into columns of step `+5`** (24-letter Early Modern German/Latin alphabet without `J`/`V`; `I=J`, `U=V`):

- **Block 0 (`1–24`):** `F = {1,5,10,15,20}`, `G = {2,6,11,16,21}`, `H = {3,7,12,17,22}`, `I = {4,8,13,18,23}`, **nulls `= {9,14,19,24}`**
- **Block 1 (`25–49`):** `P = {25,30,35,40,45}`, `Q = {26,31,36,41,46}`, `R = {27,32,37,42,47}`, `S = {28,33,38,43,48}`, `T = {29,34,39,44,49}`
- **Block 2 (`50–74`):** `A = {50,55,60,65,70}`, `B = {51,56,61,66,71}`, `C = {52,57,62,67,72}`, `D = {53,58,63,68,73}`, `E = {54,59,64,69,74}`
- **Block 3 (`75–99`):** `K = {75,80,85,90,95}`, `L = {76,81,86,91,96}`, `M = {77,82,87,92,97}`, `N = {78,83,88,93,98}`, `O = {79,84,89,94,99}`
- **Block 4 (`100–124`):** `U = {100,105,110,115,120}`, `W = {101,106,111,116,121}`, `X = {102,107,112,117,122}`, `Y = {103,108,113,118*,123}`, `Z = {104,109,114,119,124}` (*on `HHStAW Abt. 171 Nr. K 569, S. 17`, `118 = Y` and `119 = Z`; in WVO 5549, Jan VI's dispatched copy used `118 = Z`, confirmed in ink on p. 3 L1 where `119` is struck out and replaced by `118.115 = ZU`, and again on p. 3 L17 `geSETZt`; `key.tsv` marks `118` with `source = C` to reflect this copy variant).
- **Additional nulls:** `125–139`.

In `key.tsv`, `source` codes denote: `K` = original archival key sheet (`HHStAW Abt. 171 Nr. K 569, S. 17–18`), `C` = ciphertext/context recovery (for `1–124` and `125–139` originally recovered ciphertext-only and subsequently confirmed on `K 569 S. 17`, except `118` noted above), `B` = from block structure (unattested in WVO 5549 pp. 1–3, also confirmed on `K 569 S. 17`).

**Statistical validation:** Periodicity testing on `1–124` showed strong mod-5 structure (`χ² = 178.4` across the five blocks in `control.py`; `χ² = 165.0` in the initial exploratory script). Two independent Monte Carlo controls confirm Key A unambiguously:
- **Repository lexicon shuffle control (`control.py`, `control_out.txt`, seed `5549`, 2,000 trials, cipher-only alphabetic segments `1–124`):** Key A covers **221/359 (61.6%)** alphabetic letters with 4+ letter German words from `lang/lexicons/de.json.gz`, vs. **11.0 ± 6.6** (max 44, **`z = +31.75 σ`**, `0/2000`) for sign-level shuffles and **11.9 ± 8.9** (max 53, **`z = +23.57 σ`**, `0/2000`) for block-preserving 24-letter shuffles.
- **Early Modern German 4-gram control (1,000 trials):** `-12.5702` logP/char vs random `-17.1821 ± 0.2019` (**`z = +22.84 σ`**, beating 1,000/1,000 random keys).

## Original Key A sheet recovered: HHStAW Abt. 171 Nr. K 569, S. 17–18 (Wiesbaden)

A search outside WVO in the digitized Dillenburg chancery key books at the **Hessisches Hauptstaatsarchiv Wiesbaden (`HHStAW`)** (`Abt. 171 Nr. Z 1807`, `C 667`, and `K 569`, publicly available via Arcinsys Hessen `https://digitalisate-he.arcinsys.de/hhstaw/171/k_569/`) located **both** original 1573–1574 Nassau-Orange key sheets:
- **Key B (`nassau1574`) original sheet:** `HHStAW Abt. 171 Nr. K 569, S. 11–13` (and fair copy `S. 16`; full transcription in `targets/nassau1574/k569_key_b_pp11_13_16.txt`; plus an earlier `-20` shifted predecessor on `S. 3–5`). This resolves `271 = Gueldres` and gives `291 = Nurnberg` on `S. 12` (marked `[?Nurnberg]` in `5549_ps`, raising WVO 5549 pp. 4–5 to **48/50 = 96.0%, read**).
- **Key A (`verendertte Ciffer`, `nassau1573`) original sheet:** **`HHStAW Abt. 171 Nr. K 569, S. 17–18`** (`00017.jpg` and `00018.jpg`; complete entry-by-entry transcription in `k569_key_a_pp17_18.txt`).
  - **`1–124` (letters) and `125–139` (nulls) on `S. 17`:** Confirms our ciphertext-only 5×5 step-+5 vertical transposition recovery letter for letter (`1 F, 2 G, 3 H, 4 I, 5 F ... 9 Null ... 124 Z; 125–139 Null`), with the single copy variant `118 = Y` on `S. 17` vs `118 = Z` in WVO 5549 p. 3.
  - **`140–316` (16 nomenclator codes, 25 occurrences) on `S. 17–18` — 100% exact number match:**
    `140 L'Empereur`, `142 le Roy d'Espagne`, `146 le Roy de Dennemarc[k]`, `157 Evesq' de Cologne`, `168 Duc de Baviere` (Albrecht V, explaining *"durch Duc de Baviere und die beckantte alte [Christina of Denmark, Duchess of Lorraine] mit Peter Ochsen"*), `178 Elect: de Saxe`, `181 D. Casimir`, `182 D: Cristoph:`, `183 Land. Wilhelm`, `201 C: Lod: de Nass:`, `290 Allemgne`, `291 Strasburgk`, `295 Franckfurt`, `302 Pfaltz`, `311 Italie` (correcting the earlier Key B analogy `pays` — *"in Italie, Spanien und sonsten"*), `316 France`.
  - **`335–345` (7 military/supply codes, 9 occurrences) on `S. 18` — uniform `-1` shift from `S. 18` nos. `336–346`:**
    Between `316 France` (unshifted) and `335` (shifted by `-1`), `K 569, S. 18` shows a contemporary brace `{` beside `324 Languedoc` / `325 Daulphine` (in the France/England place block `316–335`, ending `335 Norwick`). Consistent with one place entry omitted or merged in the copy sent to Jan VI, the entire military/supply block (`336–346` on `S. 18`) shifts up by exactly `-1` so that `Argent` begins at `335`:
    - `335` (`S. 18` `336`) = **`Argent`** (3×: *"Das Argent aus France"*, *"XLVIII Franken ... dasz Argent"*, *"viel Argent"*)
    - `336` (`S. 18` `337`) = **`Pouldre`** (1×: *"Es ist noch vom Pouldre [Pulver] zu Franckfurt ... furhanden"*, matching neuter/masc. singular *vom*)
    - `340` (`S. 18` `341`) = **`Canons`** (1×: *"dasz Argent fur dz Canons [Geschütz] so zu Strasburgk gelost"*, matching neuter singular *dz* and inland Strasbourg, which rules out `340 Nauires`)
    - `342` (`S. 18` `343`) = **`Harquebousiers`** (`Harq'bousie[rs]`, 1×: paired with `343 Pietons` to travel by water)
    - `343` (`S. 18` `344`) = **`Pietons`** (`pietons`, 1×: paired with `342 Harquebousiers`)
    - `344` (`S. 18` `345`) = **`Reistres`** (1×: *"iiiic Reistres anreigtten"* — 400 horsemen riding in)
    - `345` (`S. 18` `346`) = **`Chevaulx legiers`** (`Cheuaulx leg[iers]`, 1×: *"bisz ahn vierhundert Chevaulx legiers bei sich"* escorting Requesens)

## Paleographic corrections to Groen van Prinsterer (1847, *Supplément* no. 45)

Verified directly on the Koninklijk Huisarchief scan `05549.pdf` (pp. 1–3):
1. **p. 1 L15:** Groen printed `124.135.10.32.55.88.80.en`; on the 250-dpi scan the first token is clearly **`129`** (null, matching `129` in `132.129.335` on the same line), yielding clean `Franken`. Groen also omitted **`340.`** (and interlinear `so`) in `fur dz 340. so zu 291. ge-`.
2. **p. 1 L20:** Groen printed `vert 179.104.94.6.69.93.`; on the 250-dpi scan `179` is clearly **`129`** (null), yielding clean **`vertzogen`** ("departed") and eliminating phantom code `179`.
3. **p. 1 L22:** Groen printed `1111 cl.`; the manuscript clearly writes **`iiiic`** (400) before `138.129.344.`.
4. **p. 1 L23:** Groen split `8.7.64.39.124`; the cipher spells **`87.64.39.124` = `METZ`**.
5. **p. 1 L24:** Groen printed `62.42.132.ey.` → scan shows **`62.42.132.33.ey.`** (`[e]r sey`, scribe slip `62=C` for `64=E`); Groen printed `frü 9.32.` → scan reads **`fu 9.32.`** (`fur`); Groen printed `in 66.120.v.` → scan reads **`in 66.120.r.`** (`Bur[günd]`).
6. **p. 2 L27:** Groen printed `104.100.19. v` → scan shows German Kurrent **`r`** (`zur Sehe`, "at sea").
7. **p. 3 L1:** Scan shows `119` visibly struck out in ink and replaced by **`118.115.137.111.a 43.48.er`** (`zu Wasser`), confirming `118 = Z` in Jan VI's copy.
8. **p. 3 L11:** Groen printed `va 14.49.19.en` → scan clearly reads **`ra 14.49.19.en`** (`zu entraten`).

## Transcription doubts

- 129 (p1.15, p1.20) - read: null (129); checked: image, decode; 250-dpi scan of 05549.pdf shows 129 in both places, correcting Groen's `124` and phantom `179` and yielding clean `Franken` and `vertzogen`.
- 48 (p1.19) - read: hole, vierhun{d}er[t]; checked: image, decode; scan clearly shows `48` (S) where `49` (T) is needed (adjacent column slip).
- 62 (p1.24) - read: hole, [e]r; checked: image, decode; scan clearly shows `62` (C) where `64` (E) is needed.
- 115 (p1.25) - read: hole, g{e}[z]{ogen}; checked: image, decode; scan clearly shows `115` (U) where `114` (Z) is needed (+1 slip).
- 63 (p2.15) - read: hole, volg[e]n; checked: image, decode; scan clearly shows `63` (D) where `64` (E) is needed (-1 slip).
- 34, 43 (p2.32) - read: hole, [s]ehe{wa}[r]ts; checked: image, decode; scan clearly shows `34` (T for `33=S`) and `43` (S for `42=R`), two +1 column slips.
- 118 (p3.01, p3.17) - read: z; checked: image, decode, key sheet; `05549.pdf` p. 3 L1 visibly strikes out `119` and replaces it with `118.115` (`zu`), and p. 3 L17 uses `118` in `ge-setz-t`, documenting a one-entry variant against the Wiesbaden chancery copy `K 569 S. 17` (`118=Y, 119=Z`).

## Negative check on WVO 5798, 5799, and exhaustive 1573–1575 WVO sibling sweep

As suggested on issue #3277, we downloaded WVO 5798 (4 Feb 1573) and WVO 5799 (3 Apr 1573) from Huygens WVO and tested Key A on WVO 5799. **Key A does not decrypt WVO 5799** (nor Key B): WVO 5799 uses a third, earlier 1–120 homophonic key.

An exhaustive sweep of all 54 WVO cipher letters from 1573–1575 (plus 101 Jan van Nassau letters and all 10 `sleutel` hits) and direct scan inspection of 19 additional sibling letters confirms that **WVO 5549 pp. 1–3 is the sole surviving Key A specimen in the online WVO archive**:
- **Reverted to Key B (`nassau1574`, Dec 1573 – Apr 1574):** WVO `5550` (25 Dec 1573), `5810` (6 Jan 1574), `7205` (16 Jan 1574), `7206` (30 Jan 1574), `7208` (21 Feb 1574), `4612–4616` (Mar–Apr 1574), `5811` (13 Apr 1574), `5812` (17/18 Apr 1574, interlinear decipherment), `5551` (17 Apr 1574), `5552` (21 Apr 1574), `5204` (22 Apr 1574), `5205` (28 Apr 1574).
- **Clear/deciphered copies without Key A numerals:** WVO `4502` (23 Nov 1573), `5559` (21 Jun 1574, Jan requesting a key for William's 23 May & 7 June letters), `5575` (31 Jul 1574, deciphered copy marked with overlines), `5033` (19 May 1575).
- **Switched to a new overlined 1–66 French cipher (May 1574 onward):** WVO `5207` (23 May 1574), `5208` (7 Jun 1574), `5209` (24 Jun 1574).

## Remaining gaps

Sixteen Key A nomenclator codes (`140–316`, 25 occurrences) are fixed by exact number match from `HHStAW Abt. 171 Nr. K 569, S. 17–18` (`k569_key_a_pp17_18.txt`). Seventeen holes remain in `COUNTS.json` (`99/116 = 85.3%`):

- 7 military/supply nomenclator codes (`335, 336, 340, 342, 343, 344, 345`; 9 occurrences: `[?Argent]` 3×, `[?Pouldre]`, `[?Canons]`, `[?Harquebousiers]`, `[?Pietons]`, `[?Reistres]`, `[?Chevaulx legiers]`) - blocker: no-key-material; on the Wiesbaden key sheet `K 569, S. 18` these seven entries stand one number higher (`336–346`), consistent with a uniform `-1` offset in Jan VI's dispatched copy after the contemporary brace `{` at `324–325`, but confirming the shift directly requires Jan VI's own dispatched key copy or another Key A letter with a contemporary decipherment.
- 8 scribe slips or omissions in alphabetic cipher words (`abgan[g]en` p1.14, `vierhun{d}er[t]` p1.19, `si[ch]` p1.19, `[e]r` p1.24, `g{e}[z]{ogen}` p1.25, `volg[e]n` p2.15, `ei[n]en` p2.20, `[s]ehe{wa}[r]ts` p2.32) - blocker: needs-physical-access; verified directly in ink on `05549.pdf`, so only an independent contemporary draft or copy (e.g., an undigitized Dillenburg minute) could confirm them without scribal error.

## Escalation

- [x] siblings: all 54 WVO cipher letters of 1573–1575 swept and 19 additional scans checked; no other Key A letter survives online (all Dec 1573–Apr 1574 letters use Key B; May 1574 onward uses an overlined 1–66 cipher).
- [x] clear-pages: no contemporary decipherment exists on `05549.pdf` pp. 1–3; Groen van Prinsterer (1847, *Supplément* no. 45) leaves these passages as unresolved numerals.
- [x] known-keys: original Key A sheet recovered in full at `HHStAW Abt. 171 Nr. K 569, S. 17–18` (and Key B at `S. 11–13`), resolving 16 of the 23 nomenclator codes, the other 7 only as probable (shift of one); `C 667` (140 scans) and `Z 1807` (10 scans) also inspected completely.
- [x] print: Groen van Prinsterer (*Archives*, IV and *Supplément* no. 45) checked and 8 print errors corrected against `05549.pdf`.
- [x] key-rebuild: 1–124 and 125–139 recovered ciphertext-only (`z = +31.75 σ` / `+23.57 σ` in `control.py`) and confirmed letter for letter against `HHStAW Abt. 171 Nr. K 569, S. 17`.
- [x] retry: all 8 scribal slips and all 23 nomenclator entries re-verified visually at high magnification on `05549.pdf` and `K 569, S. 17–18`, plus independent paleographic audit.
