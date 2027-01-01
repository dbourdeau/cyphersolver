# aliprandis1473: Pietro de Aliprandis to the Duke of Milan, Ghent, 12 February [1473?] (ASMi cart. 1598, no. 38; DECODE R5512; catalogue 2638, Family K)

Status: read in part, open avenues. Decoded in part with a sibling key: **316 of 377 words (83.8%) by the strict count**, above the 80% threshold for `read in part, open avenues` (22 Dec 2026 blind sign-by-sign audit of R5512 P1). Prior baseline (review of PR #2987, 21 Dec 2026): **302 of 379 words (79.7%)** by the strict count, under 80%, with contributor's count (braces included) at 348 of 379 (91.8%). The strict count takes only the slots that agree unmarked with the unedited mechanical output (`r5512_decryption_v2.txt`); corrected, supplied, and `[b/h]`-unresolved words, printed in braces in `reading.md`, count as holes. What would move it further: resolving the homographic loop `O = [b/h]` (39 words), the remaining damaged/unclear ink slots, and the 14 unexpanded nomenclator code-groups (`[Lxxxx]`, `[80]` × 8, `[20]`, `[70]` × 3, `[90]`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributor's count (contributed, [issue #2736](https://github.com/dbourdeau/cyphersolver/issues/2736), follow-up to [#2699](https://github.com/dbourdeau/cyphersolver/issues/2699)). Of **391** word slots in `slots.tsv`, **12** are certain unexpanded nomenclator code-groups (`[Lxxxx]`, `[80]` × 7, `[20]`, `[70]` × 2, `[90]`), **31** remain open holes (23 unclear/non-word slots including *apreoia* and *becho*, plus 8 `?`-marked bracketed groups), and **348** are read slots (**`348/379 = 91.8%`** excluding the 12 certain code-groups; **`348/391 = 89.0%`** across all 391 slots). The plain date numeral **`[22]`** (line 6, *"a li [22] del messe"*) is **not** counted as a nomenclator code-group.

Sibling Family K records **R5511** and **R5513** (decoded from ciphertext-only by `prabal-rje` in [PR #825](https://github.com/dbourdeau/cyphersolver/pull/825)) remain untouched in `targets/sforza1598/outside_prabal-rje_2026-11-19/` as `decoded, not read`, following the precedent for `genova1458`, `montefeltro1458`, `bonus1453`, `nicolobologna1472`, and `gradi1461`.

## Documents

- **P1 (cipher, 20 lines, 391 slots):** Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, no. 38 ([DECODE R5512](https://de-crypt.org/decrypt-web/RecordsView/5512), image I30581, pencil number `57`).
- **P2 (clear address wrapper, not cipher):** Same DECODE record I30581, pencil number `58`, bearing a seal and a cart. 1597 (29) note:
  ```text
  Dño Cicho Simonete a Roma
  oratori in campo de flore
  ppe messer Firman
  ```
  (*Domino Cicco Simonetta, in Rome, the orator in Campo de' Fiori, by messer Firman.*) Because P1 and P2 carry separate pencil numbers (`57` and `58`), the shared DECODE record does not by itself place Cicco Simonetta in Rome on the date of P1.
- No DECODE image is reproduced in this repository.

## Files

- `r5512_signs.txt`: original working 20-line sign stream from PR #2987 (kept untouched for prior replay; 391 slots).
- `transcription_r5512_fresh_kuba.txt`: fresh blind 20-line sign-by-sign transcription of R5512 P1 (LF endings, protected by `targets/aliprandis1473/.gitattributes` `-text`; LF SHA-256 `6ec49f463f6578bda3e037883e3d4221ffe3494403dcffdcb74f590a289ccea3`).
- `r5512_signs_v2.txt`: revised 20-line sign stream incorporating 9 raw-ink updates verified on 5× native-JPEG crops (391 slots; 14 certain unexpanded code-groups).
- `key.tsv`: 20-label working key table crediting `prabal-rje` (PR #825) for the Family K values and `KubaFracek` for `K = p` (`AP AP -> p`).
- `decode.py`: deterministic replay script verifying `key.tsv` on `r5512_signs.txt` → `r5512_decryption.txt` (default) and `r5512_signs_v2.txt` → `r5512_decryption_v2.txt` (`--v2`) (both 20 lines, 391 slots, 0 mismatch).
- `r5512_decryption.txt`: original unedited mechanical decode (PR #2987, untouched).
- `r5512_decryption_v2.txt`: revised unedited mechanical decode (22 Dec 2026; preserving `[...]` groups and `O = [b/h]`).
- `slots.tsv`: original PR #2987 per-slot index (line, position, signs, mechanical decode, flags; untouched).
- `r5511_ap_checks.tsv`: image-check coordinates and observations for all 10 `AP` / `AF AK` (`er`) sites in R5511 (`1810 × 1275` embedded image, top-left origin).
- `reading.md`: coherent Italian reading (lines 01–20) with editorial braces `{...}` and unexpanded brackets `[...]`.
- `translation.md`: full English translation (lines 01–20).
- `WORKLOG.md`: dated work log from local draft through PR assembly and 22 Dec 2026 blind sign audit.
- `profile.json`: machine-readable target profile (prior PR #2987 `reading_review` preserved untouched for maintainer re-review).

## Provenance of `K1.letters`

The working transcription and word boundaries were reconstructed with an earlier local draft, `HistoricalCiphers/scratch/e45/K1.letters`, in view. Inspection of local filesystem timestamps in `scratch/e45/` shows:

- `17 Dec 2026 18:48:44` — `crop.py`
- `17 Dec 2026 18:49:41` — `D1.txt`, `sol.py`
- `17 Dec 2026 18:53:40` — `z.py`
- `17 Dec 2026 18:54:09` — `D2.txt`
- `17 Dec 2026 18:58:21` — `K1.letters` (55 working lines across R5511, R5512, and R5513)

**Zero CSP Milan borrowing.** `K1.letters` shows no trace of having consulted *Calendar of State Papers, Milan*, vol. 1 (1912), no. 245 or the Borgogna copy:
- It writes `parlamento` (not CSP's *parentato*), `iruxela` (not CSP's *Rudella*), `apresia` (where CSP summarises "preparations for war"), `strache` and `hecho` (absent from CSP), `cleueo` (omitted in CSP), `alipandis` (missing `r`), `silice` (postscript omitted in CSP), and keeps `[Lxxxx]`, `[M]`, `[Lxx]`, `[Lx]`, `[20]`, `[90]`, and `{DC}` unexpanded (never naming France, Pope, Venetians, Florentines, Bourbon, or 600,000).
- It **cannot be ruled out** that the session consulted `prabal-rje`'s already-published [PR #825](https://github.com/dbourdeau/cyphersolver/pull/825) decodes of R5511 and R5513. No blind transcription or independent first-break claim is made here.

## Credit and the R5511 `AP AP -> p` correction

- **Family K key:** credited to **Prabal Gupta (`prabal-rje`)**, who recovered it from the ciphertext alone on R5511 and R5513 ([PR #825](https://github.com/dbourdeau/cyphersolver/pull/825)).
- **R5512 reading and `p` sign correction:** credited to **Jakub Frąckiewicz (`KubaFracek`)**, who proposed reading the paired c-shaped strokes (`AP AP` in prabal-rje's R5511 notation; `K` in `key.tsv`) as a single **`p`**.
  - On R5511 C17, `AI AS AB AP AP AK AI AJ AC AL AM` yields *alissrandum* under PR #825's published values; reading `AP AP` as `p` (retaining `AK = r`) yields **`aliprandum`**.
  - On R5512 line 19, a barred short stroke (`R = r`) follows the paired c-shaped stroke, yielding *de aliprandis*.
  - Of 32 `AP` labels in prabal-rje's R5511 file, there are **11 pairs** and **10 singles** (all 10 sites before `AF AK` = `er` are logged in `r5511_ap_checks.tsv`; both C09.42 and C16.01 show two low curves despite being labelled once vs twice, so a blind global text substitution would be unsafe).
  - The maintainer review (20 Dec 2026) confirmed the 11 `AP AP` pairs and 10 singles on R5511, the exact 391-slot replay, the 89/302 mark counts, and lines 1–3 and 19–20 on the DECODE image.

## Reconciliation of bracketed numerals (`13` vs `14`) and slot counts

There are **21 bracketed groups** in `r5512_signs.txt`:

- **14 Arabic numerals:** `[80]` × 7 (L02, L03, L05, L09, L11, L17, L20), `[80?]` (L04), `[70]` × 2 (L11, L15), `[70?]` (L05), `[22]` (L06), `[20]` (L10), `[90]` (L15).
- **6 Roman numerals:** `[Lxxxx]` (L01), `[M?]` (L08), `[Lxx?]` × 2 (L08, L13), `[Lx?]` (L13), `[DC?]` (L15).
- **1 unread group:** `[?]` (L20).

Split by certainty in `slots.tsv`:

- **13 unambiguous groups** (no `?`): `[Lxxxx]`, `[80]` × 7, `[22]`, `[20]`, `[70]` × 2, `[90]`. This is why the earlier `exp49_r5512/count.py` reported `13` number-codes (it filtered `flags == {"group"}`).
- **8 uncertain groups** (carrying `?`, counted in the 31 holes): `[80?]`, `[70?]`, `[M?]`, `[Lxx?]` × 2, `[Lx?]`, `[DC?]`, `[?]`.

Reclassifying **`[22]`** (L06.14, *"a li [22] del messe"*) as a **plain date numeral** rather than a nomenclator code-group yields (contributor's count; the strict count is 302 read, 77 holes, of 379):

| Category | Earlier (`[22]` as code) | Revised (`[22]` as date) |
| --- | ---: | ---: |
| Read slots | 347 | **348** |
| Certain unexpanded code-groups | 13 | **12** |
| Open holes (incl. 8 `?` groups, *apreoia*, *becho*) | 31 | **31** |
| Share excluding certain codes | `347/378 = 91.8%` | **`348/379 = 91.8%`** |
| Share of all 391 slots | `347/391 = 88.7%` | **`348/391 = 89.0%`** |

In the PR #2987 baseline (`r5512_decryption.txt`), 89 tokens carried `{...}` or `[...]` editorial marks and 302 agreed unmarked (`302/379 = 79.7%`). Following the 22 Dec 2026 blind sign-by-sign audit below (`r5512_decryption_v2.txt`), 316 of 377 non-code slots agree unmarked (`316/377 = 83.8%`, 61 strict holes, 14 certain code-groups), the share now recorded in `profile.json`. Most remaining braced holes are still the unresolved `b/h` loop sign (`O`, 39 words: *che*, *Gheler*, etc.).

## External collation: *CSP Milan*, vol. 1 (1912), no. 245

Maintainer review (20 Dec 2026) located a calendared copy of this letter: **Allen B. Hinds (ed.), *Calendar of State Papers and Manuscripts in the Archives and Collections of Milan, 1385–1618*, vol. 1 (London: HMSO, 1912), no. 245, pp. 172–173** ([British History Online](https://www.british-history.ac.uk/cal-state-papers/milan/1385-1618/pp172-177)), from *ASMi, Potenze Estere, Borgogna*, dated `[1473.] Feb. 12.`, Ghent.

These identifications are kept **strictly separate** as external calendar glosses and are **not** silently back-edited into `r5512_decryption.txt` or `reading.md` (one of them, *Easterlings*, is used in `translation.md` line 11 and marked there as a gloss):

- **Confirmations:**
  - Date & signer: Ghent, 12 February 1473, Pietro Aliprando to Galeazzo Maria Sforza.
  - `[80]` = **Duke of Burgundy** (Charles the Bold); `[70]` = **King of England** (Edward IV); `[Lxxxx]` = King of France; `[M?]` = Pope; `[Lxx?]` = Venetians; `[Lx?]` = Florentines; `[20]` = Bourbon; `[DC?]` = 600[,000] ducats.
  - Line 11 **`astorlini`** = **Easterlings** (Hanseatic merchants); CSP fn. 4 cites the commission of 20 Dec 1472 (*Fœdera*, vol. 5, pt. 3, p. 25) to treat for peace with the Governors of the Hanse.
  - Line 19 date *12 February 1473* also accords with Arnold of Egmond's death (23 Feb 1473 in *Deutsche Biographie*; 24 Feb in CSP fn. 1) and Charles the Bold's itinerary (Zierikzee 19–22 Feb 1473, Brussels 2–27 March per CSP fn. 3 / Commines).
- **Line-by-line divergences (R5512 cipher vs CSP Milan no. 245 / Borgogna copy):**
  1. **L05 `parlamento` vs `parentato`:** R5512 reads `KvR8v659LZ` = *parlamento* ("for the assembly"), whereas CSP quotes the Borgogna copy verbatim: *"per lo **parentato** che renovato"*.
  2. **L06 `iru?ela` vs `Rudella`:** R5512 reads `3R:?58v` = *iru?ela* (our draft had guessed *Bruxela?*), whereas CSP gives **"Rudella"** (CSP fn. 3 notes Charles was at Zierikzee on 22 Feb 1473).
  3. **L05 `apreoia`:** R5512's working stream gives `vKR5Z3v` = *apreoia* before *guerra* (unintelligible as written); CSP summarises *"is also making preparations for war"*.
  4. **L06 `a li populi`:** R5512 leaves *"a li populi"* unqualified before *"In ielandia se ritrova"*; CSP merges the two as *"asks for money from the people of Zeeland"*.
  5. **L08 `in rota`:** R5512 reads *"sono in rota"*; CSP renders literally *"are **on the wheel**"*.
  6. **L09–L11 `becho` / `strache`:** R5512 reads *"discordia fra li [b/h]ec[b/h]o"* and *"e li prete sono stra?e"*; CSP paraphrases *"disputes will break out, as the Ambassador of Bourbon here does not act in harmony with Antonio de Legnano ... Thus a coolness has arisen, and the various parties are torn asunder"*, omitting any explicit match for *prete* / *strache* or *becho*.
  7. **L15 `[90]`:** R5512 has a separate code-group **`[90]`** (*"[90] domanda a questi partie piu de [DC?] milia ducati per guerra"*); CSP reads ***"The Duke of Burgundy*** *is demanding of this country more than 600,000 ducats for war"* (either merging `[90]` into Charles or reflecting a difference in the Borgogna copy).
  8. **L16–L20 omitted in CSP Milan no. 245:** CSP ends at *"He will be at Brussels within ten days to receive the reply of the estates. Ghent, the 12th February."* It omits L16b (*Lo resto lasai dal duca de cleue?*), L17 (two new cardinals and Cardinal of San Marco as legate), L18 (closing salutation, *doi mesi mandati*), L19 (*Poi la partita del cavalaro*, signature *Petrum de Aliprandis*), and L20 (postscript: galleys in the port of *Silice* for `[80]`'s safety).

Note: the physical **ASMi, Potenze Estere, Borgogna** manuscript behind CSP Milan no. 245 has not been examined directly here; collation is against the printed Hinds summary on British History Online.

## Transcription doubts

- `O` (`[b/h]`, 41 occurrences in 39 words incl. L11.10 `hLRv1O5`) — read: unresolved `[b/h]` in `r5512_decryption_v2.txt`; checked: image, decode, transcription; 5× native-JPEG comparison of 12 expected-`b` vs 12 expected-`h` sites found no systematic rightward bar separating `b` from `h` (retracting the tentative EXP49 hypothesis), and blind transcription `transcription_r5512_fresh_kuba.txt` writes the same oval `o` for both, so all 39 words remain braced holes.
- `vKR5Z3v` (*apreoia*, L05.19) — read: `apreoia` (`{apreoia?}`, open hole); checked: image, decode, transcription; blind transcription `rari533i` and 5× crop confirm the medial strokes are unclear/aberrant (where *CSP Milan* no. 245 summarises "making preparations for war"); kept strictly as a hole.
- `O51OZ` (*[b/h]ec[b/h]o*, L09.19) — read: `[b/h]ec[b/h]o` (`{…}`, open hole); checked: image, decode, transcription; blind transcription gives `o51o3` (same loop `o` twice); unintelligible under both `b/h` choices and absent from *CSP Milan* no. 245.
- `3R:?58v` (*iru?ela*, L06.19) — read: `iru?ela` (`{Bruxela?}`, open hole); checked: image, decode, transcription; 5× crop and blind transcription (`3i:?58r`) show a dark ink blot over the medial sign; *CSP Milan* no. 245 reads *Rudella*; kept strictly as a hole.
- `hLRv1O5` (*strac[b/h]e*, L11.10; formerly `hLRv?5`) — read: `strac[b/h]e` (`{strache}`, open `[b/h]` hole); checked: image, decode, transcription; 5× crop and blind transcription (`hri1o5`) show clear `1` + loop `O` before `5`, settling the sign shape while leaving `O = [b/h]` unresolved as a hole.
- `KvR8v659LZ` (*parlamento*, L05.06) — read: `parlamento` (settled); checked: image, decode, transcription; 5× native-JPEG crop confirms crisp `6` (`m`, not `t`), proving an authentic divergence from the Borgogna copy's *parentato* in *CSP Milan* no. 245.
- `Z?93` (*o?ni*, L08.17) — read: `o?ni` (`{omni?}`, open hole); checked: image, decode, transcription; blind transcription `Z?93` and 5× crop show a small black ink speck over the middle sign (`6` loop protrudes below, parallel to settled L12.16 `Z693` = `omni`); kept strictly as a hole.
- `25OR:vR33` (*ge[b/h]ruarii*, L19.10) — read: `ge[b/h]ruarii` (`{gebruarii?}`, open `[b/h]` hole); checked: image, decode, transcription; blind transcription (`25oi:.ui33`) and 5× crop confirm initial `2` (`g`) and loop `O`; interpreted contextually as *februarii* and kept as a hole.
- `K?LR:6` (*p?trum*, L19.13) — read: `p?trum` (`{Petrum}`, open hole); checked: image, decode, transcription; blind transcription (`nn?i:.6`) and 5× crop show a heavy dark overwrite/correction after `K`; kept strictly as a hole.
- `185:5?` (*cleue?*, L16.22) — read: `cleue?` (`{Cleve?}`, open hole); checked: image, decode, transcription; blind transcription (`185:.3`) and 5× crop show a damaged/uncertain final sign at line end; kept strictly as a hole.
- `h38315` (*silice*, L20.20) — read: `silice` (settled, exact decode); checked: image, decode, transcription; blind transcription (`h38315`) and 5× crop confirm all six signs cleanly (matching R5511.02 `silice`; Zierikzee stays an external gloss only).
- Remaining ink-blot, stain, edge, and aberrant slots (`?Z9Z` L01.01, `KZh?75` L01.24, `h?v?Z` L02.15, `K?` L03.02, `v8v6v93?` L03.16, `1:?` L10.11, `4?L3` L13.22, `KvR3?Lv` L19.03, `h52:R5?v` L20.07, `5hh?` L20.12, `[?]` L20.16) — read: kept unresolved with `?` in `r5512_signs_v2.txt` and `r5512_decryption_v2.txt`; checked: image, decode, transcription; 5× native-JPEG crops and blind transcription confirm blots (`1:?`, `[?]`), rust stain (`K?`), faint/edge strokes (`?Z9Z`, `KZh?75`, `h?v?Z`, `v8v6v93?`, `4?L3`, `5hh?`), or missing/aberrant glyphs (`KvR3Lv` = *parita*, `h52:R53v` = *segureia*), so all remain strictly counted as holes.
- Six settled `?` cipher words and two settled `?` code-groups (`L04.17 manda`, `L07.02 risposta`, `L12.16 omni`, `L18.11 risposta`, `L18.15 mandati`, `L19.01 poi`, `L04.02 [80]`, `L05.03 [70]`) — read: settled in `r5512_signs_v2.txt` and `r5512_decryption_v2.txt`; checked: image, decode, transcription; 5× native-JPEG crops show crisp undamaged strokes matching `key.tsv` (itemised in the 22 Dec 2026 audit table below).

No blind second transcription existed for R5512 prior to 22 Dec 2026 (see the dated audit section below).

## 22 Dec 2026 blind sign-by-sign audit of R5512 P1

Following the PR #2987 review invitation, a fresh sign-by-sign transcription of all 20 lines of DECODE R5512 P1 (`transcription_r5512_fresh_kuba.txt`, LF SHA-256 `6ec49f463f6578bda3e037883e3d4221ffe3494403dcffdcb74f590a289ccea3`, 3,360 bytes, 46 LF lines) was made directly from the native embedded JPEG (`1876 × 1275`) of `IMG_R5512_I30581_P1.pdf` **before** adding `targets/aliprandis1473` to the git sparse checkout.

- **Blind-order caveat:** the blind order rests on our own session record because this LF SHA-256 is first published in this PR (no prior external timestamp exists).
- **AI disclosure:** transcription, 4×/5× nearest-neighbor zoom audit, and file updates were performed by `Gemini Helium High`, orchestrated by `Gemini Neon`; no human palaeographer has checked the updated crops.
- **No external borrowing:** *CSP Milan* vol. 1 no. 245 was not used to force any sign or word reading.

### Exact strict-count progression

| Measure | PR #2987 (21 Dec 2026) | Revised v2 (22 Dec 2026) | Delta |
| --- | ---: | ---: | ---: |
| Total whitespace-separated slots | 391 | 391 | 0 |
| Certain unexpanded code-groups | 12 | 14 | +2 (`L04.02 [80]`, `L05.03 [70]`) |
| Non-code `cipher_words` | 379 | **377** | −2 |
| Unmarked sure read words | 302 | **316** | **+14** |
| Strict holes | 77 | **61** | **−16** |
| Strict `read_share` | `302/379 = 79.7%` | **`316/377 = 83.8%`** | **+4.1 pp** |

*(Even without moving `L04.02 [80]` and `L05.03 [70]` out of `cipher_words`, `316/379 = 83.4%` still exceeds the 80% threshold.)*

### Every resolved or updated slot (22 Dec 2026)

**A. Six `?`-marked cipher words settled from crisp 5× raw-ink crops (zero blot/stain/overwrite; exact `key.tsv` match):**

| Slot | PR #2987 signs | Revised v2 signs | Deterministic `key.tsv` | Raw-ink note (5× native JPEG) |
| --- | --- | --- | --- | --- |
| L04.17 | `6v9?v?` | `6v97v` | `manda` | Clear `6` + `v` + `9` + flat-topped `7` (`d`) + `v` (`a`) immediately before `v8LR3` (`altri`). |
| L07.02 | `R3hKZ?Lv` | `R3hKZhLv` | `risposta` | Clear `h` (`s`) between `K Z` and `L v`. |
| L12.16 | `Z?93` | `Z693` | `omni` | `6` (`m`), smudged on the scan; closed lower-right loop matching `1:.67o` above it in L11.17); *omni iorno*. |
| L18.11 | `R3hKZ?Lv` | `R3hKZhLv` | `risposta` | Clear `h` (`s`) crossed only by a descender from line 17. |
| L18.15 | `6?97vL3` | `6v97vL3` | `mandati` | Clear `v` (`a`) between `6` and `9`. |
| L19.01 | `KZ?` | `KZ3` | `poi` | Clear `K` + `Z` + `3`, zero blot or damage. |

**B. Eight already-exact words un-braced (zero `?`, zero `[b/h]`, literal match to `r5512_decryption_v2.txt`):**

| Slot | Signs | Deterministic `key.tsv` | Prior mark in `reading.md` |
| --- | --- | --- | --- |
| L06.08 | `358v973v` | `ielandia` | `{Ielandia}` |
| L11.15 | `vhLZR8393` | `astorlini` | `{astorlini}` |
| L15.13 | `KvRL35` | `partie` | `{partie}` |
| L18.14 | `65h3` | `mesi` | `{mesi}` |
| L19.15 | `v83KRv973h` | `aliprandis` | `{Aliprandis}` |
| L20.04 | `358v973v` | `ielandia` | `{Ielandia}` |
| L20.09 | `:Zh:LZ` | `uosuto` | `{vosuto?}` (valid Old Italian for *voluto*) |
| L20.20 | `h38315` | `silice` | `{Silice}` (matches R5511.02 `silice`) |

**C. Two `?`-marked code-groups confirmed on 5× raw ink (moved from holes to certain unexpanded code-groups):**

- **L04.02 `[80?]` → `[80]`:** clean `80` matching the other seven `[80]`s; two harmless rust specks lie below the bottom loop of `8`.
- **L05.03 `[70?]` → `[70]`:** clean `70` matching `[70]` in L11 and L15; slight ink thickening on the top bar of `7`.

**D. Other sign-audit updates kept strictly as holes:**

- **L11.10 `hLRv?5` → `hLRv1O5` (`strac[b/h]e`):** all 7 strokes are clear on 5× crop (`1` + loop `O` before `5`), updating the working signs; still braced `{strache}` and counted as a hole because `O = [b/h]` remains unresolved.
- **L05.06 `KvR8v659LZ` (`parlamento`):** confirmed crystal clear on 5× crop (`6` = `m`, not `t`), confirming an authentic divergence from the Borgogna copy's *parentato* in *CSP Milan* I no. 245.
- **L08.17 `Z?93`:** tiny black ink speck partially covers the middle glyph (`6` loop protrudes below, parallel to L12.16 `Z693` = `omni`); updated gloss in `reading.md` to `{omni?}` and kept strictly as a hole.
- **L06.19 `3R:?58v` (`iru?ela`), L10.11 `1:?` (`cu?`), L20.16 `[?]`:** genuinely obscured by dark ink blots; kept strictly as holes.
- **L03.02 `K?` (`p?`):** genuinely obscured by a rust stain; kept strictly as a hole.
- **L19.13 `K?LR:6` (`p?trum`):** heavy dark overwrite/correction after `K`; kept strictly as a hole.
- **L01.01 `?Z9Z` (`{Sono}`), L01.24 `KZh?75` (`{posede}`), L02.15 `h?v?Z` (`{stato}`), L03.16 `v8v6v93?` (`{Alamania}`), L05.19 `vKR5Z3v` (`{apreoia?}`), L13.22 `4?L3` (`{fati}`), L16.22 `185:5?` (`{Cleve?}`), L19.03 `KvR3?Lv` (`{partita?}` — ink shows 6 signs resembling `KvR3Lv` = *parita*, missing a `t`), L20.07 `h52:R5?v` (`{segureza?}` — ink shows `h52:R53v` = *segureia* with `3` for `z`), L20.12 `5hh?` (`{essi?}`):** kept conservatively as holes.
- **L15.16 `[DC?]`:** ink clearly reads `'dc,` (Roman numeral `DC` = 600); kept bracketed and conservatively counted as a hole.
- **L06.14 `[22]`:** ink clearly reads underlined `22` (plain date); kept bracketed and conservatively counted as a hole.

### Retraction of the tentative EXP49 rightward-bar hypothesis on loop `O` (`[b/h]`)

A 5× nearest-neighbor raw-JPEG comparison (local crop sheet, not committed) of 12 expected-`b` sites (`L07.10` ×2, `L07.15`, `L10.08`, `L11.04`, `L12.09`, `L13.12`, `L13.16`, `L14.04`, `L14.08`, `L14.15`, `L16.07`, `L18.05`) versus 12 expected-`h` sites (`L01.06`, `L01.19`, `L02.02`, `L03.04`, `L03.05`, `L03.06`, `L03.10`, `L04.03`, `L05.07`, `L08.15`, `L09.05`, `L09.11`) found **no systematic rightward bar** separating `h` from `b`: both classes use the same plain closed oval `o`. All 39 `O`-containing words (38 prior + `L11.10`) therefore remain **strictly unresolved** as `[b/h]` holes in `r5512_decryption_v2.txt` and `reading.md`.

## Remaining gaps

- 39 words containing the homographic loop `O = [b/h]` (including newly updated `L11.10` `hLRv1O5`), printed in braces in `reading.md` and counted strictly as holes - blocker: no-key-material; no ink distinction found on 5× native-JPEG check (local crop sheet, not committed), pending sibling Family K check on R5511/R5513.
- 15 remaining unclear/emended non-code slots (`?Z9Z`, `KZh?75`, `h?v?Z`, `K?`, `v8v6v93?`, `vKR5Z3v`, `3R:?58v`, `Z?93` L08.17, `1:?`, `4?L3`, `185:5?`, `KvR3?Lv`, `K?LR:6`, `h52:R5?v`, `5hh?`) - blocker: illegible; ink blots, rust stain, overwrite, page edge, or faint strokes on the single available scan.
- 6 uncertain/damaged bracketed groups (`[M?]`, `[Lxx?]` × 2, `[Lx?]`, `[DC?]`, `[?]`) plus plain date `[22]` (kept bracketed as a hole) - blocker: open-codes; no Family K nomenclator key sheet located.
- 14 certain unexpanded nomenclator groups (`[Lxxxx]`, `[80]` × 8, `[20]`, `[70]` × 3, `[90]`) - blocker: open-codes; external glosses available in *CSP Milan* no. 245, no matching Family K key sheet located.
- Resolving the 8 divergences against the actual ASMi, Potenze Estere, Borgogna manuscript copy behind *CSP Milan* no. 245 - blocker: needs-physical-access; archival copy not online.
- Sibling Family K letters R5511 and R5513 remain `decoded, not read` in `targets/sforza1598/outside_prabal-rje_2026-11-19/` - blocker: workable; out of scope for this R5512 sign audit.

## Open avenues

- **Check R5511 and R5513 for `O` (`[b/h]`):** verify whether `b` and `h` are also homographic in sibling Family K dispatches and whether *aliprandis*/*petrum*/*parita*/*segureza* orthography matches.
- **Re-examine the ASMi, Potenze Estere, Borgogna copy:** resolve `parlamento` (confirmed on R5512) vs `parentato`, `iru?ela` vs `Rudella`, `[90]`, and why L16–L20 are absent from Hinds's *CSP Milan* no. 245 summary.
- **Read R5511 and R5513 fully:** upgrade the sibling Family K records from `decoded, not read` to partial/full readings if warranted.
- **Human palaeographer check:** independent human inspection of the 15 remaining unclear slots and the 6 ink-blotted/edge marks (`L03.02`, `L06.19`, `L08.17`, `L10.11`, `L19.13`, `L20.16`).

## Escalation

- [x] siblings: Compared with R5511 and R5513 (`targets/sforza1598/outside_prabal-rje_2026-11-19/`, `prabal-rje`, PR #825); `AP AP -> p` correction verified across all 11 pairs and 10 singles on R5511 scan.
- [x] clear-pages: P2 of DECODE R5512 carries a clear address leaf (*Domino Cicco Simonetta...*, pencil `58`), transcribed above; no contemporary decipherment on P1 or P2.
- [x] known-keys: Checked against Family K key from PR #825 (`prabal-rje`); no separate Family K nomenclator key sheet located in repo or DECODE metadata.
- [x] print: *CSP Milan* vol. 1 (1912), no. 245 (Hinds, pp. 172–173) located by maintainer review (20 Dec 2026) and collated line by line above; *Libri & Documenti* 8/1 (1982), pp. 48–49 summarizes related Aliprandi letters from Brussels (10 March 1473).
- [x] blind-second-transcription: Fresh sign-by-sign transcription of R5512 P1 completed 22 Dec 2026 (`transcription_r5512_fresh_kuba.txt`, LF SHA-256 `6ec49f463f6578bda3e037883e3d4221ffe3494403dcffdcb74f590a289ccea3`) without `targets/aliprandis1473` in sparse checkout.
- [ ] key-rebuild: Open under the `read in part, open avenues` tier (no Family K nomenclator key sheet located; check R5511/R5513 for `O = [b/h]` and shared code-groups).
- [ ] retry: Open under the `read in part, open avenues` tier (pending sibling Family K key extension or nomenclator recovery).
- [ ] archival-borgogna-copy: Consult *ASMi, Potenze Estere, Borgogna* directly to resolve *parlamento*/*parentato*, *iru?ela*/*Rudella*, `[90]`, and why L16–L20 are absent from Hinds's summary.


## 26 Dec 2026: R5511 and R5513, draft word division from the rows (no image seen)

State: both stay **decoded, not read**. Rows and key: Prabal Gupta (prabal-rje, PR #825); `AP AP` = p and *aliprandum* in R5511: Jakub Frąckiewicz (KubaFracek). Word division (chikchikchak) made by an AI agent (Claude Opus 5.6) from prabal-rje's rows (PR #825) only. The DECODE scans need a login ("Insufficient permissions" without one; the same message with an ordinary logged-in account, reported by the contributor, 26 Dec 2026), so no sign below has been compared with the ink. Files: `r5511_segments.txt`, `r5513_segments.txt`, `check_r5511_r5513.py` (every token must join back to the mechanical decode, row by row: 0 mismatches in 35 rows).

| Letter | Tokens | Decode taken as it stands | Only `[b/h]` open | Reading changes the decode | No reading |
| --- | ---: | ---: | ---: | ---: | ---: |
| R5511 | 260 | 107 (41.2%) | 16 | 47 | 90 |
| R5513 | 216 | 52 (24.1%) | 4 | 32 | 128 |

Only the third column is a strict count. Tokens are the draft's own divisions, and an unread sign (`?`) may hide more than one word, so the shares are provisional.

**Control on the key.** Share of letters inside lexicon words of 5 letters or more (`lex_italian.txt`, 6,391 words): R5511 11.9%, R5513 11.3%; 200 random shuffles of the same key values give a mean of 0.4% and 0.2%, and at most 1.9% for either. The key is supported on each letter separately. This tests the key, not the proposed words.

**R5511, what the draft shows.**
- Closing formula, rows C16-C17: *[b/h]rugis die [...] per uestre [...] excelentie [...] fidelem ser[...] aliprandum*. The letter is from **Pietro Aliprandi, at Bruges**; the addressee is an "Excellency", by R5512 probably the Duke of Milan (inferred). The day is in the rows as `_ndeH_` and is not read.
- C06-C08: *mandare nel ducato de [Gheler], doue la duchesa ha destenuto [...] el duca suo marito ... quelo suo figlolo ... del dito [...] duca suo padre ... per hauer quelo ducato*: the Guelders affair of R5512 and *CSP Milan* I no. 245.
- C09: *scriueua che manda armata per [...]*. C16: *per li [...] de Medici e del [...] manda i quatro uaseli [?]*.
- No letter calendared in *CSP Milan* I for 1472-1473 (nos. 234-254 read) matches it. *CSP* no. 244 (Bruges, 31 Dec 1472) has the Duke of Burgundy about to leave for Zeeland, and R5511 C02 has *in ielandia*; early 1473 is a lead, not a date.

**R5513, what the draft shows.** Phrases only: *de ielandia cum grande* (C01); *[Francesi?] ano preso uno castelo del [signore?] de Merla* (C02; *CSP* no. 240 names "my lord of Marla" among Burgundy's captains); *concilio contra [...]* (C04); *me recomando a [...] signoria* and *altro che parole* (C14); *lo oratore* (C17). No signature seen.

**On the open `O = [b/h]` question.** In the R5511 rows one label (AG) stands in *du[b]itandi*, *[B]rugis* and in *c[h]e*, *[h]auer*, *duc[h]esa*. This agrees with the homograph found on R5512, but AG also stands for *x* in *excelentie*, so the label is coarse and the image must decide.

**Labels that merge or split shapes (check these first on the scans).**
- R5511 AN: *s* in most places, *t* wanted in *quanto*, *ducato*, *marito*, *quatro*. AM: *m*, but *s* wanted in *uostra*, *u* in the closing word after *ser*. AG: *b/h* and *x*. AY: fits a separator or null before *et*, *per*, *pur*, but not everywhere.
- R5513 AM: *o*, but *g* wanted in *grande* (5 times) and *signoria*. AK, AI: *i* in his key, unvalued in his frozen read; *u* or *z* wanted in places. AH, AT, AU: weak.

### Transcription doubts (R5511, R5513)

- All label groups listed just above - read: as in the rows; checked: decode only; full images refused to us on DECODE, so every proposed word stays a hole.
