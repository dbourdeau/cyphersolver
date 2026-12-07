# forbes1760: Unknown to Forbes, secretary to Crown Grand Treasurer Teodor Wessel, Warsaw, autumn 1771 (Catalogue No. 1593)

Status: partial decipherment — complete two-row Polish alphabetical reciprocal involution (`cyfra dwurzędowa`). Human-verified primary edition (`transcription_human.txt` + `key.tsv` + `decode_human.txt` + `reading.md`, reviewed sign-by-sign by `impossiblebearclaw` on `2026-12-07`): `95` of `144` cipher words verbatim in external Polish/Latin corpus lexicon (`66.0%`). Blind pre-holdout `v1` baseline (`transcription_v1.txt` + `key_v1.tsv` + `unedited_decode.txt` + `reading_v1.md`): `57` of `141` (`40.4%`). AI zero-insertion 4x `v2` (`transcription_v2.txt` + `decode_v2.txt` + `reading_v2.md`, `758 == 758` tokens): `104` of `141` (`73.8%`). Official `tools/holdout`: `VALIDATED` (`z = 11.55`, `0 / 9,999` controls, `verification/RESULT_v1.json` untouched). Official `docs/_validate.py` (`pl-1790`): `verdict: pass` (`score = -2.897`).

Contributed by `impossiblebearclaw` with `Google Gemini`. Blind `v1` transcription, key recovery, FreeTSA pre-registration, statistical validation, and translation were performed by `Google Gemini` under `impossiblebearclaw`'s orchestration; `impossiblebearclaw` (native Polish speaker) completed a full 23-line sign-by-sign paleographic review against the native Page 2 scan on `2026-12-07` (`transcription_human.txt`).

## System and Key (`key.tsv`, `SIGN-MAP.tsv`)
A strict **two-row Polish alphabetical reciprocal involution** (`X <-> Y`, `37` active cipher types in `transcription_human.txt`, `0` open signs):
`a <-> o`, `ą <-> p`, `b <-> q`, `c <-> r`, `ć <-> s`, `d <-> ś`, `ę <-> t`, `f <-> w`, `g <-> x` (`paroxyzmu` `L13`, `Xiązę` `L19`), `h <-> y`, `i <-> z`, `k <-> ż/Ż` (`l_bar`), `m <-> n`, plus `e` (`ls_e`), `u` (`ls_u`), `l` (`h_plus`), `ł` (`a_plus`), and anchored `k -> z`, `t_plus -> a`, `n_car -> d` (`Wda.` `L03, L08`, `do` `L21`). The writer's clear Page 1 remark (*"dwie litery sobie podobne, coraz inszą znaczą"*) warns about cursive lookalikes and graphical polyphony on `d` (used for both `ś/s` and `n`, kept un-normalized under the single-value key `d -> s`). On `L20`, `Wisły` contains a cancelled long-s (`ſ`). Genuine scribal omissions and slips (`oficowie`, `niepłcą`, `płcic`, `słby`, `wytrgować`, `potncyi`, `kossystncyą`, `eskort`, `czkaią`, `kaliskn`, `pieniądzę`, `piemiediy`, `kzlka`, `przei`, `hetmasze`, `romproszony`, `reytęrował`, `przyćzyną`, `bielai`, `proriący`, `bielasamy`) remain unemended as `[?raw]` holes.

## Historical Content (Autumn 1771, Bar Confederation)
- **Opening (`L01–03`):** `głosić` / `co że się uśmierzyło, spokojniejszą widzę porę` (*having quieted down, I see a more peaceful opportunity*).
- **Voivode of Kalisz Ignacy Twardowski (`L03 & L08`):** `I. W. Wda. Kalis[k]i` sending greetings from Warsaw and commenting on domestic affairs, Foot Guard pay arrears (`fl.` florins on `L07`), and French designs on **Corsica** (`Korsykę` on `L10`).
- **Grand Crown Hetman Jan Klemens Branicki (`L12–13`):** gravely ill at `Białystok`, not expected to recover (`y z tego ... paroxyzmu`).
- **Grand Lithuanian Hetman Michał Kazimierz Ogiński (`L13–15`):** `W. Litt.`, routed at Stołowicze and retreating to the `Generalnosci`.
- **Tatar General Józef Bielak (`L16–18`):** rumored to have taken `5` [thousand gold ducats `#`]; `deputowani ofic[er]owie` in Warsaw begging pardon and awaiting `resolucyą` on winter quarters.
- **Prince Primate Gabriel Podoski (`L19–21`):** `Xiązę Prymas` crossing the Vistula near `Bielany` with a 200-man escort, rumored led not to `Elbląg` but `do Moskwy poprowadzony`.

## Validation
- **Frozen Pre-Holdout FreeTSA Proof (`verification/*`, `PRE_HOLDOUT_SHA256SUMS.txt*` — 100% untouched byte-for-byte):** `222` Holdout tokens (`L16..L22`), `lex = 0.3704` vs best of `9,999` controls `0.1852` (`z = 11.55`, `0 / 9,999`, `VALIDATED`; `tools/holdout/check.py`: `result: valid`).
- **Official `docs/_validate.py` (`pl-1790`, human edition `validation.tsv`):** `score = -2.897`, `verdict: pass` (`--control`: non-pass).

## Remaining Gaps
- Graphical polyphony on `d` (`s/n`) and genuine scribal slips/omissions remain `[?raw]` under the single-value key and the 19 Nov 2026 rule.
