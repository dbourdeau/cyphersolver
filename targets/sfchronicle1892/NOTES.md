# Six Spanish personal-column cipher notices in the San Francisco Chronicle, 1892–1893 (`sfchronicle1892`)

Status: read in part (29 Dec 2026). Six connected Spanish personal notices across five issues (7 July 1892, 6 August 1892 [two distinct notices], 1 November 1892, 27 November 1892, and 19 November 1893), 506 cipher words, 2,222 readable cipher letters (plus 20 un-inked/blotted character slots marked `?` or literal `$`). From the native scans alone, 449 of 506 cipher words (88.7%; 457 of 505 = 90.5% words and 2,190 of 2,222 = 98.6% units in `docs/_replay.py`) match the recovered key verbatim, with all 57 slips and ink-dropped words preserved as holes. Key state: recovered from the ciphertext alone on `es-modern`. No earlier reading was found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notices

| Issue | Place | Type | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---:|---:|---:|---|
| Thursday 7 July 1892 | p. 8, col. 5 (`PERSONALS.`) | Roman, 8 lines (`1 UF FTDSJCJ...`) | 65 | 58 (89.2%) | 7 | no |
| Saturday 6 August 1892 (upper) | p. 8, col. 4 (`PERSONALS.`) | Roman, 10 lines (`UF FTUBEP...`) | 82 | 70 (85.4%) | 12 | no |
| Saturday 6 August 1892 (lower) | p. 8, col. 4 (`PERSONALS.`) | Roman, 9 lines (`1 UF FTUBEP...`) | 81 | 76 (93.8%) | 5 | no |
| Tuesday 1 November 1892 | p. 8, col. 4 (`PERSONALS.`) | Roman, 9 lines (`1 OP IF WVFMUP...`) | 66 | 54 (81.8%) | 12 | no |
| Sunday 27 November 1892 | p. 18, col. 5 (`PERSONALS.`) | Roman, 13 lines (`EFTEF IBDF...`) | 103 | 89 (86.4%) | 14 | no |
| Sunday 19 November 1893 | p. 16, col. 6 (`PERSONALS.`) | Roman, 13 lines (`QPSGJO IBCMF...`) | 109 | 102 (93.6%) | 7 | no |
| **Total** | | **6 connected notices** | **506** | **449 (88.7%)** | **57** | **no** |

## How the cipher works

All six notices use a **forward Caesar shift by 1** on the 26-letter alphabet (`plain -> cipher` shifts `+1`, decoded `-1` or `+25 mod 26`) applied to Spanish prose without diacritics (`ñ` is treated as `n -> o`, so *año* -> `bop`, *cariño* -> `dbsjop`; `y` -> `z`). Word division and punctuation are preserved; three notices carry a clear drop-cap numeral `1`.

A worked opening line (27 November 1892):

    E F T E F   I B D F   U J F N Q P   O P   S F D J C P   D B S U B
    D E S D E   H A C E   T I E M P O   N O   R E C I B O   C A R T A

"DESDE HACE TIEMPO NO RECIBO CARTA..." ("For a long time I have received no letter...")

## What was happening

- **The correspondence.** Across sixteen months (July 1892 to November 1893), a Spanish-speaking correspondent in San Francisco used the `PERSONALS.` column of the *San Francisco Chronicle* to communicate with a woman travelling in Europe (Paris, York, Bordeaux, San Sebastián, Bilbao, and Valmaseda), coordinating covert mail through cover names (`Pedro P. Lopez`, `Amparo A. Bustamante`, `Anna A. Sanchez`, and care of `Dosamantes`) and closing repeatedly with *"Que te conserves bien"* (`Rvf uf dpotfswft cjfo.`).
- **Arc of the six notices** (`translation_*.md`):
  1. **7 July 1892:** Lists the Paris cover names and sends blank test envelopes directly; asks if she can decipher the notice. (This notice was also reprinted verbatim on 17 July 1892.)
  2. **6 August 1892 (upper):** Confirms receiving four letters (the last from York), switches to the first cover name alone to avoid confusion, and notes writing to Bordeaux, San Sebastián, Bilbao, and Valmaseda and telegraphing on her saint's day.
  3. **6 August 1892 (lower):** Confirms writing under `Amparo A. Bustamante`, asks her to acknowledge the notice, and hopes to come for her by year's end.
  4. **1 November 1892:** Reports receiving no further letter, asks where she will spend the winter so he can write, and promises he has not wavered.
  5. **27 November 1892:** Explains that the unexpected return of `Don F.` (`Eo G`) has disrupted their New Year's plan, and asks her to write firmly if she wishes him to speak openly.
  6. **19 November 1893:** Reports that he has finally spoken and been well received with no objection, that direct mail is now safe, that he has not gambled again (`j[u]gar`), and that they are already on the other side of the river.

## The key

One 26-letter shift rule (`cipher - 1 mod 26`, `key.tsv`), recovered uniquely from the pooled ciphertext of all six notices by `derive_key.py` on the repository's general `es-modern` order-4 LM (`shift_+25`: `-2.1846` vs runner-up `revslide_9` `-6.6572`). Twenty-five distinct cipher letters occur across the 2,222 readable cipher letters (only `x`, plain `w`, is absent in Spanish).

## Slips of the print

Fifty-seven word-level holes across the six notices are itemized in `slips.tsv`. They fall into two clean groups:
1. **Typesetting slips** by English-speaking San Francisco compositors setting unfamiliar Spanish ciphertext (`Gfusp` -> `[Pedro]`, `ftgsftjwp` -> `es[p]resivo`, `ufmfhsbojf` -> `telegra[f]ie`, `Ftofsp fpefs` -> `Es[p]ero [p]oder`, `$potfswbuf` -> `[C]onservate` with a literal `$` sort for `D`, `kwhbs` -> `j[u]gar`, `joufsswnqjfspo` -> `interr[u]mpieron`, and four spurious word spaces splitting *recibido*, *pronto*, *invierno*, and *determinacion*).
2. **Microfilm ink dropouts and one ink blot** (20 character slots marked `?` in `transcription_*.txt`, notably the small black ink blot covering the final two letters of `qbtbs??` = `pasar[as]` on 1 November 1892). Every damaged or slipped word is bracketed in `reading_*.md` and counted as a hole.

## Transcription doubts

- `qbtbs??` (1 November 1892, line 4, *pasar[as]*) - read: `qbtbs??`; checked: image (2x zoom), blind second transcription, decode. A solid black ink blot covers ~1.5–2 letter widths after `qbtbs` (`{b, o, e, p, s}` glimpsed at the right edge); marked `?` verbatim and counted as a hole.
- `tbcf?mp` and `qpef?uf` (1 November 1892, line 5, *sabe[r]lo*, *pode[r]te*) - read: `tbcf?mp`, `qpef?uf`; checked: image (2x zoom), blind second transcription, decode. Only a faint central horizontal stroke remains in each 1-char slot (`{s, -}` allowed by the image); left as `?` and counted as holes.
- `$potfswbuf` (27 November 1892, line 13, *[C]onservate*) - read: `$potfswbuf`; checked: image (4x zoom), blind second transcription, decode. The opening glyph is unmistakably a dollar sign `$` with vertical bar matching `$1` in the adjacent column (`{$, S}` checked); preserved verbatim as a compositor slip and counted as a hole.
- `isdsjcjs`, `kwhbs`, `efn,` (19 November 1893, lines 9–10, *[es]cribir*, *j[u]gar*, *de[l]*) - read: `isdsjcjs`, `kwhbs`, `efn,`; checked: image (4x zoom), blind second transcription, decode. All three show clear print slips (`{i, f}` + `s` for `ft`, wide `w` for `v`, and broken third arch `efn,` for `efm`) and are counted as holes.
- `ftupt` (19 November 1893, line 12, *estos*) - read: `ftupt`; checked: image (4x zoom), blind second transcription, decode. The final glyph is a vertical stroke curving right at the base with no top bar or diagonal of `z` (`{t, l, i, c}` allowed by the image), matching `t` (*s* -> *estos*).

## Remaining gaps

- 20 ink-dropped character slots across the six notices (`slips.tsv`) - blocker: illegible. Cleaner original newsprint issues of the *San Francisco Chronicle* (1892–1893) would be needed to confirm the local microfilm dropouts and blots.
- Remaining single-character compositor slips listed in `slips.tsv` (57 total word-level holes across 506 words) - blocker: needs-physical-access. Only the original handwritten advertisement slips submitted to the *San Francisco Chronicle* (not known to survive) could settle them.

## Escalation

- [x] siblings: searched Newspapers.com (1892–1893) for `dbsub` (*carta*) and `rvf qps` (*que por*), grouping six distinct notices from July 1892 through November 1893 into this single key folder (and verifying that the 17 July 1892 print is a verbatim reprint of 7 July 1892).
- [x] clear-pages: checked the surrounding `PERSONALS.` notices on all five pages; no other notices in this Spanish `+1` key appear on those pages.
- [x] known-keys: not needed; key recovered from ciphertext alone.
- [x] print: searched this repository and the web on 29 December 2026; no prior reading found.
- [x] key-rebuild: verified by `derive_key.py --check`.
- [x] retry: verified by a blind second transcription of all six notices from 2x crops plus 4x–5x zooms.

## Prior art

Searches of 29 December 2026 across this repository's `targets/`, `catalogue.json`, and web searches for the *San Francisco Chronicle* 1892–1893 Spanish notices (`EFTEF IBDF UJFNQP`, `FTDSJCJ B QBSJT`) returned no prior reading.

## Sources and licence

`sources.tsv` records the exact Newspapers.com image URLs (`1236088534`, `1236118571`, `1236483488`, `1236457430`, `1236451356`), native full-page dimensions, and SHA-256 checksums of the locally archived scans (obtained via Andrew Beling's Newspapers.com subscription; original 1892–1893 newspaper text is out of copyright; no licensed scan image is committed to this repository). Transcriptions, scripts, readings, and English translations are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`: recovers `shift_+25` uniquely from the pooled Spanish ciphertext alone on `es-modern` order-4 LM and reproduces `key.tsv`.
- `decode.py --check`: reproduces all six `decryption_*.txt` files and `validation.tsv` and confirms 449 of 506 cipher words (88.7%) and 2,179 of 2,242 positional letters (97.2%) exact.
- `control.py`: 5,000-trial random-key control on 2,222 Spanish tokens (`es-modern` order-4 LM: `obs -2.18460` vs null mean `-7.94414`, sd `0.70644`, `z = 8.15`, `p = 0.0002`).
- `docs/_replay.py sfchronicle1892 --check`: reproduces with 0 unmarked differences (457/505 words = 90.5%, 2,190/2,222 units = 98.6% exact).
- `docs/_validate.py sfchronicle1892`: verdict `pass` on `es-modern` (2,222 read tokens, 20 unread, 25 types, random keys `z = 8.6`, shuffled refit `z = 56.1`).

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery on Newspapers.com, native-scan transcription, blind second transcription, ciphertext-only key recovery, Spanish reading, English translations, and verification. No person has compared the letters with the scans yet.
