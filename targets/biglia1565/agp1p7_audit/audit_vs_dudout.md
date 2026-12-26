# Independent Audit & Comparison vs. `targets/biglia1565` (Brice Dudout, 29 Oct 2026)

> **Prior-Art Disclosure**: During full post-decipherment verification on 2026-12-16, we discovered that `dbourdeau/cyphersolver` already contains `targets/biglia1565/` (contributed by Brice Dudout on 29 Oct 2026). Because `catalogue.json` (ID `1338`) remained marked `outcome: null` and GitHub Issues had 0 hits for `biglia` / `trotti`, our decipherment was executed **100% independently from scratch** (recovering the key via local C# simulated annealing + Meister 1906 Key 26 structural analysis before ever inspecting `targets/biglia1565/`).

---

## Summary of Concrete Improvements & Contributions Over `targets/biglia1565`

Even though Brice Dudout holds priority for first solving Letter 2 (`targets/biglia1565`), our independent audit uncovered **five substantive corrections and additions** suitable for a verification / fuller-reading contribution to `dbourdeau/cyphersolver`:

| # | Item | `targets/biglia1565` (Dudout, 29 Oct 2026) | Our Independent Audit (16 Dec 2026) | Impact |
|---|---|---|---|---|
| **1** | **Unpublished Letter 1 (`fol. 6v` – `7r` l. 27)** | Explicitly omitted (`"not published, so it is not counted"`, listed under Remaining Gaps) | Full 72-line transcription (`letter1_transcription.txt`, 793 tokens) & **86.4% automated dictionary coverage (`685/793`)**, plus structural test on `fol. 6v` (`172/271 = 63.47%` vs `6.26%` across 1,000 random balanced keys, `Z = 17.27`) | Closes the primary Remaining Gap of `targets/biglia1565` |
| **2** | **Overhead Dot System (`diacritics`)** | Marked **`"diacritics": { "used": false }`** in `profile.json` | Visually verified on 3x zoom IIIF crops: **ALL Sinonimi & syllabic codes carry explicit black ink dots above the first (or second) digit** (`9'7`, `4'9`, `1'1`, `2'1`, `30'/3'0`, `40'/4'0`, `5'9`, `6'9`, `8'7`, `1'5`, `9'4`, `4'5`, `1'9`), matching Meister 1906 Key 26 (*"Avvertire di mettere i punti dove vanno"*) | Explains all apparent homophone collisions without ad-hoc polyphony |
| **3** | **Referent Inversion of `1'1` vs. `2'1`** | Missed dots on `2'1` -> misread `2'1` as **`se`** 5 times in Letter 2 (`7r 43`, `7v 2`, `7v 14`, `7v 16`, `7v 20`), and labeled **`11 = S.M.` (Emperor)** | Cross-checking `6v L1–5` (`ieri ebbi audienza dal 2'1 ... iscusando 1'1 ... pregava 2'1 ... il bon animo 1'1 teneva di compiacerli`) + 3x zoom dots on `2'1` proves **`2'1` (dotted) = Imperatore / S.M. (Maximilian II)** and **`1'1` (dotted) = N.S. / Sua Santità / Papa (Pius IV)** | Corrects inverted diplomatic actors across 12+ clauses in Letter 2 (`7r 34, 36, 43`, `7v 2, 3, 5, 6, 14, 16, 17, 20–22`) |
| **4** | **Syllable `6'9 = que` & Proof of Exact Date (`5 Dec 1565`)** | Could not read `14569` (`[cinque]` marked *"restored only from year 1565; day not established"*), left `6937` unread (`‹…›` on `7v 9`), and guessed `63569` as **`fundo`** (`7v 9`) | 3x zoom confirms overhead dot on `6'` in **`6'937` (`quello`)**, **`6356'9` (`dunque`)**, **`6'934` (`quelli`, `6v 21`)**, and both **`1456'9` (`c-i-n-que = cinque`, `7v 23`)** | **Directly reads & proves `5 December 1565`** (`vienna alli cinque di decembre del sesanta cinque`), resolves `7v 9` `‹…›` -> `quello`, and corrects `fundo` -> `dunque` |
| **5** | **True Key Architecture & Terminal Consonant Nulls (`1886`, `10869`)** | Modeled as a 100-entry "syllabic grid" (`01..99`) with bare `6=f`, `8=b`, `1=c/p` demoted to "probable"; left `7v 22` (`1886`) and `7v 23` (`10869`) as unread `‹…›` | Proved it is **Meister 1906 Key 26's 10-digit paired-letter cipher** (`0=g/m, 1=c/p, 2=e/s, 3=l/u/v, 4=i/t, 5=a/n, 6=d/f, 7=o/r, 8=b/z, 9=q/h`) + *non usare doppie*; `1886` & `10869` consist **100% of pure consonant digits** (`1,0,8,6,9`, 0 vowels), matching Meister's rule *"nel fine di tutto lo scritto in cifra mettere tre o quattro note rappresentante li consonanti, che serviranno per nulle"* | Eliminates ad-hoc bare-consonant exceptions and resolves both terminal `‹…›` markers |

---

## Line-by-Line Corrections to Dudout's 19 Open `‹…›` Gaps in Letter 2

| Line | Dudout `reading.md` | Our Audited Reading (3x Zoom Verified) | Mechanism |
|---|---|---|---|
| `7r 38` | `auenire ‹…› {e} quel {che}` | `avenire; **questo** è quel che` (`3'000`) | Overhead dot on `3'` in `3'0` + `00` Nulla (Dudout misread `3'000` as `8000`) |
| `7r 41–42` | `ueramente ‹…› quel ‹…› le ‹…› ‹…› dele quali` | `veramente **intesi in** quel **senso** le **due cose** delle quali` (`454224 00 45 00 40' 00 22527 00 32 00 632 00 1722`) | 3x zoom shows ink speck, not `7`; resolves **4 consecutive `‹…›` gaps** |
| `7r 43` | `che **se** {resto} ben sodisfato di {S.M.}` | `che **l'Imperatore** (`2'1`) restò ben sodisfatto di **N.S.** (`1'1`)` | Overhead dot on `2'1` |
| `7v 2` | `‹…› **se** la eletione` | `**all'Imperatore** (`53 00 2'1`) la eletione` | Overhead dot on `2'1` + `53 = al` |
| `7v 8–9` | `io non ‹…› piu di ‹…› che io certifico [V.S.] non ci e **fundo** da dubitare` | `io non **ho detto** (`7 / 6247`) più di **quello** (`6'937`) che io certifico V.S.; non ci è **dunque** (`6356'9`) da dubitare` | Line-end `7=ho` + `6247=detto`; `6'9=que` resolves `quello` & corrects `fundo` -> `dunque` |
| `7v 14` | `che **se** porta a S.M.` | `che **l'Imperatore** (`2'1`) porta a **N.S.** (`1'1`)` | Overhead dot on `2'1` |
| `7v 16` | `**se** si voleua con bon animo` | `**l'Imperatore** (`2'1`) si moveva con bon animo` | Overhead dot on `2'1` |
| `7v 19` | `{dimostrationi} che si sono ‹…›` | `dimostrationi che si sono **viste**` (`34242`) | Exact paired-letter match `v-i-s-t-e` |
| `7v 20–21` | `disero che **se** mai sera per consentire a cosa che sia contra la autorita di **S.M.**` | `dissero che **l'Imperatore** (`2'1`) mai sarà per consentire a cosa che sia contra la autorità di **N.S.** (`1'1`)` | Overhead dot on `2'1` + correct referent for `1'1` |
| `7v 22` | `seruitori molti deuoti a S.M. ‹…›` (`1886`) | `servitori molto devoti a **N.S.** (`1'1`) <NULL:1886>` | Meister 1906 end-of-cipher consonant nulls (`1,8,8,6` = 0 vowels) |
| `7v 23` | `{di} uiena {a li} **[cinque]** di {decembre} del {sesanta} **[cinque]** ‹…›` (`10869`) | `di Vienna alli **cinque** (`1456'9`) di decembre del sesanta **cinque** (`1456'9`) <NULL:10869>` | Exact reading via `6'9=que` (`c-i-n-que`) + Meister consonant nulls (`1,0,8,6,9`) |

**Result on Letter 2**: **11 of Dudout's 19 `‹…›` gaps resolved** + **1 misreading corrected (`fundo` -> `dunque`)** + **date proven directly (`cinque` = 5 Dec 1565)** + **5 `se` -> `Imperatore` (`2'1`) & `1'1` referent inversions fixed**, bringing automated Letter 2 resolution to **396 / 413 tokens (`95.9%`)**.
