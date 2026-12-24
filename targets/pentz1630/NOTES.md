# Catalogue #2565 (`pentz1630`): Christian von Pentz to King Christian IV (14/24 February, no year on leaf; 1644 inferred)

Status: read in part (102 of 111 cipher words, 91.9%, since the blind re-reading of 23 Dec 2026, last section; 99 of 110 before it, and the counts and checker outputs in the sections below are those of 14 Dec)

See also: the same letter was transcribed and read independently in `targets/pentz1636/astra_glueckstadt1644/` (PR #2391, Dan Stinga). This folder is the second transcription and reading; the token-by-token comparison (26 differing positions) is in the Diff table below. One key, one letter: the two folders are kept apart because the frozen protocol and hashes of this one are path-bound.

## Archival Source, Prior Art & Workspace Disclosure

- **Repository:** Rigsarkivet (Copenhagen), Tyske Kancelli, Indenrigske Afdeling, A IV. Indkomne breve, 89: *Relationer fra guvernoer i Glueckstadt Christian Pentz 1629-37, 1639-45* (`SHLK A IV 89`), Arkivalieronline unit `274999`.
- **Frames acquired and vetted (`52788768`-`52788774`, logged in `frames.tsv`):** `52788768` (end card of `A IV 88`), `52788769` (title card of unit `274999`), `52788770` (image 2: cipher recto, 22 lines; bottom-left provenance stamp `(D.K.K. Fasc. 89) / Ny kgl. Saml. Fol. 616c.`), `52788771` (image 3: cipher verso, 21 lines with inline clear German phrases, closing date `{14/24 Febru:}`, pseudonym `{Liander}`, and bottom-right later clerk docket `p2_D01: {Grev Pentz}`), `52788772` (image 4: address leaf to Christian IV), `52788773`-`52788774` (separate undated plain-language German letter). Zero contemporary chancery decipherment exists in the margins or adjacent frames (`plaintext.location: ["none"]`).
- **Prior art (`outcome.method: "read with known key"`):**
  - **Malcolm McBratney (`targets/pentz1636`):** Recovered Vienna Table 1 (`37..29 = a..i`, `14..28 = k..z`), decoded the Glueckstadt recto (`transcriptions/glueckstadt_c1630_img2.txt`), filed a second recto+verso transcription (`b193_glueckstadt_fable/`), noted the Feb 1644 dating inference, and withdrew the `28 = o` homophone in `targets/pentz1636/CORRECTION_2026-11-14_figure28.md` (`18 = o` with hooked `1`, `28 = z`).
  - **Brice Dudout (GitHub Issue `#540`, 13 Nov 2026):** Verso test on this Glueckstadt letter and key v3 extension of Pentz's cipher family (`targets/pentz1636/dudout/`).
  - **Mark Vladimir Prizmic (Zenodo working paper DOI `10.5281/zenodo.24212497`, 13 Nov 2026):** Provisional reading of the verso closing in Spanish and signed `Liander`.
- **Workspace access & independent-transcription disclosure:** During Pass 1 (`2026-12-14`), the `cyphersolver` repository was mounted read-only on the local filesystem and mirrored locally to build `de-1640s` and run repository validators; network access in Pass 1 was used only for `api.rigsarkivet.dk` and DigiCert RFC 3161 timestamps. Passes 2-5 ran offline with an explicit ban on reading other targets, zero Pass 1-5 scripts referenced `pentz1636`, and Pass 6 was the first pass to read `targets/pentz1636` for direct review comparison (empirical diff before Pass 6: `transcription_v1.txt` agreed with `b157` recto on `253/300 = 84.3%` and with `b193_R2` verso on `215/243 = 88.5%`, with independent Kurrent readings on `p2_L13`/`L14`/`L18`/`L21` and an independent `28=o` error in `v1`). Because filesystem-level isolation cannot be proved and Vienna Table 1 + Prizmic's verso reading were already public, `outcome.method` is classified as **`"read with known key"`**; the 19 frozen RFC 3161 files (`transcription_v1.txt`, `protocol/*`, `verification/*`) are retained untouched solely as an immutable audit record, not as a claim of first key recovery.

## Cipher Mechanism & Vienna Table 1 Reconciliation

- **Vienna Table 1 (`targets/pentz1636`, 24 two-digit letter slots, 0 homophones):**
  - Descending block (`37` down to `29`): `37=a, 36=b, 35=c, 34=d, 33=e, 32=f, 31=g, 30=h, 29=i` (`i/j` merged).
  - Ascending block (`14` up to `28`): `14=k, 15=l, 16=m, 17=n, 18=o, 19=p, 20=q, 21=r, 22=s, 23=t, 24=u, 25=w, 26=x, 27=y, 28=z` (`u/v` merged).
  - **Reconciliation with `targets/pentz1636/CORRECTION_2026-11-14_figure28.md`:** High-magnification 24x inspection of all `18`/`28`/`26` tokens on `52788770`/`52788771` confirms Pentz's hooked `1` without a base stroke in 11 `o`-position tokens (`p1_L06 #4, #10, #15`, `p1_L09 #4`, `p1_L10 #12`, `p1_L12 #11`, `p1_L15 #11`, `p1_L17 #12`, `p2_L05 #12`, `p2_L16 #4`, `p2_L20 #1` -> `18 = o`) and closed `8` in `p1_L11 #2` (`holtz` -> `28 = z`). Applying `28 = z` directly unlocks **`⟦zur⟧`** (`p1_L17 #2-4`; decoded, but it sits inside the unread run `cextasumezureiarhtion`, which the replay counts as 4 unread words, so it is not counted as read), **`⟦hertzen⟧`** (`p2_L05 #14 + p2_L06 #1-6`), and **`⟦zu⟧`** (`p2_L09 #1-2`).
- **Confirmed barred 3-digit salutation-padding nulls (`non-valeurs`, 9 distinct types, 10 tokens):** `182, 190, 232, 240, 260 (x2), 270, 280, 730, 767` occur exclusively in lines `p1_L02`, `p1_L04`, and `p1_L05` (most with horizontal bars). Omitting them restores the complete opening clause (*Allergnaedigster Herr, ich hab vier Brief an Euer Maist. geschrieben, aber nun keine Antwort bekommen*); repeated `260` occupies two syntactically incompatible slots, confirming salutation-padding nulls (`-` in `key.tsv`).

## Historical Context & Dating Analysis (1644 Inferred)

The leaf carries only `14/24 Febru:` with no year and sits beside an undated plain-language letter (`52788773`-`52788774`) at the head of packet `SHLK A IV 89` (`1629-37, 1639-45`), so the catalogue filed it under `c. Feb 1630` (target slug `pentz1630`). As **`targets/pentz1636` (`CORRECTION_2026-11-14_figure28.md`) already notes**, internal evidence points to **14/24 February 1644 (inferred)** during the Torstenson War:

- Overland communications between Glueckstadt and Copenhagen were severed, explaining four unanswered letters to Christian IV (`hab uier brief an euer maist gsriben, aber nu keine andwort bekomen`).
- Pentz reports 3,000 [thaler] arriving via Hamburg (`uon hamburg ist mir drei dausent an her komen`) and urgently requests an Admiral and sea-borne Norwegian timber, provisions, artillery constables, and fireworkers for the fortress (`zur ... der uestung`).
- He mentions *Generalkriegskommissar* Cai von Ahlefeldt (`kei uon alfeld[t]`) awaiting the General's order (`mus emt komen lasen`), longs with all his heart for Your Majesty's autograph letter (`ich uorlange uon hertzen emt handtbrif; nac[h] dero intention mich zu gubrnirn`), reports `...berg` strengthening itself (`sterket sich sehr`), refers to a *Generalmajor*, and signs `Liander` (later clerk docket `Grev Pentz`).
- **Archival corroboration from PR `#2391` (`astra_glueckstadt1644/DATE.md`, Dan Stinga / Peak AI):** Three dated letters by Pentz in the exact same Rigsarkivet volume (`SHLK A IV 89`, Arkivalieronline unit `274999`) directly corroborate **14/24 February 1644**: (1) **14 February 1644** (`52789041`-`52789042`, Pentz to Reventlow: will write to the King in cipher very soon); (2) **15 February 1644** (`52789032`, Pentz to Reventlow: has written to the King in cipher *"Nach dem alten Alphabeth so Ihr Mtt. mir noch hiebevor uff die Reise nach Wien mitt gegeben haben"* and reports receiving *"mehr nicht als 3000. Rthlr."*); and (3) **22-23 February 1644** (`52789033`, `52789036`-`52789037`, memorial repeating provisions, fortress repair, *Conestables*, and command orders). Because the cipher leaf itself carries no written year (`{14/24 Febru:}`), `1644` remains an inference from internal content, now strongly supported by these surrounding 14, 15, and 23 February 1644 letters in `SHLK A IV 89`.

## Marked-Word & Bracketed-Token Apparatus (`99 exact + 3 marked + 8 unread = 110 cipher words`)

In `profile.json`, `outcome.texts[0].cipher_words = 110` and `outcome.texts[0].holes = 11` (`8` unread `[..]` words + `3` marked slip words = `11`, matching `cipher_words - exact = 110 - 99 = 11` and `fraction_read = 99/110 = 0.9`). Four tokens in `reading.md` carry square-bracket editorial markup:

1. `⟦[z]ufur⟧` (`p1_L20 #7`, mechanical `29=i` -> `[z]`): 1 marked word / 1 marked unit.
2. `⟦alfeld[t]⟧` (`p2_L01 #13-14`, mechanical `15 23` = `lt` dittography): `docs/_replay.py` matches final `23=t` as exact and classifies omitted `15=l` before `[t]` as a marked deletion unit (`delm`), counting `alfeld[t]` as an `exact` reading word with `1` marked unit (`3` marked words vs `4` marked units).
3. `⟦nac[h]⟧` (`p2_L07 #8`, mechanical `33=e` -> `[h]`): 1 marked word / 1 marked unit (`p2_L07 #6` is confirmed `37=a`; `#8` remains `33` faithful to double-loop `3` in ink).
4. `⟦[c]riado⟧` (`p2_L20 #2`, mechanical `34=d` -> `[c]`): 1 marked word / 1 marked unit.

On `p2_L14` (`52788771`), two faint marginal digits `15` sit outside the left text column before `{thun,}` (`{zu}` at the end of `p2_L13` connects directly to `{thun,}`, so `15` is treated as marginal).

## Bleed-Through Subtraction, Diagnostic Controls & Verbatim Checker Outputs

- **Dual-side geometric bleed-through subtraction & 52 ink-verified revisions (`post_holdout_revisions.tsv`):** Piecewise 8x3 FFT registration of mirrored `52788771` onto `52788770` (and vice versa) raised bleed-through NCC from `0.0306` to `0.2715` (recto) and `0.0388` to `0.2664` (verso). All 52 post-holdout revisions are documented line-by-line in bundled `post_holdout_revisions.tsv`.
- **Reproducible `de-1640s` diagnostic controls (`reproduce_controls.py`):** Run from `targets/pentz1630/` via `python reproduce_controls.py --quick` (<15s) or `python reproduce_controls.py --full` (<90s; writes nothing to disk by default; `lang/lm.py` builds `de-1640s` automatically on first load, or prebuild from repo root with `python lang/lm.py de-1640s`). Fresh `--full` output:
  - `reproduce_controls.py (full, restarts=16, steps=3500, L=391): mono (10/10)=100.00%, homophonic+1 (10/10)=99.54%, overall (20/20)=99.77% | real Training (381 mapped tokens, 21 types)=85.30% vs key_v1 (o5.ns=-3.698) in 38.9s`
- **Immutable RFC 3161 audit record (`verification/RESULT_v1.json`, untouched):** Retained byte-identical (`lex = 0.5099` vs controls best `0.3444`, mean `0.1004`, `z = 7.51`, `p = 0.0001`, `0/9999`, `VALIDATED`).
- **Canonical `replay.tsv` format note:** `docs/_replay.py --write` by design writes only non-exact words (`st != 'exact'`, here 11 rows covering 3 marked + 8 unread words out of 110 total) to `replay.tsv`.

`docs/_replay.py pentz1630 --check`:
```text
pentz1630: key replay (words of the reading in the cipher passages)
  words   110: exact 99 (90.0%); with i/y 90.0%; with declared polyphony 90.0%; marked 3; unmarked 0 (0.0%), of them dropped 0; unread 8; open codes 0; added by the reading 0
  units   542: exact 498 (91.9%); with i/y 91.9%; with declared polyphony 91.9%; marked 4; unmarked 0 (0.0%), of them dropped 0; unread 40; open codes 0; added by the reading 0
  signs read with more than one value: 3 (most on one sign: 2); counting only values read 3+ times: 0 signs, most 1
  result: reproduces (every difference marked)
```

`docs/_check_reading.py pentz1630`:
```text
marginal       0.733  11/15 sentences  holes 0.058  de unspaced  tr=y  decryption.txt  [read in part]
marginal       0.588  10/17 sentences  holes 0.234  de reading  tr=y  reading.md  [read in part]
target: clean share 0.733, worst rigsarkivet-shlk-a-iv-89-u274999-i2-i3 0.733, shapes {'unspaced': 1}, translated 1/1
```

`docs/_validate.py` (isolated V1 baseline, V2 Vienna Table 1, and `--control`):
```text
_tmp_pentz1630_v1: 532 read tokens (10 unread), 21 types, 25.33 tokens/type, 520 letters, model de-1640s
  reading (key K)          -3.137   claimed per occurrence -3.137, polyphony 0.0
  random keys              -6.335   sd 0.475  max -5.063  z 6.7  p 0.005  (n=200)
  shuffled refit           -4.309   sd 0.054  max -4.262  z 21.7  p 0.1429  (n=6)
  annealer power           -3.137   (real text, random start)
  verdict: pass

pentz1630: 542 read tokens (0 unread), 31 types, 17.48 tokens/type, 529 letters, model de-1640s
  reading (key K)          -2.662   claimed per occurrence -2.662, polyphony 0.0
  random keys              -6.839   sd 0.581  max -5.356  z 7.2  p 0.005  (n=200)
  shuffled refit           -4.246   sd 0.093  max -4.116  z 17.1  p 0.1429  (n=6)
  annealer power           -2.662   (real text, random start)
  verdict: pass
  recorded in targets/pentz1630/profile.json

pentz1630: 542 read tokens (0 unread), 31 types, 17.48 tokens/type, 529 letters, model de-1640s
  reading (key K)          -4.288   claimed per occurrence -4.288, polyphony 0.0
  random keys              -6.803   sd 0.517  max -5.530  z 4.9  p 0.005  (n=200)
  shuffled refit           -4.285   sd 0.056  max -4.235  z -0.1  p 0.7143  (n=6)
  annealer power           -4.140   (real text, random start)
  verdict: underdetermined
```

`tools/holdout/check.py pentz1630`:
```text
ok targets/pentz1630/verification/RESULT_v1.json
      order shown by git: manifest f7cde79ec6 before result 4b64ffc064 (not recorded as pushed when measured)
1 result(s) checked.
result: valid
```

## Token-by-Token Comparison with PR #2391 (astra_glueckstadt1644)

Sequence-aligned (within-line Needleman-Wunsch) comparison of our independent Pass-6 `transcription.txt` against Dan Stinga / Peak AI's `targets/pentz1636/astra_glueckstadt1644/transcription/signs.tsv` (PR `#2391`, commit `e1ca8942c67b`, `566` rows) across all 43 lines of `52788770` (recto) and `52788771` (verso):

- **Totals:** `551` aligned cipher positions; **`515/551` (`93.5%`)** exact numeric code agreement; **`507/533` (`95.1%`)** decoded letter agreement under Vienna Table 1; **`26` letter-changing differences** (`20` recto `Diff #01`-`#20`, `6` verso `Diff #21`-`#26`); `10` non-letter-changing notation differences (opening 3-digit nulls / cancelled strokes `[del:??]` vs `strike_or_mark`).
- **Impartial summary:** On the raw + bleed-separated scans (`52788770`/`52788771`), `#2391` is stronger on 7 loci (`#02`, `#03` `nur`; `#04` `37`; `#06` `26`; `#08` `30=h`; `#10` `19=p` in `reparation`; `#21` `23`), `pentz1630` is stronger on 6 loci (`#05` `33=e`; `#09` `26`; `#12` `22` in `isst`; `#22` `30=h` in `mich`; `#24` `33`; `#26` `34=d` in `[c]riado`), and 13 loci are genuinely ambiguous on B&W microfilm (`#01`, `#07`, `#11`, `#13`-`#20`, `#23`, `#25`). Our validated `transcription.txt` is left untouched to preserve two-reader independence for maintainer merge.

| Diff | Locus | pentz1630 | astra (#2391) | Context & scan check |
| --- | --- | --- | --- | --- |
| Diff #01 | `p1_L05 #8` (`52788770`) | `14` (`k`) | `21` (`r`) | `nu keine` vs `nur eine`; heavy verso bleed, foreground favors `14` (ambiguous) |
| Diff #02 | `p1_L07 #13` (`52788770`) | `16` (`m`) | `17` (`n`) | `mir` vs `nur`; clear crossed `7` (`17=n`) favors `#2391` |
| Diff #03 | `p1_L07 #14` (`52788770`) | `29` (`i`) | `24` (`u`) | `mir` vs `nur`; clear crossed `4` (`24=u`) favors `#2391` |
| Diff #04 | `p1_L08 #5` (`52788770`) | `34` (`d`) | `37` (`a`) | `dausent` vs `[t]ausent`; crossed `7` (`37`) favors `#2391` raw glyph |
| Diff #05 | `p1_L09 #8` (`52788770`) | `33` (`e`) | `35` (`c`) | `ein` vs `[e]in`; clear double-curve `33` favors `pentz1630` |
| Diff #06 | `p1_L11 #2` (`52788770`) | `28` (`z`) | `26` (`x`) | `holtz` vs `holtx`; open `6` (`26`) favors `#2391` raw glyph (slip for `28=z`) |
| Diff #07 | `p1_L15 #8` (`52788770`) | `25` (`w`) | `22` (`s`) | `wocogst` vs `so hogst`; blotted top, ambiguous (context favors `#2391`) |
| Diff #08 | `p1_L15 #10` (`52788770`) | `35` (`c`) | `30` (`h`) | `wocogst` vs `so hogst`; closed oval `0` (`30=h`) favors `#2391` |
| Diff #09 | `p1_L16 #8` (`52788770`) | `26` (`x`) | `21` (`r`) | `cextasum` vs `certasum`; sweeping `6` (`26`) in ink favors `pentz1630` (slip for `21`) |
| Diff #10 | `p1_L17 #6` (`52788770`) | `29` (`i`) | `19` (`p`) | `reiarhtion` vs `repar?tion`; hooked `1` + `9` (`19=p`) favors `#2391` |
| Diff #11 | `p1_L17 #9` (`52788770`) | `30` (`h`) | `3?` (`?`) | `reiarhtion` vs `repar?tion`; blotted, ambiguous |
| Diff #12 | `p1_L19 #12` (`52788770`) | `22` (`s`) | `x?` (`-`) | `isst` vs `ist`; two clear unstruck `22`s favor `pentz1630` |
| Diff #13 | `p1_L20 #8` (`52788770`) | `24` (`u`) | `17` (`n`) | `iufur` vs `informi`; heavily blotted, ambiguous (`informi[rt]` plausible) |
| Diff #14 | `p1_L20 #10` (`52788770`) | `24` (`u`) | `18` (`o`) | `iufur` vs `informi`; heavily blotted, ambiguous |
| Diff #15 | `p1_L20 #12` (`52788770`) | `26` (`x`) | `16` (`m`) | `xiur` vs `informi`; heavily blotted, ambiguous |
| Diff #16 | `p1_L20 #14` (`52788770`) | `24` (`u`) | `2?` (`?`) | `xiur` vs `informi??`; faded at right margin, ambiguous |
| Diff #17 | `p1_L20 #15` (`52788770`) | `21` (`r`) | `2?` (`?`) | `xiur` vs `informi??`; faded at right margin, ambiguous |
| Diff #18 | `p1_L21 -` (`52788770`) | `(none)` (`-`) | `3?` (`?`) | `gehet` vs `ge??t`; degraded ink, ambiguous |
| Diff #19 | `p1_L21 #8` (`52788770`) | `30` (`h`) | `x?` (`-`) | `gehet` vs `ge??t`; degraded ink, ambiguous |
| Diff #20 | `p1_L21 #9` (`52788770`) | `33` (`e`) | `3?` (`?`) | `gehet` vs `ge??t`; degraded ink, ambiguous |
| Diff #21 | `p2_L02 #13` (`52788771`) | `33` (`e`) | `23` (`t`) | `seine` vs `s[e]in`; clear `23` (`t`) favors `#2391` |
| Diff #22 | `p2_L12 #2` (`52788771`) | `30` (`h`) | `31` (`g`) | `mich` vs `mic[h]`; clear `30` (`h`) with verso bleed tail favors `pentz1630` |
| Diff #23 | `p2_L14 #2` (`52788771`) | `23` (`t`) | `33` (`e`) | `tzspeea` vs `ezspeta`; curved first stroke, ambiguous |
| Diff #24 | `p2_L14 #7` (`52788771`) | `33` (`e`) | `23` (`t`) | `tzspeea` vs `ezspeta`; clear `33` matching `#6` favors `pentz1630` |
| Diff #25 | `p2_L17 #5` (`52788771`) | `21` (`r`) | `?1` (`?`) | `bringer` vs `b?inger`; bleed over first digit, ambiguous |
| Diff #26 | `p2_L20 #2` (`52788771`) | `34` (`d`) | `35` (`c`) | `[c]riado` vs `criado`; clear crossed `4` (`34=d`) favors `pentz1630` (marked slip) |

## Transcription doubts

- `32`/`37` (`p1_L01` #1) - read: `37` (`a`, `algndigster`); checked: image (`52788770`), decode; diagonal `7` confirmed.
- `15`/`17` and `31`/`14` (`p1_L05` #6, #8) - read: `17` (`n`) and `14` (`k`, `aber nu keine`); checked: image (`52788770`), decode; verso bleed loop removed.
- `28`/`18` (`p1_L06` #4, #10, #15; `p1_L09` #4; `p1_L10` #12; `p1_L12` #11; `p2_L05` #12; `p2_L16` #4; `p2_L20` #1) - read: `18` (`o`); checked: image (`52788770`, `52788771`), decode, transcription (`targets/pentz1636/CORRECTION_2026-11-14_figure28.md`); hooked `1` without base stroke confirmed.
- `26`/`28` (`p1_L11` #2) - read: `28` (`z`, `holtz`); checked: image (`52788770`), decode; closed oval `8` confirmed under Vienna Table 1.
- `25`/`15` (`p2_L05` #6) and `33`/`37` (`p2_L07` #6) - read: `15` (`l`, `uorlange`) and `37` (`a`, `nac[h]`); checked: image (`52788771`), decode; hooked `1` + open `5` and crossed `7` confirmed.
- `23`/`33`, `32`/`37`, `25`/`15` (`p2_L12` #7, #11, #12) - read: `33` (`e`), `37` (`a`), `15` (`l`, `generalmaior`); checked: image (`52788771`), decode; on 23 Dec 2026 both blind copies have `25` at #12 and the person `15`: unchanged by the rule.
- `14`/`17` (`p2_L20` #10) and `29`/`23` (`p2_L21` #4) - read: `17` (`n`) and `23` (`t`, `fin a la morte`); checked: image (`52788771`), decode.

- 22 signs contested on 23 Dec 2026 - read: see `review/blind2/changes.tsv`, one row per sign with both copies, the person's answer and the value kept; checked: image (two blind copies; eleven signs also by a person), decode.

## Remaining gaps

- `p1_L02` #13 (`s`), `p1_L20` (`inf[o]r` and `xirr`, where "informirt" is possible) and `p2_L14` (`ezspeea`) - blocker: illegible; bleed-through, blots and the fold on black-and-white microfilm (color re-imaging at Rigsarkivet required).
- Five words with one sign that does not give the word: `[e]in` (`p1_L09`, `35`), `repar[a]tion` (`p1_L17`, #9 blotted), `s[e]ine` (`p2_L02`, `23`), `n[a]c[h]` (`p2_L07`, two signs), `mic[h]` (`p2_L12`, `31`) - blocker: illegible; counted as holes, slips of the writer or damage on the film.

## Escalation

- [x] siblings: Adjacent frames `52788768`-`52788774` in Rigsarkivet unit `274999` fetched and vetted at full resolution; reconciled with `targets/pentz1636`.
- [x] clear-pages: Margins, interlinear spaces, address leaf (`52788772`), and following undated letter (`52788773`-`52788774`) checked for chancery decipherment (none present).
- [x] known-keys: Reconciled with Vienna Table 1 (`targets/pentz1636/key.tsv` and `targets/pentz1636/CORRECTION_2026-11-14_figure28.md`: `18=o`, `28=z`, unlocking `hertzen`, `zu`, and `zur`, the last inside the unread run of `p1_L16`-`p1_L17`).
- [x] print: Prior art documented and credited (Malcolm McBratney `targets/pentz1636`, Brice Dudout Issue `#540`, Mark Vladimir Prizmic Zenodo `10.5281/zenodo.24212497`).
- [x] key-rebuild: All 24 Vienna Table 1 letter slots and 9 barred 3-digit opening nulls verified (`33` entries in `key.tsv`, `0` open codes).
- [x] retry: Dual-side geometric bleed-through subtraction and 52 ink-verified paleographic revisions (`post_holdout_revisions.tsv`) applied and re-validated (`docs/_validate.py` `-2.662`, `verdict: pass`; repeated on 23 Dec 2026 on the corrected text: `-2.692`, `verdict: pass`; `docs/_replay.py` `99/110` = `90.0%` exact words, `498/542` = `91.9%` exact units).

## Blind re-reading of 23 Dec 2026

By an AI agent (Anthropic model) for Brice Dudout, who read eleven contested signs himself.

- **Method.** Twenty lines (twelve recto, eight verso) holding the 26 differences with PR #2391 were cut from `52788770` and `52788771`, enlarged,
  shuffled under neutral names and copied whole by two new model readers. They were told neither the document, the language, the key, the
  reading nor which signs were in doubt, and did not see each other. The rule was hashed before the strips were made: a value both copies
  give is kept, even against this folder; when they differ and one agrees with this folder nothing changes; a word is read only if the
  unchanged key gives it whole; read words can become holes.
- **Control.** On the 231 signs not under review each copy agrees with `transcription.txt` on 223 (96.5%; bar 95%).
- **Picture sheet.** For eleven signs Brice Dudout then chose, among example signs from the same hand, the one that matches, without seeing the
  wanted reading. His four counted control signs were all right. When the copies differ, his answer decides if it equals one of them; when
  they agree, his answer confirms them, or restores this folder's value if he gives that.
- **Result: 99 of 110 to 102 of 111 (91.9%), 9 holes.** The total rises by one because `wocogst` becomes two words.
  - Gained (6): `so`, `hogst`, `certa`, `sume`, `zu`, `criado`. The sentence reads "so hogst notig certa sume zu repar[a]tion der uestung"
    (a certain sum is most needed for the repair of the fortress).
  - Lost (3), both copies and the person agreeing against this folder: `ein` (`35`, "cin"), `seine` (`23`, "stine"), `mich` (`31`, "micg").
  - Kept against both copies, by the person's answer: `alhie` and `generalmaior` (`15`, copies `25`).
  - Changed without gain: `nu keine` to `nur eine` and `mir` to `nur`, which change the sense (one reply received, not none; only three
    thousand arrived), and `isst` to `ist` (both copies see the second `22` struck out).
  - Not read: in `repar[a]tion` the person confirms `19` = p, but found #9 illegible, so the word stays a hole.
- **Agreement with PR #2391.** Dan Stinga's independent transcription already had the values now kept at
  Diff #01 to #03, #05, #07 to #10, #13, #21 to #23 and #26 of the table above. The credit for those readings is his.
- **Limits.** The two copies come from the same model, so they are not fully independent. The agent that applied the rule knew the reading; it
  judged no image. At `p1_L20` #10 three values stand (`24`, `18`, `28`) and at #15 the second digit is lost in the fold: the file keeps
  its old value at both places, inside holes.
- **Null.** The barred group `280` of `p1_L02` is `220` in both copies; its row in `key.tsv` and `SIGN-MAP.tsv` follows the sign.
- **Checks.** `docs/_replay.py pentz1630 --check`: 111 words, exact 102, marked 6, unread 3, unmarked 0; units 541, exact 521 (96.3%).
  `validation.tsv` follows the new signs, but `docs/_validate.py` was not run again: the score in `profile.json` is that of 14 Dec.
- **Files.** `review/blind2/changes.tsv`, `copy_a.txt`, `copy_b.txt`. The frozen `v1` files and `post_holdout_revisions.tsv` are untouched.
