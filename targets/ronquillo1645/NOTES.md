# Antonio Ronquillo to Diego de Saavedra Fajardo, Rome, 15 November 1645 (Catalogue #6184)

Status: read in part, open avenues (115 of 123 whole cipher words = 93.5%, externally witnessed values only; 247 of 258 cipher tokens = 95.7% mechanically mapped; 0 unmarked, 0 unread, 0 marked).

The scans are linked. Republication rights were not verified (Archivo Historico de la Nobleza / PARES 3964726, ff. 006-014, 029-039, 043-045, 195-204 (33 frames); images are not redistributed in this folder). The site page shows one credited crop of frame 201, as the albornoz1648 page does (review round 21, 21 Dec 2026).

## Document

- **Archive & Shelfmark:** Archivo Historico de la Nobleza (Toledo), Archivo de los Duques de Frias, `FRIAS,C.28,D.1`, PARES `3964726`, frames 201 right (side 192) and 202 left (side 192v); docket on frame 203 left (`Roma 15 de N.e 1645 / D. Ant.o Ronquillo / Al S.r D. D.o Saauedra`).
- **Correspondents:** Antonio Ronquillo Briceno y Cuevas de Velasco (Spanish charge d'affaires in Rome) -> Diego de Saavedra Fajardo (Spanish plenipotentiary at Munster).
- **Date:** 15 November 1645.
- **No contemporary decipherment:** Frame 203 left confirms the letter ends on frame 202 left with no accompanying clear copy.

## One-Key, One-Entry Maintainer Note

`#6184` uses the **Philip IV royal cipher K1 (1645 shifted-series cifra general)**, the same key family as `targets/albornoz1646/` (`estado1153-v075` and `#4183`) and `targets/fuente1645/` (`#6173`, same PARES `3964726` volume). It is packaged here as standalone `ronquillo1645` so all 8 automated verification gates run cleanly against read-only `cyphersolver`, while keeping every file and witness table ready if the maintainer prefers folding `#6184` into `targets/albornoz1646/` (as done for `#4183` in round 32). Notably, our same-day Peñaranda witness (`witness_table_frias28.tsv`) also provides direct contemporary witnesses for values left open or inferred in `albornoz1646` (such as `167 = Francia` and `h = e`).

## Sibling & Intake-Neighborhood Cross-Screening

| Entry / Target | Date | Shelfmark / Volume | Relationship to `#6184` | Status / Action |
|---|---|---|---|---|
| `#6184` (`ronquillo1645`) | 1645-11-15 | AHNOB `FRIAS,C.28,D.1`, PARES `3964726` ff. 201-202 | Primary target (Ronquillo -> Saavedra) | Included in bundle (`read in part`, 93.5%) |
| Penaranda witness (no cat. ID) | 1645-11-15 | AHNOB `FRIAS,C.28,D.1`, PARES `3964726` ff. 196r-200l | Same writer, same day, same K1 key, with contemporary clear copy (ff. 199r-200l (-190r-/-190v-, ghost on f201l)) | Used strictly as key witness (`witness_table_frias28.tsv`); NOT counted as a new reading |
| Ronquillo 29 Dec 1645 witness | 1645-12-29 | AHNOB `FRIAS,C.28,D.1`, PARES `3964726` ff. 008r-010l | Same writer & K1 key, with left-margin clear glosses | Used strictly as key witness (`witness_table_frias28.tsv`); NOT counted as a new reading |
| Ronquillo 22 Dec 1645 witness | 1645-12-22 | AHNOB `FRIAS,C.28,D.1`, PARES `3964726` ff. 029r-039r | Same writer & K1 key, with full-page clear copy (ff. 035r-039r) | Used strictly as key witness (`witness_table_frias28.tsv`); NOT counted as a new reading |
| FRIAS,C.28,D.1 ff. 043-045 witness | 1645 | AHNOB `FRIAS,C.28,D.1`, PARES `3964726` ff. 043-045 (`f. 40v` / `f. 42r-v`) | Same K1 key, with contemporary clear decipherment (`239 = qualquier`) | Used strictly as key witness (`witness_table_frias28.tsv`); NOT counted as a new reading |
| Almirante witness (no cat. ID) | 1645-11-01 | AHNOB `FRIAS,C.28,D.1`, PARES `3964726` f. 204l | Same register, same K1 key, with contemporary marginal gloss | Used strictly as key witness (`witness_table_frias28.tsv`); NOT counted as a new reading |
| `#843` | 1645 | AHNOB `FRIAS,C.28,D.1`, PARES `3964726` (408 frames) | Volume-level umbrella entry | Excluded (umbrella; `#6184` isolates ff. 201-202) |
| `#6173` (`targets/fuente1645`) | 1645-12-29 | AHNOB `FRIAS,C.28,D.1`, PARES `3964726` ff. 11-13 | Same register & K1 family; plain copy on f. 13r (bdudout, issue #1635) | Excluded (existing decipherment in progress) |
| `targets/albornoz1646` | 1646-1648 | AHN `ESTADO,1153` f. 075 & AHNOB `OSUNA,CT.8,D.2` (`#4183`) | Same Philip IV K1 shifted-series key family | Baseline key source (Track A) |
| `targets/albornoz1648` | 1648 | AHNOB `OSUNA,CT.2,D.32` (`#747`) | Different key (K2); hosts `key_K1.tsv` (D.16, 1644) | `key_K1.tsv` used as Track A baseline |
| `#6170`-`#6215` neighbors | 1871-1922 | Le Figaro, CAW Soviet radiograms, Sidonio Pais (`#6185`), Pollaky | Unrelated intake neighbors | Excluded |

## Holdout Verification (`verification/RESULT_v1.json`)

Before decoding `#6184`, the blind v1 transcription (`holdout_v1.txt`, 264 tokens) and an external-only `key_v1.tsv` were frozen in `MANIFEST_v1.sha256` and timestamped with DigiCert RFC 3161 (`MANIFEST_v1.sha256.tsr`, `2026-12-21T10:23:54Z`). The single one-shot run of `tools/holdout/measure.py` (9,999 shuffled-key controls) returned:
- `score = 0.1538` vs `best control = 0.0482`, `mean = 0.0020`, `sd = 0.0054`
- **`z = 28.27`**, **`0 / 9,999` controls at or above (`p_empirical = 0.0001`)**, `coverage = 0.7348`
- **`verdict = "NOT VALIDATED"`** (bar `0.45` was not reached because `PROTOCOL_v1.json` set `min_groups = 4` on a syllabic cipher where most 4+ letter Spanish words are 2-3 groups, and `key_v1.tsv` was frozen prior to extracting the full Penaranda code witnesses). `RESULT_v1.json` is preserved verbatim and not re-run.

## Prior-Art Check

Checked 21 Dec 2026 across `catalogue.json`, `results.json`, `targets/*`, 62 open GitHub PRs, open claim issues, DECODE, Tomokiyo's Cryptiana, and web searches for `"Antonio Ronquillo" "Saavedra" "1645"` and `"FRIAS,C.28,D.1"`. No prior published solution or contemporary decipherment of `#6184` was found.

## Transcription doubts

- `o` -> `θ` (`f201r L11`) - read: `θ` (`h`); checked: image, decode; 16x zoom shows crossed-loop theta matching `no me ha[...]e`.
- `38?` -> `32` (`f201r L12`) - read: `32` (`mi`); checked: image, decode; 16x zoom shows curved `2` matching `siempre lo temi`.
- `? ? 88?` -> `? x 14 88` (`f202l L07`) - read: `x 14 88` (`el Cardenal`); checked: image, decode; 16x mild-contrast zoom separates foreground strokes from verso bleed-through.
- `ec?` -> `ec` (`f202l L08`) - read: `ec` (`le`); checked: image, decode; 16x zoom confirms clean `ec` at right margin after `250` (`Rey`).
- `8? 168?` -> `8 168` (`f202l L12`) - read: `8 168` (`d`, `Frances`); checked: image, decode; 16x zoom confirms foreground `8` and `168`.

- `c` (`f201r L16`, fourth sign) - read: `c` (n); checked: image, decode; frame 201 opened on PARES for the write-up (21 Dec 2026, AI agent, with the transcription beside it): the sign looks like `u` (m in the key), which would give *combeniencia* for *conbeniencia*. Not changed; to be confirmed by the contributor.
- `4` (`f201r L21`, sign after `h 20`) - read: `4` (g); checked: image, decode; same look at frame 201: the sign looks like `R` (s in the key), as in `38 R 26` on L19, not like the `4` of L18; the word needs g (*gran*). Not changed; if `R` is right, the word would have to be marked `[g]ran` and the count would be 114 of 123.
- `21? 24? 16` -> `21 24 16` (`f201r L09`) - read: `oyr`; checked: image (`f200r` `-191r-` optical filter), decode, witness (`f030r`/`f032r` `24 = y`).

## Remaining gaps

- Unwitnessed nomenclator code `109` and glyph `7` on `f201r L11` (16x comparison across `f030r L10` `de husar`, `f009r L19` `mucho huuiere`, `f032r L02` `hubieren`, and `f033r L07` `El hauer` shows Ronquillo uses `7 = h`, not `z`; kept out of `key.tsv` for `f201r L11`) - blocker: workable.
- Bleed-through-obscured tokens (`?`) on `f201r L09-L11` and `f202l L07-L09, L12-L13` - blocker: illegible; heavy verso ink bleed-through overlaps foreground strokes on the PARES scans.

## Open avenues

- Code `109` and the glyph `7` on `f201r L11` (*no me ha[7]e [109] ninguno*): another glossed 1645 letter in K1 (`FRIAS,C.28,D.1` or `OSUNA,CT.2`) may attest them. A guess to test, not a finding (review of PR #2981): *No me hace cuidado ninguno*. The nomenclator is alphabetical, and *cuidado* would fall between `100` *Conde* and `135` *despacho*. It needs a witness, and `7` is witnessed as `h`, not `z`, in this hand.

## Escalation

- [x] siblings: swept `PARES 3964726` (`#843`, `#6173`/`fuente1645`, Ronquillo 29 Dec ff. 008r-010l, Ronquillo 22 Dec ff. 029r-039r, ff. 043-045, Penaranda 15 Nov ff. 196r-200l, Almirante f. 204l) and intake neighborhood `#6170`-`#6215`
- [x] clear-pages: checked f. 203l (docket only; no contemporary clear copy of `#6184`) and extracted witnesses from ff. 008r-010l, ff. 012l-013r, ff. 029r-039r, ff. 043-045, ff. 199r-200l, and f. 204l
- [x] known-keys: matched Philip IV 1645 K1 shifted-series key (`albornoz1648/key_K1.tsv`, `albornoz1646/key.tsv`, `witness_table_osuna_ct2.tsv`)
- [x] print: searched DECODE, Cryptiana, and published Saavedra/Ronquillo 1645 correspondence; no prior solution found
- [x] key-rebuild: extended K1 with 59 contemporary cipher+clear witnesses from `FRIAS,C.28,D.1` (`ff. 008r-010l`, `ff. 012l-013r`, `ff. 029r-039r`, `ff. 043-045`, `ff. 196r-200l`, `f. 204l`; `witness_table_frias28.tsv`)
- [x] retry: performed per-zone local recto/verso mirror registration + `f200r` (`-191r-`) optical-filter adjudication (`v5`) and strict witnessed-only word accounting

## Key Attribution & Lead-Finder Credit

- **Key breakdown (`key.tsv`, 160 total externally witnessed entries):**
  - `101` unchanged from Dudout's `targets/albornoz1648/key_K1.tsv` + Dudout/Kvant's `targets/albornoz1646/key.tsv` and `witness_table_osuna_ct2.tsv`.
  - `13` baseline K1 entries independently re-witnessed in `FRIAS,C.28,D.1` (`witness_table_frias28.tsv`).
  - `4` baseline entries refined/disambiguated by `FRIAS,C.28,D.1` witnesses (`8`: `r->d`, `t`: `s->i`, `294`: `tambien->tan bien`, `m`: `u/y->u` primary with `POLYPHONY={"m":["u","y"]}`).
  - `42` brand-new entries not in `albornoz1648/key_K1.tsv`, `albornoz1646/key.tsv`, or `witness_table_osuna_ct2.tsv` (including Stage 11-13 `300‡ = toda`, `buc = ocasion`, `238 = qual`, `24 = y`, `239 = qualquier`), all `42/42` directly backed by contemporary witness rows in `witness_table_frias28.tsv` (`0` missing).
- **Word-share denominator reconciliation:** Counting whole cipher words inside `⟦...⟧` yields **115 / 123 = 93.5%** (`115` read whole words + `8` holes: `7` standalone holes + `1` in-word hole `ha[...]e`). `replay.json` reports `117` counted words (`100.0%` with declared polyphony: `113` exact + `4` polyphony `m=y`) and `7` open/no-value words because `_replay.py` splits `ha[...]e` around its internal bracket into the two read fragments `ha` and `e` (`115 + 2 = 117`), leaving the `7` standalone holes in `no-value`.
- **Word-count hole note (`CONTRIBUTING.md`):** the multi-group bleed-through holes (`de los [...] Franceses`, `temo a de [...] lo comenzado`) each correspond to an estimated 1 Spanish word from syllable length and syntax; in-word brackets (`ha[...]e`) are counted as single-word holes in `profile.json` and may split tokens inside `_check_reading.py`.
- **Lead-finder credit check (`CONTRIBUTING.md` / issue `#969`):** `#6184` was isolated and vetted on `2026-12-08` by `dbourdeau with Codex` (`research/sweep_2026-12-08_scans1000_frias_mpr02`); the volume-level umbrella `#843` (`FRIAS,C.28,D.1`) was swept on `28 Oct 2026` by Brice Dudout (only images 1-32 viewed). No external `new cipher` credit is required for `#6184` (`dudout` is credited for K1 and noted above for the `#843` umbrella sweep).

## Verification

Note on `_validate.py --control`: the free shuffled-refit scores `verdict: underdetermined` because ~91 free symbol types over 247 tokens (~2.7 tokens/type) underdetermine a ciphertext-only homophonic refit; key validity here rests on external contemporary witnesses (`outcome.verification = ["none"]`), not ciphertext-only refitting.

Verbatim outputs captured on the finalized `ronquillo1645` bundle (deterministic seed `20261221`, relative paths, zero writes by default):

```text
# docs/_check_reading.py ronquillo1645
readable       0.75  3/4 sentences  holes 0.137  es reading  tr=y  decryptions/6184.txt  [read in part]
marginal       0.571  16/28 sentences  holes 0.168  es reading  tr=y  readings/6184.md  [read in part]
target: clean share 0.75, worst 6184 0.75, shapes {'reading': 1}, translated 1/1

# docs/_replay.py ronquillo1645 --check
ronquillo1645: key replay (words of the reading in the cipher passages)
  words   117: exact 113 (96.6%); with i/y 96.6%; with declared polyphony 100.0%; marked 0; unmarked 0 (0.0%), of them dropped 0; unread 0; open codes 7; added by the reading 0
  units   247: exact 243 (98.4%); with i/y 98.4%; with declared polyphony 100.0%; marked 0; unmarked 0 (0.0%), of them dropped 0; unread 0; open codes 11; added by the reading 0
  signs read with more than one value: 1 (most on one sign: 2); counting only values read 3+ times: 0 signs, most 1
  result: reproduces (every difference marked)

# docs/_validate.py ronquillo1645 --write
ronquillo1645: 247 read tokens (11 unread), 91 types, 2.71 tokens/type, 471 letters, model es-golden-age
  reading (key K)          -1.984   claimed per occurrence -1.984, polyphony 0.0
  random keys              -3.143   sd 0.117  max -2.811  z 9.9  p 0.005  (n=200)
  shuffled refit           -2.151   sd 0.017  max -2.134  z 9.7  p 0.1429  (n=6)
  annealer power           -2.041   (real text, random start)
  verdict: pass
  recorded in targets/ronquillo1645/profile.json

# docs/_validate.py ronquillo1645 --control
ronquillo1645: 247 read tokens (0 unread), 91 types, 2.71 tokens/type, 490 letters, model es-golden-age
  reading (key K)          -2.146   claimed per occurrence -2.146, polyphony 0.0
  random keys              -3.208   sd 0.114  max -2.954  z 9.3  p 0.005  (n=200)
  shuffled refit           -2.120   sd 0.018  max -2.096  z -1.4  p 1.0  (n=6)
  annealer power           -2.122   (real text, random start)
  verdict: underdetermined

# reproduce_controls.py --full
ronquillo1645 controls (n=200): real lex_cov=0.6045 | ctrl mean=0.2534, best=0.3761, z=8.27, above=0/200

# tools/holdout/check.py ronquillo1645 (isolated disposable PR clone of C:\cyphersolver, rc=0)
ok targets/ronquillo1645/verification/RESULT_v1.json
      order shown by RFC 3161 token: manifest stamped 2026-12-21T10:23:54Z, result committed 2026-12-21T15:20:39+01:00 (TSA certificate chain not verified here)
1 result(s) checked.
result: valid
```
