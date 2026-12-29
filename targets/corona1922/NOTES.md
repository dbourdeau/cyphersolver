# corona1922: Luis Corona, Mexico City, to Félix Díaz, 27 January 1922

Status: **read** (22 of 22 cipher words, 100.0%; 21 of 22, 95.5%, from the numeric table alone without the four reversed-letter homophones in *Arzobispo*). Image-only count matches the main count: 22 of 22 cipher words (138 tokens, 33 distinct signs, zero doubtful signs). Not a first break: Daniel Bourdeau recovered the reversed-7 numeric alphabet on 23 December 2026 (`research/hunt_2026-12-23/mexico5/held.json`), and [seavell1923/letters_1922](../seavell1923/letters_1922/README.md) (PR #4795, 28 December 2026) already proposed the reversed-letter *Arzobispo* alphabet (`6..0` + `Z..H` with `Ñ`) and confirmed `29 = y` (*Loyo*) on two July–August 1922 letters by the same correspondent; brief pencil topic notes of 1922 also stand in the left margin.

Mexico City, Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo DCXXI (Archivo de Félix Díaz), [DCXXI.4.345.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/345/2/DCXXI.4.345.2.0001.jpg). Typed letter in clear Spanish; names, titles, and sensitive actions stand in hyphenated numbers (plus four capital letters in one word).

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [transcription](transcription.txt) · [decryption](decryption.txt) · [sources](sources.tsv)

| Document | Date | From, to | Tokens | Clean cipher words | State |
|---|---|---|---|---|---|
| [DCXXI.4.345.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/345/2/DCXXI.4.345.2.0001.jpg) | 27 January 1922 | Luis Corona, Mexico City -> Félix Díaz | 138 | 22 of 22 (100.0%) | read |

## How the cipher works

The letter uses a 27-letter Spanish numbered alphabet (`a` to `z`, including `k`, `ñ`, and `w`) starting at `a = 04` through `z = 30`, with single-digit reversed homophones `6` down to `0` for the first seven letters (`a`–`g`):

| a | b | c | d | e | f | g | h | i | j | k | l | m | n | ñ | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6, 04 | 5, 05 | 4, 06 | 3, 07 | 2, 08 | 1, (09) | 0, 10 | 11 | 12 | 13 | (14) | 15 | 16 | 17 | (18) | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | (27) | (28) | 29 | 30 |

Leading zeros distinguish the two-digit forward signs (`04=a`, `05=b`, `06=c`, `07=d`, `08=e`, `10=g`) from the single-digit reversed signs (`6=a`, `5=b`, `4=c`, `3=d`, `2=e`, `1=f`, `0=g`), so the table is unambiguous. From `11 = h` to `30 = z`, the upper half matches [seavell1923](../seavell1923/NOTES.md) and [seavell1923/letters_1922](../seavell1923/letters_1922/README.md), where `6 = a` and `5 = b` also appear beside `04` and `05`; Corona uses the full reversed-7 series `6..0` heavily alongside `04..10`. Four letters in one word (`04-22-H-R-5-Y-23Q-R`, *arzobispo*) draw from the writer's second, reversed 27-letter Spanish alphabet (`a..g = 6..0`, `h..z = Z..H` with `Ñ` counted, as proposed in [seavell1923/letters_1922](../seavell1923/letters_1922/README.md)): `H = z`, `Q = p`, `R = o`, `Y = i`.

**Worked line (run R06, lines 14–16):**

```
21-25-12-24-6-22-15-2  .  15-6-23  .  1-25-2-22-30-6-23     3-2  .  23-25  .  16-6-17-3-19
 q  u  i  t a  r  l e      l a  s     f  u e  r  z a  s     d e      s  u      m a  n d  o
```

That reads: *quitarle las fuerzas de su mando* ("strip him of the forces under his command").

## Where the key comes from

`derive_key.py` recovers the table from `transcription.txt` alone, without reading the margin notes. It searches all forward starts `A = 01..40` of the 27-letter Spanish alphabet paired with reversed single-digit prefixes of length `r = 0..10` and scores the decoded runs with the repository's Spanish 4-gram model (`es-modern`, order 4, no spaces). The unique global maximum is `A = 04` with `r = 7` (mean log-probability `-2.0290` per character versus `-5.7934` for the runner-up `A = 04, r = 8`). For the four capital letters in run R08 (`04-22-H-R-5-Y-23-Q-R`), searching all 27 reversed shifts of the 27-letter Spanish capital alphabet (with `Ñ`) recovers `a..g = 6..0, h..z = Z..H` (`H = z, Q = p, R = o, Y = i`), yielding `arzobispo` (`-1.2439` per character versus `-5.4447` for the runner-up), agreeing with the rule proposed in [seavell1923/letters_1922](../seavell1923/letters_1922/README.md).

Statistical validation via `docs/_validate.py` confirms the key far above both key-permutation and annealed-overfitting nulls (see `validation.tsv` and `profile.json`).

## What was happening

In early 1922 General Félix Díaz, nephew of Porfirio Díaz and leader of the anti-Obregón *felicista* movement, was directing conspiratorial networks across central and southern Mexico from exile in New Orleans. Luis Corona, writing from Mexico City on 27 January 1922, reports on four separate threads:

- **Military contacts:** Lieutenant Colonel Blanco has departed for his agreed post; Filiberto Grijalva awaits orders to act; General Arellano has received Díaz's comments on his proposal to approach General Guadalupe Sánchez (commander of federal operations in Veracruz, who later joined the Delahuertista rebellion in December 1923).
- **General Loyo:** General Loyo visited Mexico City worried that the federal government was preparing to strip him of his command (*quitarle las fuerzas de su mando*) and declared himself ready to rebel (*rebelarse*) rather than submit. Corona urged him to act if his fears proved true.
- **The Archbishop and the Pope:** Corona explains that he could not advance the matter with the Archbishop (*Sr. Arzobispo*, José Mora y del Río, Archbishop of Mexico) because the prelate was fully occupied following the recent death of Pope Benedict XV, who died in Rome on 22 January 1922 — five days before this letter ([Wikipedia, Pope Benedict XV](https://en.wikipedia.org/wiki/Pope_Benedict_XV)).

## Prior work

- **1922 margin notes:** Brief pencil keywords stand in the left margin beside the paragraphs: *T. Cor Blanco*, *Filiberto Grijalva*, *Gral. Arellano / hablar con G. S.*, *Gral. Loyo / quitarle las fuerzas - rebelarse*, *Arzobispo*, and *Papa*. They omit several enciphered words (*Teniente Coronel*, *Guadalupe Sánchez*, *de su mando*) and are not a letter-by-letter gloss.
- **Daniel Bourdeau (23 & 28 December 2026):** Listed `DCXXI.4.345.2` in `research/hunt_2026-12-23/mexico5/held.json`, identifying the reversed first seven letters (`a = 6 .. g = 0/10`) and linking `11..` to `targets/seavell1923`. Subsequently, [targets/seavell1923/letters_1922/README.md](../seavell1923/letters_1922/README.md) (PR #4795, 28 December 2026) analyzed two later letters by the same correspondent (`DCXXI.6.537.2` and `DCXXI.6.563.2`, July–August 1922), confirmed `29 = y` (*Loyo*), and proposed the exact reversed-letter second alphabet (`6..0 = a..g`, `Z..H = h..z` with `Ñ` counted) from *Arzobispo*. This folder provides the full transcription, ciphertext-only recovery script, reading, translation, and statistical validation for `DCXXI.4.345.2`, documenting all seven reversed-digit signs `6..0` alongside `04..10` and confirming `H, Q, R, Y` in *Arzobispo* and `29 = y, 30 = z` on the January 1922 letter.
- **Repository and literature checks (29 December 2026):** Checked upstream `targets/`, `catalogue.json`, and `research/hunt_2026-12-23/mexico5/`. No existing target folder holds `DCXXI.4.345.2`. Because this letter uses both `04..30` and the full reversed `6..0` + `Z..H` alphabet, it is placed in its own folder under the one-key-per-folder rule (linked to `seavell1923` and `seavell1923/letters_1922`, or could sit beside them if maintainers prefer combining them). Roberto Narváez's 2019 book and 2025 article and HCPortal were not checked.

## What was checked

Every cipher run was transcribed from compact JPEG crops of `DCXXI.4.345.2.0001.jpg` (checked visually sign by sign after draft Apple Vision OCR). All 138 cipher tokens are sharp and legible on the typed sheet; no doubtful signs remain. `derive_key.py`, `decode.py --check`, `docs/_replay.py corona1922 --check`, and `docs/_validate.py corona1922` all pass. No person has checked the scan or reading.

## Transcription doubts

- `04` and `23Q` in `04-22-H-R-5-Y-23Q-R` (R08): there is a small ink smudge over the `0` of `04` and no hyphen between `23` and `Q`; the digits and letters themselves are plain on the enlargement (`04`, `23`, `Q`). Count from completely unambiguous signs alone: 22 of 22 words (100.0%); 21 of 22 (95.5%) if R08's four reversed-letter homophones are excluded.

## Remaining gaps

- `09` (`f`), `14` (`k`), `18` (`ñ`), `27` (`w`), `28` (`x`), and the 16 unused capital letters of the reversed `Z..H` (with `Ñ`) homophone alphabet — blocker: `no-key-material` (they do not occur in `DCXXI.4.345.2`; `09`, `18`, `28` follow from the 27-letter alphabetical sequence and `targets/seavell1923`, and `O = r, Ñ = s` appear in `targets/seavell1923/letters_1922`).
- No check by a person — blocker: `workable` (all transcription and verification steps were performed by AI agents).

## Escalation

- [x] siblings: checked `targets/seavell1923`, `targets/seavell1923/letters_1922`, and `research/hunt_2026-12-23/mexico5/held.json`; `04..30` and the reversed `6..0` + `Z..H` (with `Ñ`) alphabet match them
- [x] clear-pages: single-page item (`DCXXI.4.345.2.0001.jpg`); no second page or separate decipherment slip
- [x] known-keys: `derive_key.py` tested all 40 starting shifts × 11 reversal lengths and all 27 reversed Spanish capital shifts
- [x] print: checked repository `targets/`, `catalogue.json`, `research/`, and web searches; Narváez 2019 and HCPortal not seen
- [x] key-rebuild: every observed sign in `DCXXI.4.345.2` is recovered reproducibly by `derive_key.py`
- [x] retry: every run verified directly against high-resolution cropped strips of the scan
- [n/a] physical: the CEHM-Carso public scan is crisp and fully legible

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.
