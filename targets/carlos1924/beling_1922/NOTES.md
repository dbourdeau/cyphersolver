# carlos1924/beling_1922: Four 1922 letters of "Charles" (Carlos Moneglia) to Félix Díaz and Guillermo Rosas Jr., February–July 1922 (CEHM-Carso Fondo DCXXI)

Status: **read** since 30 December 2026: `92` of `94` cipher words, four of them from the slip of the time filed with `DCXXI.4.382.1`. By the key alone (`88` of `94` cipher words exact = **`93.6%`** by key alone across all four letters; two letters `100.0%`, one `95.6%`, one `87.1%`; `0` transcription doubts; image-alone key count equals main count `88/94`). All four letters also carry contemporary 1922 archival decipherments in CEHM-Carso Fondo DCXXI: with the handwritten slip on `DCXXI.4.382.1` p. 1 (which gives all four typist-slip holes -> **`31/31`**) and the marginal pencil glosses on `5.528.2` (`45/45`), all `94/94` words are confirmed.

30 December 2026: `DCXXI.4.382.1` set to read by the rule of issue #4889 (words given by a clear copy of the same message count). 31 of 31; all four letters are now read.

- **Archive:** Centro de Estudios de Historia de México Carso (CEHM-Carso), Mexico City, Fondo DCXXI (Archivo de Félix Díaz). An addition to `targets/carlos1924`.
- **Documents:**
  - `DCXXI.4.382.1` (27 February 1922, 3 pp.: p. 1 contemporary handwritten slip; pp. 2–3 typed letter signed `Charles.-`, bare on the scan) — **27/31 words exact (`87.1%`) by key alone** (**31/31 = `100.0%`** with the p. 1 contemporary slip), 179 tokens, 17 runs.
  - `DCXXI.4.402.2` (10 March 1922, 1 p., typed letter signed `CH.-`, marginal pencil glosses) — **9/9 words exact (`100.0%`)**, 57 tokens, 8 runs.
  - `DCXXI.5.528.2` (3 July 1922, 2 pp., typed letter signed `£.-` [using the cipher's `£ = ch` digraph sign for `Ch.-`], marginal pencil glosses on pp. 1–2) — **43/45 words exact (`95.6%`) by key alone** (**45/45 = `100.0%`** with marginal glosses), 236 tokens, 30 runs.
  - `DCXXI.6.539.1` (16 July 1922, 1 p., typed letter signed `£.-` [`Ch.-`] to Guillermo Rosas Jr. / "Willie", marginal/foot pencil glosses) — **9/9 words exact (`100.0%`)**, 43 tokens, 8 runs.
- **Same key as `targets/carlos1924`:** In `DCXXI.4.382.1` p. 3, Charles explicitly introduces this replacement 3×9 homophonic table (*"esperando que habrán llegado á sus manos sin contratiempo y que habrá recibido la nueva clave"*), superseding his earlier Berber 1921 alphabet (`targets/charles1922`). It is the exact same 3×9 table (including `$ = rr`) used in the 1924–1927 letters of Carlos Moneglia in `targets/carlos1924` (`dudout`) and in `targets/carlos1924/letter_1922-03-13` (`DCXXI.4.406.1`). Placed as a subfolder `carlos1924/beling_1922` under `targets/carlos1924`.

[Transcription](transcription.txt) · [key](key.tsv) · [decryption](decryption.txt) · [reading](reading.md) · [English](translation.md) · [sources](sources.tsv) · [solver](derive_key.py) · [control](control.py)

## How the cipher works

A **3×9 homophonic coordinate table** over the 26-letter Spanish alphabet (including `Ñ`, omitting `W`), plus two single-character typewriter digraph signs:

| Row | Tens digits (homophones) | Col 1 (`7`) | Col 2 (`1`) | Col 3 (`9`) | Col 4 (`4`) | Col 5 (`5`) | Col 6 (`3`) | Col 7 (`6`) | Col 8 (`8`) | Col 9 (`2`) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `3, 5, 9` | `a` | `b` | `c` | `d` | `e` | `f` | `g` | `h` | `i` |
| 2 | `2, 7, 8` | `j` | `k` | `l` | `m` | `n` | `ñ` | `o` | `p` | `q` |
| 3 | `1, 4, 6` | `r` | `s` | `t` | `u` | `v` | `x` | `y` | `z` | *(unused)* |

Two typewriter digraph signs occur in these four letters:
- **`$`** (Shift-4) = **`rr`** (4 occurrences: `doctor ibarra`, `ibarra`, `el ferrocarrilero` twice; also recorded in `targets/carlos1924/key.tsv`).
- **`£`** = **`ch`** (newly recorded here: 1 cipher occurrence in `movimiento de michoacan` in `DCXXI.5.528.2` p. 1, and corroborated by Charles's typed signature **`£.-`** [= `Ch.-`] at the close of `DCXXI.5.528.2` p. 2 and `DCXXI.6.539.1` p. 1).

In addition, the full 3×9 grid recovered here confirms `46 = y` (open in `targets/carlos1924`) and corrects `65 = v` (listed as `e` in `targets/carlos1924/key.tsv` from a single slip).

**Worked example (`DCXXI.4.382.1`, p. 2, run `382.p2.02`):**
`54-76-39-19-26-17-32-51-97-$-37`
- `54` -> row 1 (`5`), col 4 (`4`) = **`d`**
- `76` -> row 2 (`7`), col 7 (`6`) = **`o`**
- `39` -> row 1 (`3`), col 3 (`9`) = **`c`**
- `19` -> row 3 (`1`), col 3 (`9`) = **`t`**
- `26` -> row 2 (`2`), col 7 (`6`) = **`o`**
- `17` -> row 3 (`1`), col 1 (`7`) = **`r`**
- `32` -> row 1 (`3`), col 9 (`2`) = **`i`**
- `51` -> row 1 (`5`), col 2 (`1`) = **`b`**
- `97` -> row 1 (`9`), col 1 (`7`) = **`a`**
- `$` -> digraph = **`rr`**
- `37` -> row 1 (`3`), col 1 (`7`) = **`a`**
Result: **`doctor ibarra`**.

## What was happening

In early 1922, agents of General Félix Díaz in exile were attempting to launch a coordinated Felicista uprising across five central-western states (Michoacán, Guanajuato, Jalisco, Guerrero, and the State of Mexico) against President Álvaro Obregón's government.
- On **27 February 1922** (`DCXXI.4.382.1`), the Felicista agent signing himself `"Charles"` reports that the planned rising in **Michoacán and neighboring states** has stalled because the "Machiavellian" **Doctor Ibarra** is angling for a state governorship and secretly conferring with the Carrancista generals **Murguía and Montes** near **León** while intercepting Charles's letters to **Berber**. Charles says **Berber** has 1,500 men ready in **Guanajuato**, intends to march into **Michoacán** around **8 March**, and that the Guadalajara leader **Joaquín Méndez** has likewise pledged support.
- On **10 March 1922** (`DCXXI.4.402.2`), `"CH."` complains that a counter-order from **Don Pablo** has paralyzed the whole movement, praises Berber's second-in-command **Don Francisco López**, and urges action.
- On **3 July 1922** (`DCXXI.5.528.2`), signing `"£.-"` (`Ch.-`, identifying himself on p. 2 as a "foreigner", *extranjero*), he transmits a new clandestine cover address (**Mr. E. del Moral, 506 Soledad St., San Antonio, Texas, for Don Víctor**) provided by **Don Francisco González, the railwayman**, and reports a catastrophic blow: **"el valiente Salvador Álvarez ó Berber"** was killed on **26 May 1922 in Celaya** under the summary *ley fuga*, blaming **Dr. Ibarra** for betraying him and **Don Pablo**'s March counter-orders. He asks Díaz to coordinate arms and a landing (*desembarque*) through **Dr. A. de la Fuente (Toluca)** and supplies a Guadalajara contact address for **Joaquín Méndez** (**Narciso Arias, Angulo 437, Guadalajara**).
- On **16 July 1922** (`DCXXI.6.539.1`), signing `"£.-"` (`Ch.-`), he writes to Guillermo Rosas Jr. ("Willie") asking whether his 10 May letter entrusted to **Don Francisco González** reached Félix Díaz, and repeats the San Antonio cover address.

All historical facts above come directly from the four letters in CEHM-Carso Fondo DCXXI; no claims beyond the documents are made.

## Verification and statistical controls

- **Non-circular ciphertext-only solver (`derive_key.py --check`):** Uses zero cribs and zero period glosses. Exact cosine-similarity partitioning of the nine tens digits `{1..9}` by their unit-frequency distributions recovers the three homophonic tens bands `((1, 4, 6), (2, 7, 8), (3, 5, 9))` identically (sum cosine `8.5343`). Multi-start hill climbing over the 6 row orderings × 9 column units (Spanish 4-grams `es-modern` on deduplicated numeric runs) recovers the exact 3×9 grid `rows=[[3,5,9],[2,7,8],[1,4,6]], cols=[7,1,9,4,5,3,6,8,2]` (`78/78` two-digit codes) at `-3.1716` vs runner-up `-6.2177` (**margin `+3.0461`**).
- **Permutation control (`control.py`):** On 60 deduplicated runs, real score `-3.1416` vs 5,000 random symbol-value permutations (preserving single-letter vs digraph lengths): mean `-9.5625`, sd `0.4263`, max `-7.9783`, **`z = 15.06`**, `p <= 0.00020` (`0/5,000` exceed).
- **Repository validation (`docs/_validate.py`):** `515` read tokens (`0` unread), `70` types (`7.36` tokens/type), `es-modern` order 4: score **`-2.475`**; 200 random keys mean `-7.483` (sd `0.424`, max `-6.347`, **`z = 11.8`**, `p = 0.005`); 6 shuffled refits mean `-3.827` (sd `0.097`, max `-3.746`, **`z = 13.9`**); annealer power `-2.936`. Verdict: **`pass`**.
- **Deterministic replay (`decode.py --check` and `docs/_replay.py`):** Reproduces `decryption.txt` verbatim (`63` runs, `515` tokens); `docs/_replay.py` reports **`88 of 94 words exact (93.6%)`**, `6` marked typist slips, **`0` unmarked**.

## Transcription doubts

- None (`0` doubtful characters). Every digit and digraph sign (`$`, `£`) is crisp typescript verified on full-resolution CEHM scans and zoomed crops. Image-alone exact count (`88/94` = `93.6%`) equals the main count (`88/94` = `93.6%`).

## Remaining gaps

- `e[l]` (`21`=`k` for `29`=`l`), `michoa[c]an` (`51`=`b` for `59`=`c`), `es[t]ados` (`61`=`s` for `69`=`t`), `marz[o]` (omitted `o`) in `DCXXI.4.382.1`, and `san a[n]tonio` (`84`=`m` for `85`=`n`), `[d]r` (`37`=`a` for `34`=`d`) in `DCXXI.5.528.2` - blocker: no-key-material; six single-digit typist slips plainly typed on the unique surviving sheets.

## Escalation

- [x] siblings: extends `targets/carlos1924` (and its 1922 sibling `letter_1922-03-13`, `DCXXI.4.406.1`) with four additional 1922 letters (`4.382.1`, `4.402.2`, `5.528.2`, `6.539.1`) in a dedicated subfolder.
- [x] clear-pages: all 7 pages across the four letters read to the final signature (`Charles.-`, `CH.-`, `£.-`, `£.-`); period glosses and `4.382.1` p. 1 slip inspected.
- [x] known-keys: matches `targets/carlos1924/key.tsv` (3×9 homophonic table + `$=rr`), adds `£=ch`, settles `46=y`, and corrects `65=v`.
- [x] print: checked upstream `targets/`, `catalogue.json`, `research/leads.json`, and open PRs on 29 Dec 2026; none of these four shelfmarks was published in `targets/carlos1924` (HCPortal and Narváez 2019 not checked).
- [x] key-rebuild: zero-crib `derive_key.py` recovers all 78 two-digit codes from ciphertext alone (`+3.0461` margin; 5,000-perm `z = 15.06`; `docs/_validate.py` pass).
- [x] retry: every digit and digraph sign (`$`, `£`) including all six typist slips verified verbatim on full-resolution zoomed crops.
- [n/a] physical: public CEHM-Carso scans are sharp and complete.

## Comparison with contemporary slip and marginal glosses

Per issue #5248, the key-only counts (`88/94 = 93.6%`; `27/31` on `DCXXI.4.382.1`) remain the primary figures, and the contemporary 1922 decipherments on the CEHM scans are recorded alongside them below (compared against the scans after the key-only count — not blind — and not yet checked by a person).

**`DCXXI.4.382.1`, p. 1 contemporary handwritten ink slip (all 17 runs; confirms all 4 typist-slip holes -> `31/31`):**

| Run | Key decode (verbatim) | Key reading | Contemporary slip (p. 1) | Agreement |
|---|---|---|---|---|
| `382.p2.01` | `ekmovimientodemichoabanyessadosvecinos` | `e[l] movimiento de michoa[c]an y es[t]ados vecinos` | `el Movimiento en Michoacan y estados vecinos.-` | confirms 3 holes (`el`, `Michoacan`, `estados`); slip paraphrases `de` as `en` |
| `382.p2.02` | `doctoribarra` | `doctor ibarra` | `Doctor Ibarra` | exact |
| `382.p2.03` | `murguiaymontes` | `murguia y montes` | `Murguia y Montes.` | exact |
| `382.p2.04` | `leon` | `leon` | `Leon` | exact |
| `382.p2.05` | `murguia` | `murguia` | `Murguia` | exact |
| `382.p2.06` | `berber` | `berber` | `Berber` | exact |
| `382.p2.07` | `berber` | `berber` | `Berber` | exact |
| `382.p2.08` | `guanajuato` | `guanajuato` | `Guanajuato` | exact |
| `382.p3.01` | `berber` | `berber` | `Berber` | exact |
| `382.p3.02` | `michoacan` | `michoacan` | `Michoacan` | exact |
| `382.p3.03` | `felicista` | `felicista` | `felixista` | agrees (variant spelling) |
| `382.p3.04` | `berber` | `berber` | `Berber` | exact |
| `382.p3.05` | `berber` | `berber` | `Berber` | exact |
| `382.p3.06` | `ochodemarzproximo` | `ocho de marz[o] proximo` | `8 de Marzo pmo.` | confirms 4th hole (`Marzo`) |
| `382.p3.07` | `tapatiojoaquinmendez` | `tapatio joaquin mendez` | `tapatío, Joaquin Méndez.` | exact |
| `382.p3.08` | `leon` | `leon` | `Leon` *(right column)* | exact |
| `382.p3.09` | `berber` | `berber` | `Berber` *(right column)* | exact |

**Marginal pencil glosses on the remaining three letters:**
- `DCXXI.4.402.2` (p. 1, left margin): contemporary ink/pencil glosses `Pablo`, `movimiento`, `Pablo`, `Berber`, `Berber`, `Pablo`, `Berber`, `Fco. Lopez` agree with all `8` runs (`9/9` words).
- `DCXXI.5.528.2` (pp. 1–2, left margins): contemporary pencil glosses cover all `30` runs (`E. del Moral`, `506 Soledad St`, `Sn Anto Tex`, `Fco Gonzalez`, `el ferrocarrilero`, `movimiento de Michoacan`, `Salvador Alvarez`, `Berber`, `ley fuga`, `Celaya`, `5 Estados`, `Dr Ibarra`, `Dn Pablo`, `Berber`, `Dr A de la Fuente`, `Toluca`, `desembarque`, `Don Joaquin Mendez`, `Narciso Arias`, `Angulo # 437`, `Guadalajara`; p. 2 `Extrangero`, `Dn Pablo`), confirming both typist slips (`san a[n]tonio`, `[d]r`) for `45/45` words.
- `DCXXI.6.539.1` (p. 1, left margin and foot): contemporary pencil glosses `Fco Gonzalez` and `E del Moral 506 Soledad Str. San Antonio Texas Para entregar a Don Victor` agree with all `8` runs (`9/9` words).

## Prior work

- **Contemporary decipherments (1922):** Félix Díaz's office recorded contemporary decipherments on all four letters in CEHM-Carso Fondo DCXXI (handwritten slip on `4.382.1` p. 1; marginal/foot glosses on `4.402.2`, `5.528.2`, and `6.539.1`), credited as `contemporary` in `profile.json`.
- The 3×9 homophonic key (including `$ = rr`) was established in `targets/carlos1924` by Brice Dudout (`dudout`, 8 letters of 1924–1927 plus `letter_1922-03-13` `DCXXI.4.406.1`).
- These four 1922 letters were also noted with the 3-block grid in `research/hunt_2026-12-23/mexico5/held.json` (Daniel Bourdeau's search lane, 23 December 2026; `first_break: false`) without creating a target folder.
- Checked against `targets/carlos1924/`, `catalogue.json`, `research/leads.json`, and open pull requests on 29 December 2026: none of `4.382.1`, `4.402.2`, `5.528.2`, or `6.539.1` had been transcribed or added to `targets/carlos1924/`.
- This subfolder adds the complete verified transcription of all four letters across all 7 pages, documents the newly recorded digraph sign `£ = ch` (in `michoacan` and in the typed signature `£.-` = `Ch.-`), resolves `46 = y` and `65 = v` from the complete 3×9 coordinate grid, provides a zero-crib ciphertext-only grid recovery (`derive_key.py`), 5,000-permutation controls (`control.py`), `docs/_validate.py` pass, and full replayable readings and translations.
- **Not checked:** HCPortal and Narváez (2019). No claim of priority over `targets/carlos1924` or `mexico5/held.json`.

## Images

Public scans on CEHM-Carso's viewer (`visor.cehm.org.mx`, no login). The site footer reads "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.

## Reproducing

```bash
python3 targets/carlos1924/beling_1922/decode.py --check
python3 targets/carlos1924/beling_1922/derive_key.py --check
python3 targets/carlos1924/beling_1922/control.py
python3 docs/_replay.py carlos1924/beling_1922 --check
```
