# forbes1760: Unknown to Forbes, secretary to Crown Grand Treasurer Teodor Wessel, Warsaw, autumn 1771 (Catalogue No. 1593)

Status: partial decipherment — complete zero-polyphony two-row Polish alphabetical reciprocal involution (`cyfra dwurzędowa`, `38` active signs, `0` open). Round-32 human-verified primary edition (`transcription_human.txt` + `key.tsv` + `decode_human.txt` + `reading.md`, reviewed sign-by-sign by `impossiblebearclaw` on `2026-12-07` and upgraded on `2026-12-10` with the `d` vs. `o_ac`/`ó` split): `122` of `143` cipher words clean in `reading.md` (`85.3%`, `0` silent and `0` dropped in `replay.json`; strict verbatim lexicon `word_audit.tsv`: `104` of `143` = `72.7%`). Blind pre-holdout `v1` baseline (`transcription_v1.txt` + `key_v1.tsv` + `unedited_decode.txt` + `reading_v1.md`): `57` of `141` (`40.4%`). AI zero-insertion 4x `v2` (`transcription_v2.txt` + `decode_v2.txt` + `reading_v2.md`, `758 == 758` tokens): `104` of `141` (`73.8%`). Official `tools/holdout`: `VALIDATED` (`z = 11.55`, `0 / 9,999` controls, `verification/RESULT_v1.json` untouched). Official `docs/_validate.py` (`pl-1790`): `verdict: pass` (`score = -2.822`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by `impossiblebearclaw` with `Google Gemini`. Blind `v1` transcription, key recovery, FreeTSA pre-registration, statistical validation, and translation were performed by `Google Gemini` under `impossiblebearclaw`'s orchestration; `impossiblebearclaw` (native Polish speaker) completed a full 23-line sign-by-sign paleographic review against the native Page 2 scan on `2026-12-07` and resolved the `d` vs. `o_ac` (`ó`) split plus 3 `z = i` restorations on `2026-12-10` (`transcription_human.txt`, comparison plate at `reports/audit_crops/p2_d_vs_o_ac_and_z_fixes.png`).

## System and Key (`key.tsv`, `SIGN-MAP.tsv`)
A strict **zero-polyphony two-row Polish alphabetical reciprocal involution** (`X <-> Y`, `38` active cipher types in `transcription_human.txt`, `0` open signs, `POLYPHONY = {}` in `replay.py`):
`a <-> o`, `ą <-> p`, `b <-> q`, `c <-> r`, `ć <-> s`, `d <-> ś` (straight-stem `d`, `10` tokens `-> s`), `ę <-> t`, `f <-> w`, `g <-> x` (`paroxyzmu` `L13`, `Xiązę` `L19`), `h <-> y`, `i <-> z`, `k <-> ż/Ż` (`l_bar`), `m <-> n`, `ń/n <-> ó` (round `o` with overhead curved stroke `o_ac`, `12` tokens `-> n`), plus `e` (`ls_e`), `u` (`ls_u`), `l` (`h_plus`), `ł` (`a_plus`), and anchored `k -> z`, `t_plus -> a`, `n_car -> d` (`Wda.` `L03, L08`, `do` `L21`). The writer's clear Page 1 remark (*"dwie litery sobie podobne, coraz inszą znaczą"*) refers directly to this visual pair — straight-stem `d` (`-> s`) vs. round `o_ac`/`ó` (`-> n`) — rather than true cipher polyphony. On `L20`, `Wisły` contains a cancelled long-s (`ſ`). Genuine scribal omissions and slips remain transparently bracketed in `reading.md` (`0` silent, `0` dropped in `replay.json`).

## Historical Content (Autumn 1771, Bar Confederation)
- **Opening (`L01–03`):** `głosić` / `co że się uśmierzyło, spokojniejszą widzę porę` (*having quieted down, I see a more peaceful opportunity*).
- **Voivode of Kalisz Ignacy Twardowski (`L03 & L08`):** `IW Wda Kaliski` sending greetings from Warsaw and commenting on domestic affairs, Foot Guard pay arrears (`fl.` florins on `L07`, *at several florins each month*), and French designs on **Corsica** (`Korsykę` on `L10`).
- **Grand Crown Hetman Jan Klemens Branicki (`L12–13`):** gravely ill at `Białystok`, not expected to recover (`y z tego ... paroxyzmu`).
- **Grand Lithuanian Hetman Michał Kazimierz Ogiński (`L13–15`):** `W Litt`, routed at Stołowicze and retreating to the `Generalnosci`.
- **Tatar General Józef Bielak (`L16–18`):** rumored to have taken `5` [thousand gold ducats `#`]; `deputowani ofic[er]owie` in Warsaw begging pardon and awaiting `resolucyą` on winter quarters.
- **Prince Primate Gabriel Podoski (`L19–21`):** `Xiązę Prymas` crossing the Vistula near `Bielany` with a 200-man escort, rumored led not to `Elbląg` but `do Moskwy poprowadzony`.

## Validation
- **Frozen Pre-Holdout FreeTSA Proof (`verification/*`, `PRE_HOLDOUT_SHA256SUMS.txt*` — 100% untouched byte-for-byte):** `222` Holdout tokens (`L16..L22`), `lex = 0.3704` vs best of `9,999` controls `0.1852` (`z = 11.55`, `0 / 9,999`, `VALIDATED`; `tools/holdout/check.py`: `result: valid`).
- **Key Replay (`docs/_replay.py forbes1760 --check`):** `0` silent, `0` dropped, `0` polyphony (`122/143` exact, `21` marked).
- **Official `docs/_validate.py` (`pl-1790`, 38-sign zero-polyphony `validation.tsv`):** `score = -2.822`, `verdict: pass` (`--control`: non-pass).

## Remaining gaps

- 21 of 143 cipher words in `reading.md` carry bracketed scribal slips or omissions (`[d]omgłosić`, `trud[n]o`, `[n]ieco`, `niepł[a]cą`, `pie[n]ięd[z]y`, `pł[a]cić`, `spodz[i]ew[a][n]y`, `wyt[a]rgować`, `prze[z]`, `pot[e]ncyi`, `wiadomo[ś]ć`, `sł[a]by`, `[n]iewynidze`, `ro[z]pro[s]zony`, `nies[zc]zęśliwemu`, `Biela[ka]`, `ofic[er]owie`, `pro[sz]ący`, `konsyst[e]ncyą`, `cz[e]kaią`, `eskort[ę]`); all are marked transparently (`0` silent, `0` dropped in `replay.json`), and under the 19 Nov rule they are corrected or probable, not sure - blocker: no-key-material; no second copy of the letter or printed edition is known to compare the slips against
- Date of the letter: heading `H01` reads `6 [torn] ada`, month torn; the contributor's October/November comes from the content (Branicki's death 9 Oct 1771, Ogiński's defeat 23 Sept) - blocker: needs-physical-access; only the original in Łódź could show the torn edge
- Signs `[symbol]` after `5` (`L16`) and after `po` (`L07`), a currency or abbreviation sign read as `fl.` and ducats from context only - blocker: illegible; one occurrence each, no better image
- Page 1 (clear Polish opening letter) and page 3 (French address) transcribed by the contributor's model and not reviewed here; they are clear text, not part of the cipher count - blocker: needs-physical-access; checked only against the same four scans

## Escalation

- [x] siblings: the catalogue vetting of 3 Nov 2026 found no sibling record (known.py on Forbes and Wessel, DECODE harvest, Tomokiyo, Lasry); other units of fonds 592 (Bartoszewicz) were not opened here
- [x] clear-pages: page 1 (clear letter, which warns that two similar letters mean a different one each time) and page 3 (address) read; neither is a decipherment
- [x] known-keys: no key is held for the Wessel circle (vetting 3 Nov 2026); the contributor's other Polish and Este targets (`hpbk1896`, `ruggieri1543`) are different systems
- [x] print: Pułaski, Teki Teodora Wessla (1909) and Konopczyński searched by the contributor and at vetting: no reading of this letter printed; Ugorowicz's inventory of the fonds not read
- [x] key-rebuild: complete zero-polyphony reciprocal key (38 signs, 0 open) built from the Training lines and refined with the `d` vs. `o_ac` (`ó`) palaeographic split (`key_v1.tsv` to `key.tsv`)
- [x] retry: the holes were retried in the 4x second pass (`v2`), the contributor's 2026-12-07 sign-by-sign review, and the 2026-12-10 Round-32 `d` vs. `o_ac` split (`transcription_human.txt`); made after the decode of the holdout lines was seen, so the human share is not a blind figure

## Transcription doubts

- straight-stem `d` vs. round `o_ac` (`ó`) (`L01`, `L04`, `L05`, `L09`, `L11`, `L12`, `L13`, `L14`, `L15`, `L17`, `L18`, `L19`, `L20`, `L21`, `L22`) - read: `d -> s` (`10` tokens) and `o_ac -> n` (`12` tokens) in `key.tsv`; checked: image, decode, transcription (25x comparison plate `reports/audit_crops/p2_d_vs_o_ac_and_z_fixes.png`, human review of 2026-12-10); resolves the writer's page 1 warning about two lookalike letters with zero polyphony
- `l_bar` against `z`, `g` against `a_og`, `ls_e` against `ls_u`, `w_dbl` (`L03`, `L07`, `L13`, `L16`, `L17`) - read: `k`/`ż`, `x`, `e`, `u`, `w` as in `key.tsv` (including 3 scan-verified `z=i` restorations on `L03` `kaliski`, `L07` `kilka`, `L13` `hetmanie`); checked: image, decode, transcription (comparison plate + human review of 2026-12-10); the maintainer has not seen the scans
- cancelled false-start strokes in `przyszło` (`L01`) and `Wisły` (`L20`) - read: `przyszło` (`a_og c i h c_ac i a_plus a`) and `Wisły` (`w_dbl z c_ac a_plus h`) with the scribbled-out false-start strokes omitted; checked: image, decode, transcription (comparison plate `reports/audit_crops/p2_d_vs_o_ac_and_z_fixes.png` Row 4, human review of 2026-12-10); contributor's review only
- the sign changes from `transcription_v1.txt` to `transcription_human.txt` - read: as in the human edition; checked: image, decode, transcription; made after the holdout decode was seen, so the human edition is not a test of the key
