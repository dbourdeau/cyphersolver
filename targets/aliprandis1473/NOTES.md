# aliprandis1473: Pietro de Aliprandis to the Duke of Milan, Ghent, 12 February [1473?] (ASMi cart. 1598, no. 38; DECODE R5512; catalogue 2638, Family K)

Status: in progress. Decoded in part with a sibling key: **302 of 379 words (79.7%) by the strict count**, under the 80% that a partial reading needs for a page (review of PR #2987, 21 Dec 2026). The strict count takes only the slots that agree unmarked with the machine output; corrected and supplied words, printed in braces in `reading.md`, count as holes. The contributor's count, which includes the words in braces, is 348 of 379 (91.8%). What would move it: a sign-by-sign transcription of R5512 made without the draft in view.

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

- `r5512_signs.txt`: working 20-line sign stream (391 whitespace-separated word slots; 1,597 single-character working labels + 21 bracketed groups).
- `key.tsv`: 20-label working key table crediting `prabal-rje` (PR #825) for the Family K values and `KubaFracek` for `K = p` (`AP AP -> p`).
- `decode.py`: deterministic replay script verifying `key.tsv` on `r5512_signs.txt` produces `r5512_decryption.txt` (20 lines, 391 slots, 0 mismatch).
- `r5512_decryption.txt`: unedited mechanical decode (preserving `[...]` groups and `O = [b/h]`).
- `slots.tsv`: per-slot index (line, position, signs, mechanical decode, flags).
- `r5511_ap_checks.tsv`: image-check coordinates and observations for all 10 `AP` / `AF AK` (`er`) sites in R5511 (`1810 × 1275` embedded image, top-left origin).
- `reading.md`: coherent Italian reading (lines 01–20) with editorial braces `{...}` and unexpanded brackets `[...]`.
- `translation.md`: full English translation (lines 01–20).
- `WORKLOG.md`: dated work log from local draft through PR assembly.
- `profile.json`: machine-readable target profile (`reading_review` intentionally omitted for maintainer review).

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

In `reading.md` (mirroring `reading_it.txt`), 89 tokens carry `{...}` or `[...]` editorial marks and 302 agree unmarked with `r5512_decryption.txt`: 302/379 = 79.7%, the share recorded in `profile.json`. Many of the words in braces are only the b/h choice on one loop sign (*che*, *Gheler*).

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

- `O` (`[b/h]`, 40 occurrences in 38 words) — read: unresolved in `r5512_decryption.txt`; checked: retrospective inspection (EXP49) suggests a rightward bar leaving the loop = `h` (25 places), no rightward bar = `b` (15 places), with points 6, 15, 29, 33 flagged for recheck. Gives *gheler*, *brabant*, *bruxela*, *gebruarii*, *che*, but leaves *becho* unresolved.
- `vKR5Z3v` (*apreoia*, L05.19) — read: unintelligible in working stream; checked: context-assisted draft had *apresia*; CSP Milan no. 245 paraphrases "making preparations for war". Needs blind sign re-read on scan.
- `O51OZ` (*[b/h]ec[b/h]o*, L09.19) — read: unintelligible under both `b/h` choices; checked: no match in CSP Milan no. 245 summary.
- `3R:?58v` (*iru?ela*, L06.19) — read: uncertain medial stroke; earlier draft guessed *Bruxela?*, CSP Milan no. 245 gives *Rudella*.
- `hLRv?5` (*stra?e*, L11.10) — read: uncertain sign before `e`; draft gave *strache*; CSP omits this clause.
- `KvR8v659LZ` (*parlamento*, L05.06) — read: *parlamento* in working stream; CSP quotes Borgogna copy as *parentato* — needs image recheck of the medial strokes.
- `25OR:vR33` (*ge[b/h]ruarii*, L19.10) — read: initial sign resembles `2` (`g`); interpreted contextually as *februarii*.
- `K?LR:6` (*p?trum*, L19.13) — read: uncertain vowel after `p`; interpreted as *Petrum*.
- `185:5?` (*cleue?*, L16.22) — read: damaged final sign; tentative *Cleves*.
- `h38315` (*silice*, L20.20) — read: literally *silice* (cf. R5511.02 *silice*); Zierikzee is an external geographical gloss, not substituted here.

No blind second transcription exists for R5512.

## Remaining gaps

- 46 slots in the contributor's 348 that carry an editorial mark in `reading.md` (45 words in braces and the bracketed date [22]), counted as holes in the strict share — blocker: **workable**; the blind re-transcription below would settle most of them, above all the b/h choice on loop `O`.
- 23 non-group unclear/nonsense slots (*apreoia*, *becho*, *iru?ela*, *stra?e*, *?ono*, *pos?de*, *s?a?o*, *p?*, *alamani?*, *man?a?*, *rispo?ta*, *o?ni* × 2, *cu?*, *f?ti*, *cleue?*, *m?ndati*, *po?*, *pari?ta*, *p?trum*, *segure?a*, *ess?*) — blocker: **workable**; requires a blind sign-by-sign re-transcription of R5512 P1 without `K1.letters` in view.
- 8 uncertain/damaged bracketed code-groups (`[80?]`, `[70?]`, `[M?]`, `[Lxx?]` × 2, `[Lx?]`, `[DC?]`, `[?]`) — blocker: **workable** (image recheck) / **open-codes**.
- 12 certain unexpanded nomenclator groups (`[Lxxxx]`, `[80]` × 7, `[20]`, `[70]` × 2, `[90]`) — blocker: **open-codes** (external glosses available in CSP Milan no. 245, no matching Family K key sheet located).
- Resolving the 8 divergences against the actual **ASMi, Potenze Estere, Borgogna** manuscript copy behind CSP Milan no. 245 — blocker: **needs-physical-access** (archival copy not online).
- Sibling Family K letters R5511 and R5513 remain `decoded, not read` in `targets/sforza1598/outside_prabal-rje_2026-11-19/` — blocker: **workable**.

## Escalation

- [x] **siblings:** Compared with R5511 and R5513 (`targets/sforza1598/outside_prabal-rje_2026-11-19/`, `prabal-rje`, PR #825); `AP AP -> p` correction verified across all 11 pairs and 10 singles on R5511 scan.
- [x] **clear-pages:** P2 of DECODE R5512 carries a clear address leaf (*Domino Cicco Simonetta...*, pencil `58`), transcribed above; no contemporary decipherment on P1 or P2.
- [x] **print:** *CSP Milan* vol. 1 (1912), no. 245 (Hinds, pp. 172–173) located by maintainer review (20 Dec 2026) and collated line by line above; *Libri & Documenti* 8/1 (1982), pp. 48–49 summarizes related Aliprandi letters from Brussels (10 March 1473).
- [ ] **archival Borgogna copy:** Consult *ASMi, Potenze Estere, Borgogna* directly to resolve *parlamento*/*parentato*, *iru?ela*/*Rudella*, `[90]`, and why L16–L20 are absent from Hinds's summary.
- [ ] **blind second transcription:** Fresh sign-by-sign inventory of R5512 P1 (and R5511/R5513) without `K1.letters` or CSP Milan in view, separating `b`/`h` on loop `O`.
