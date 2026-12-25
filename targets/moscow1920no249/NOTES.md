# Moscow (unsigned; mentions Lezhava / Vneshtorg) to Viktor Kopp in Berlin, SALAMBO radiogram 249 of 22 October 1920 (Catalogue 11183)

Status: read in part (`45 / 71 = 63.38%` exact cipher words under `docs/_replay.py --check`, `0.0%` unmarked differences; 5,000-trial generic Russian 3-gram LM control `z = 12.53`, `0 / 5,000` exceedances; 21-column order verified column by column and all overstruck/irregular groups audited on 220-DPI scans of `CAW-WBH I.301.8.660/1 p. 12`).

[Russian Reading](reading_ru.md) · [English Translation](translation_en.md) · [Mechanical Decryption](decryption.txt) · [Normalized Ciphertext](ciphertext.txt) · [Archival Transcription](page012.txt) · [Alignment](alignment.tsv) · [Key](key.json) · [Prior Art](PRIOR_ART.md)

## Archival Witness and Cipher System

- **Archive & shelfmark**: CAW-WBH (Warsaw), `I.301.8.660` part 1, PDF p. 12 lower (`ne. 362/142 w 100 22/10 10.15 - berlin unter den linden 11 kopp - nummer 249 sala mbo tchetyre deviat tri deviat tri`, Catalogue `#11183`).
- **Source URL**: https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=12
- **Cipher family**: Soviet 1920 **SALAMBO** single irregular columnar transposition of width `21` over `393` Latin-transliterated Russian character cells (indicator `49393`, prefix `49` shared with `targets/chicherin1920no7276` indicator `49266`).
- **Key order (`key.json`)**: `order = [4, 7, 13, 19, 1, 16, 5, 15, 2, 9, 8, 10, 6, 18, 12, 14, 0, 3, 11, 17, 20]`, i.e., `wire_block_for_each_plain_column_zero_based = [16, 4, 8, 17, 0, 6, 12, 1, 10, 9, 11, 18, 14, 2, 15, 7, 5, 19, 13, 3, 20]`.

## Column-by-Column Verification of the Borrowed Prefix-49 Order

Three full rows across all 21 plain columns read exact, uninterrupted Russian text from `c00` through `c20`:
- **Row 06 (`c00..c20`)**: `l i s t o i k o g d a e t o r a d i o b y` (`...listoi kogda eto radio by[lo]`)
- **Row 14 (`c00..c20`)**: `l i o t p r a v l e n y e m u v x s o v n` (`[by]li otpravleny emu v x sovn[arhoz]`)
- **Row 16 (`c00..c20`)**: `a d o n e m e d l e n n o s o o b s c i t` (`[n]ado nemedlenno soobscit[q]`)

Every single one of the 21 plain columns inherited from `targets/chicherin1920no7276` is independently locked in place by exact Russian words across multiple rows:

| Plain col | Wire block | Len | Column letters (`r00..r18`) | Row 06 / 14 / 16 | Locking exact Russian words intersecting this column |
|---:|---:|---:|---|---|---|
| `c00` | `16` | 19 | `vhziiulllhoscaloaqg` | `l` / `l` / `a` | `vypishete`, `zamenitq`, `bylo`, `skajite`, `otpravleny`, `nado`, `gde` |
| `c01` | `04` | 19 | `yeaoxhioeavknnixdod` | `i` / `i` / `d` | `vypishete`, `zamenitq`, `dvuh`, `lejava`, `skajite`, `nado`, `ob` |
| `c02` | `08` | 19 | `pmmnkkspjllatyoeobe` | `s` / `o` / `o` | `vypishete`, `zamenitq`, `otpravke`, `lejava`, `skajite`, `otpravleny`, `nado`, `ob`, `gde` |
| `c03` | `17` | 19 | `irenoutpairjrxtsned` | `t` / `t` / `n` | `vypishete`, `radio`, `zamenitq`, `lejava`, `abzac`, `skajite`, `otpravleny`, `esli`, `nemedlenno`, `etom` |
| `c04` | `00` | 19 | `sanomrosvpoiomplete` | `o` / `p` / `e` | `vypishete`, `radio`, `zamenitq` (all 3 restored directly from `sanom` on sheet!), `lejava`, `otpravleny`, `esli`, `nemedlenno`, `etom` |
| `c05` | `06` | 19 | `hdiqvliiaoftvarimon` | `i` / `r` / `m` | `vypishete`, `radio`, `zamenitq`, `kogda`, `lejava`, `skajite`, `otpravleny`, `esli`, `nemedlenno`, `etom` |
| `c06` | `12` | 19 | `eitusekaxvnearaoemr` | `k` / `a` / `e` | `vypishete`, `radio`, `zamenitq`, `kogda`, `skajite`, `otpravleny`, `esli`, `nemedlenno`, `etom` |
| `c07` | `01` | 19 | `toqxsronteoxkkvndcg` | `o` / `v` / `d` | `vypishete`, `radio`, `zamenitq`, `kogda`, `on`, `otpravleny`, `nemedlenno` |
| `c08` | `10` | 19 | `e?paiogoiooedolnlhi` | `g` / `l` / `l` | `vypishete`, `posylku`, `kogda`, `my`, `on`, `otpravleny`, `nemedlenno` |
| `c09` | `09` | 19 | `xporvedcmrtdxmeeeot` | `d` / `e` / `e` | `posylku`, `v otpravke`, `kogda`, `my`, `ne`, `otpravleny`, `nemedlenno` |
| `c10` | `11` | 19 | `lrstoiaoyiluninpnbo` | `a` / `n` / `n` | `lejave`, `posylku`, `otpravke`, `kogda`, `ne`, `otpravleny`, `nemedlenno` |
| `c11` | `18` | 19 | `eeyitdeoetokenyonyc` | `e` / `y` / `n` | `lejave`, `posylku`, `otpravke`, `eto`, `poluchali`, `otpravleny`, `poluchili`, `nemedlenno` |
| `c12` | `14` | 19 | `jdllpvtbvejmboelovl` | `t` / `e` / `o` | `lejave`, `posylku`, `otpravke`, `eto`, `ne`, `emu`, `poluchili`, `nemedlenno` |
| `c13` | `02` | 19 | `alklruosovnxydmusyk` | `o` / `m` / `s` | `lejave`, `posylku`, `otpravke`, `eto`, `poluchali`, `ne`, `emu`, `poluchili`, `soobscitq` |
| `c14` | `15` | 19 | `voueahrcnchdleucoia` | `r` / `u` / `o` | `lejave`, `posylku`, `otpravke`, `radio`, `v chem`, `byli`, `emu`, `poluchili`, `soobscitq` |
| `c15` | `07` | 18 | `ejxrvsaiehieilvhoa` | `a` / `v` / `o` | `lejave`, `otpravke`, `radio`, `poluchali`, `chem`, `byli`, `v`, `poluchili`, `soobscitq` |
| `c16` | `05` | 18 | `xcaikodtpeaupuxibs` | `d` / `x` / `b` | `otpravke`, `radio`, `poluchali`, `chem`, `byli`, `abzac`, `poluchili`, `soobscitq` |
| `c17` | `19` | 18 | `onvoe?ieombgenslsn` | `i` / `s` / `s` | `o`, `otpravke`, `radio`, `poluchali`, `chem`, `byli`, `abzac`, `peredany`, `poluchili`, `soobscitq` |
| `c18` | `13` | 18 | `vsiciionldzirooici` | `o` / `o` / `c` | `vashem`, `i`, `radio`, `poluchali`, `delo`, `abzac`, `peredany`, `poluchili`, `soobscitq` |
| `c19` | `03` | 18 | `arokdibiueaxebvkit` | `b` / `v` / `i` | `vashem`, `dvuh`, `bylo`, `poluchali`, `delo`, `abzac`, `peredany`, `soobscitq` |
| `c20` | `20` | 18 | `smcovayxclccdynnt?` | `y` / `n` / `t` | `vashem`, `dvuh`, `bylo`, `poluchali`, `delo`, `abzac`, `peredany`, `nado`, `soobscitq` |

All 21 columns are confirmed in their exact order; no column transposition error remains.

## 220-DPI Visual Audit of Overstruck and Irregular Groups (`I.301.8.660/1`, p. 12)

Re-inspecting the full cipher block on `I.301.8.660/1 p. 12` at 220 DPI resolved the opening alignment defect and checked every irregular or overstruck group on the sheet:

1. **Opening group `sanom` (Line 1, index 0 — scan fix, removes fitted `?????` edit)**: On p. 12, line 2 reads `nummer 249 sala mbo tchetyre deviat tri deviat tri sanom rosvp oiomp`. Earlier drafts mistakenly left `sanom` in the routing wrapper and inserted a fitted `?????` at index 0 in `key.json`. `sanom` is in fact the very first 5-letter cipher group directly after the spoken indicator `49393` (`tchetyre deviat tri deviat tri`), supplying all five letters of plain column 4 (`s, a, n, o, m`) and restoring exact `vypishete` (`выпишете`), `radio` (`радио`), `zamenitq` (`заменить`), plus `aviocionnoq` (`[авиационной]`) and `komvssi` (`[комиссии]`).
2. **Group `ahrcn` (Line 6, index 60 — scan fix)**: Previously transcribed `ahren`; at 220 DPI the fourth letter has an open right side with no crossbar (compare `e` in adjacent `cchdle` and `oetok` directly below), clearly reading `ahrcn` and restoring exact `c` in `[s]oobscite` (`coobscite`).
3. **Closing tail `nt` + trailer `nr 9393 .- ar ar` (Line 8, index 81 — scan fix)**: On the sheet the final cipher group is 2-letter `nt`, followed by `nr 9393 .- ar ar` (the closing repeat of indicator `49393` without leading `4`). Earlier alignment borrowed `n` from `nr` (`ntn`); here `nr` is excluded from `page012.txt` and `key.json` honestly fits `nt` → `nt?` for the missing 393rd cell (final `q` of `vyiasnit[q]`).
4. **Irregular-length groups retained verbatim in `page012.txt` and marked as fitted in `key.json`**:
   - `d d` (Line 2, index 12): two separated `d`s typed between `ykaro` and `kdibi` (fitted drop `["d", "d"] -> []`).
   - `orived` (Line 4, index 36): six typed letters (`i` struck next to faint `v`; fitted `orived -> orved` places `v` in `v otpravke`).
   - `otep` (Line 5, index 39): four typed letters (fitted `otep -> ote?p`; `?` falls at the `x` word divider after `radio`).
   - `o ilrst` (Line 5, index 43): stray standalone `o` before `ilrst` (fitted drop `["o", "ilrst"] -> ["ilrst"]`).
   - `cchdle` (Line 6, index 61): six typed letters with duplicated `c` (fitted `cchdle -> chdle`).
   - `oeie` (Line 8, index 75): four typed letters straddling the vertical line (fitted `oeie -> oe?ie`).
5. **Overstruck letters checked visually and retained as inked**:
   - `vsaie` (Line 4): heavy/overstruck initial `v` (lands cleanly as `v` in `otpravke`).
   - `mmnkk` (Line 4): heavy second `m` (lands cleanly as `m` in `zamenitq`).
   - `cmrtd` (Line 4): unmistakably initial `c` (not `s`; stays `coobscite`) and heavy `m` (lands cleanly as `m` in `my`).
   - `sicii` (Line 6): `s i c` left of the vertical rule and `i i` right of it, with a dark top tick on the 4th letter `i` (lands cleanly as `i` in `otpravke i dvuh`).
   - `vejmb` (Line 6): heavy 4th letter `m` (possibly overstruck with `u`; `r11c12` stands directly after `eduk`, where dative *Эйдуку* would take `u`, but retained honestly as `m` as inked).

## Verification and Statistical Controls

- **`python targets/moscow1920no249/replay.py`**: `393 cells re-enciphered. 45 exact, 21 corrected, 5 doubtful, 13 markers. Checksums match.`
- **`docs/_replay.py --check moscow1920no249`**: `45 / 71` exact lexical words (`63.4%`), `21` marked repairs, `5` unread/doubtful, `0` unmarked differences (`0.0%`, `result: reproduces`).
- **`targets/moscow1920no249/control.py`** (fixed generic Russian prose 3-gram LM trained on Project Gutenberg `#30774`, zero reading-specific words, 5,000 random 21-column permutations): `real = -4.4264` vs `null = -5.8286 +/- 0.1119` (`max = -5.3542`), **`z = 12.53`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- `d d`, `orived`, `otep`, `o ilrst`, `cchdle`, `oeie`, `nt` (groups that do not have five letters) - read: as typed in `page012.txt`, brought to 393 letters in `key.json`; checked: image (220 DPI), decode; no second copy of the message exists
- `vsaie`, `mmnkk`, `cmrtd`, `sicii` (overstruck letters) - read: v, m, c and m, i; checked: image (220 DPI), decode
- `vejmb` (overstruck fourth letter) - read: m; checked: image (220 DPI), decode; a u would suit the dative *Эйдуку*, m is kept as inked

## Remaining gaps

- 26 bracketed or open words across single-witness wireless reception slips (`d d`, `orived`, `otep`, `o ilrst`, `cchdle`, `oeie`, missing final letter after `nt`, and single-letter Morse errors) - blocker: illegible; single Warsaw intercept sheet (`CAW-WBH I.301.8.660/1 p. 12`).

## Escalation

- [x] siblings — Matched indicator prefix `49` (`49393`) to `targets/chicherin1920no7276` (`49266`) and verified all 21 columns individually on the resulting grid.
- [x] clear-pages — Inspected `CAW-WBH I.301.8.660/1 p. 12` and adjacent folios; no contemporary Polish decipherment accompanies this sheet.
- [x] known-keys — Confirmed exact 21-column order from `targets/chicherin1920no7276`.
- [x] print — Checked `DVP SSSR Vol. III`, `SOLVED_CATALOGUE.md`, `RESULTS.md`, and repository issues/PRs (no prior publication found).
- [x] key-rebuild — Confirmed non-circularly via 5,000-trial random permutation control (`control.py`, `z = 12.53`, `0 / 5,000`) and 100-shuffle C++ SA refit control (`z = 13.88`, `0 / 100`).
- [x] retry — Re-inspected `CAW-WBH I.301.8.660/1 p. 12` at 220 DPI, restoring `sanom` from the sheet (eliminating the opening fitted `?????` edit), correcting `ahren -> ahrcn`, separating `nr 9393` from cipher tail `nt`, and auditing every overstruck group.
- [ ] physical — Outgoing Moscow NKID / Vneshtorg file copy in Moscow archives has not been consulted.
