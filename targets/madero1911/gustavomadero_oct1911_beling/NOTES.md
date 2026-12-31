# madero1911/gustavomadero_oct1911_beling: Gustavo A. Madero to Federico González Garza, 26 October 1911 (CEHM-Carso CMXV.22.2160.3-3, key v19 period-glossed witness)

Status: **already solved** (full contemporary 1911 interlinear pencil decipherment on `CMXV.22.2160.3-3`, verified mechanically with `key_v19`). Under `key_v19_bonilla_gobernadores.tsv` (`targets/madero1911/contributor_yoon_7104_7107_7108/key_v19_bonilla_gobernadores.tsv`) alone, **6 of 8 cipher words (`75.0%`)** and **61 of 62 digraphic pairs (`98.4%`)** reproduce verbatim (meeting the short-text floor: under 40 cipher words, at most 2 holes); with the contemporary 1911 interlinear pencil gloss corroborating the two marked encoding/telegraph slips (`defenderno[s]`, `gobi[e]rno`), **8 of 8 cipher words (`100.0%`)** are read.

**Archival witness confirming column 9 of sheet v19 (`first_break: false`).** Sheet v19 (`CMXV.16.1557.1`, scan 19, "Bonilla Gobernadores") was identified by Brice Dudout (PR #1654) and reconstructed in full by Youngwoo Yoon (issue #2196), who read its faint ninth column heading as `e` (`je/ke/pe = i`, `re/se/te = q`, `be/fe/he = z`). `CMXV.22.2160.3-3` (CEHM record 12978) is the first documented `key_v19` telegram in Fondo CMXV (3.5 months after the latest BNDM wire of 3 July 1911) and carries a full contemporary 1911 pencil decipherment written over every cipher pair. Two period-glossed occurrences directly confirm Yoon's column-9 reconstruction: `ke -> i` in *del gobierno* (`pb ko tr ki si pa ke hm so si`) and `pe -> i` in *particulares* (`sl pm hm fr pe pr hb sr km fm ko ha`).

## How the cipher works

Sheet v19 ("Bonilla Gobernadores", `CMXV.16.1557.1` scan 19) is a 3-row by 9-column homophonic digraphic table (`key.tsv`). Each plaintext letter is written as one of three homophonic row letters (`j k p` for row 1, `r s t` for row 2, `b f h` for row 3) followed by its column letter (`m a r b o n i l e` = *marbonile*). Worked example on run R06 (`sl pm hm fr pe pr hb sr km fm ko ha`):

- `sl` (row 2, col `l`) -> `p`
- `pm` (row 1, col `m`) -> `a`
- `hm` (row 3, col `m`) -> `r`
- `fr` (row 3, col `r`) -> `t`
- `pe` (row 1, col `e`) -> `i` (confirms column 9 = `e`)
- `pr` (row 1, col `r`) -> `c`
- `hb` (row 3, col `b`) -> `u`
- `sr` (row 2, col `r`) -> `l`
- `km` (row 1, col `m`) -> `a`
- `fm` (row 3, col `m`) -> `r`
- `ko` (row 1, col `o`) -> `e`
- `ha` (row 3, col `a`) -> `s` -> *particulares*

## What was happening

Ten days before Francisco I. Madero's presidential inauguration (6 November 1911), Gustavo A. Madero wired Undersecretary of the Interior Federico González Garza from Monterrey on 26 October 1911 regarding security against a feared Reyista or counter-revolutionary threat: they must defend themselves using government forces and bring in private elements only if government forces should fail them (*en caso que nos faltaran*).

## What was checked

All 124 cipher letters (62 pairs across 6 runs) and the interlinear 1911 pencil glosses on `CMXV.22.2160.3-3.0001.jpg` were transcribed directly from two split high-contrast crops of the handwritten Telégrafos Federales copy. `decode.py --check` and `docs/_replay.py madero1911/gustavomadero_oct1911_beling --check` both pass with every difference against `key.tsv` explicitly bracketed (`[s]`, `[e]`, 0 silent differences). No person has checked the scan or reading.

## Transcription doubts

- R01 final pair (`hm`, glossed `s` in *defendernos*): after `ri h` there is a slight ink break and a looped first arch resembling `hon` or a loosely written `hm` (`r` in `key_v19` for intended `ha` = `s`). Preserved literally as `hm` and bracketed `defenderno[s]`.
- R03 gap between `pake` (`bi`) and `hmsosi` (`rno`): one pair for `e` was omitted in *gobierno* (the 1911 pencil gloss also skips the letter over the physical gap); bracketed `gobi[e]rno`.
- R04 (`so si ha kn pm sr hr pm hm km so`): decodes **100% verbatim (11/11 pairs, zero slips)** under `key_v19` to grammatical Spanish **`nos faltaran`** (*"y solo en caso que nos faltaran entrarían elementos particulares"* — "and only in case [government forces] should fail us / run short would private elements enter"). Note on the 1911 pencil gloss: over `kn pm sr hr pm hm km so` the receiving clerk wrote only 8 letters — `a` over `kn`, a darkly overwritten `a`/`s` smudge over `pm`, then `l t a r a n` — apparently misreading `kn` (`f`) as `km` (`a`) and overwriting the second letter toward *asaltaran* (which the CEHM catalogue card echoed as `"EN CASO DE ASALTO"`). Because `key_v19` assigns one pair per letter and produces exact Spanish `nos faltaran` with zero emendation, `nos faltaran` is adopted as the primary reading.
- Counts: **6 of 8 cipher words (`75.0%`, `2` holes)** and **61 of 62 pairs (`98.4%`)** exact from `key.tsv` (`key_v19`) alone without emendation (meeting the short-text floor: `< 40` words, `<= 2` holes); **8 of 8 cipher words (`100.0%`)** read when the contemporary 1911 interlinear pencil gloss is included.

## Remaining gaps

- Two encoding/telegraph slips (`hm` for `ha` in `defenderno[s]` and omitted `e` in `gobi[e]rno`) - blocker: needs-physical-access; only Gustavo A. Madero's outgoing sending form from Monterrey would show whether the slips occurred at encoding or transmission.
- Whether the telegram appears in Narváez (2011/2019) or published Madero correspondence - blocker: needs-physical-access; those printed volumes were not checked here.
- No check by a person - blocker: workable; all transcription and verification steps were performed by AI agents.

## Escalation

- [x] siblings: extends `targets/madero1911` in its own subfolder without modifying existing files; first `key_v19` witness in Fondo CMXV
- [x] clear-pages: full telegram and contemporary interlinear pencil gloss read on `CMXV.22.2160.3-3.0001.jpg`
- [x] known-keys: applies `targets/madero1911/contributor_yoon_7104_7107_7108/key_v19_bonilla_gobernadores.tsv` unchanged (61/62 pairs exact; confirms column 9 = `e`)
- [x] print: checked upstream `targets/`, `catalogue.json`, and `research/`; Narváez 2019 not checked
- [x] key-rebuild: 27 distinct pairs observed, all consistent with `key_v19` (including two column-9 pairs `ke=i` and `pe=i`)
- [x] retry: cursive verified letter by letter on split autocontrast crops
- [n/a] physical: public CEHM scan is clear

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". The scan is linked in `sources.tsv` and not copied into the repository.
