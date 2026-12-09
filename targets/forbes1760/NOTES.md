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

## Remaining gaps

- 49 of 144 cipher words are holes (`[?raw]`) under the strict verbatim-lexicon count (`word_audit.tsv`): scribal slips and omissions (`oficowie`, `niepłcą`, `płcic`, `słby`, `wytrgować`, `potncyi`, `kossystncyą`, `eskort`, `czkaią`, `kaliskn`, `hetmasze`, `proriący`, ...) and words the lexicon lacks; most are readable by sense (`kaliskn` = Kaliski, `hetmasze` = hetmasie) but under the 19 Nov rule they are corrected or probable, not sure - blocker: no-key-material; no second copy of the letter or printed edition is known to compare the slips against
- Graphical polyphony of the cursive `d` (`s`, `n`, `m` in different words), kept single-valued (`d -> s`) in `key.tsv`; the contributor's review settled it word by word, not by a rule - blocker: illegible; four scans only (szukajwarchiwach unit 6537648), no better image online
- Date of the letter: heading `H01` reads `6 [torn] ada`, month torn; the contributor's October/November comes from the content (Branicki's death 9 Oct 1771, Ogiński's defeat 23 Sept) - blocker: needs-physical-access; only the original in Łódź could show the torn edge
- Signs `[symbol]` after `5` (`L16`) and after `po` (`L07`), a currency or abbreviation sign read as `fl.` and ducats from context only - blocker: illegible; one occurrence each, no better image
- Page 1 (clear Polish opening letter) and page 3 (French address) transcribed by the contributor's model and not reviewed here; they are clear text, not part of the cipher count - blocker: needs-physical-access; checked only against the same four scans

## Escalation

- [x] siblings: the catalogue vetting of 3 Nov 2026 found no sibling record (known.py on Forbes and Wessel, DECODE harvest, Tomokiyo, Lasry); other units of fonds 592 (Bartoszewicz) were not opened here
- [x] clear-pages: page 1 (clear letter, which warns that two similar letters mean a different one each time) and page 3 (address) read; neither is a decipherment
- [x] known-keys: no key is held for the Wessel circle (vetting 3 Nov 2026); the contributor's other Polish and Este targets (`hpbk1896`, `ruggieri1543`) are different systems
- [x] print: Pułaski, Teki Teodora Wessla (1909) and Konopczyński searched by the contributor and at vetting: no reading of this letter printed; Ugorowicz's inventory of the fonds not read
- [x] key-rebuild: complete reciprocal key (37 signs, 0 open) built from the Training lines and extended on the whole letter (`key_v1.tsv` to `key.tsv`)
- [x] retry: the holes were retried in the 4x second pass (`v2`) and the contributor's sign-by-sign review (`transcription_human.txt`, 685 sign corrections); the review was made after the decode of the holdout lines was seen, so the 66.0% is not a blind figure

## Transcription doubts

- cursive `d` (`L01`, `L04`, `L09`, `L12`, `L13`, `L15`, `L18`) - read: `ś`/`s` or `n`/`m` by word; checked: image, decode, transcription (blind `v1`, `v2`, human edition differ on these signs, `v1_to_v2_diff.tsv`); the writer's own page 1 warning about two lookalike letters; unsettled where the word is a hole
- `l_bar` against `z`, `g` against `a_og`, `ls_e` against `ls_u`, `w_dbl` (`L03`, `L07`, `L13`, `L16`, `L17`) - read: `k`/`ż`, `x`, `e`, `u`, `w` as in `key.tsv`; checked: image, decode, transcription (4x crops by the contributor, human review of 2026-12-07); the maintainer has not seen the scans
- cancelled long-s in `Wisły` (`L20`) - read: `ł`/`s` as `wisły`; checked: image, decode; contributor's review only
- the 685 sign changes from `transcription_v1.txt` to `transcription_human.txt` - read: as in the human edition; checked: image, decode, transcription; made after the holdout decode was seen, so the human edition is not a test of the key
