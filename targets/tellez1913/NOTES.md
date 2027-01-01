# Rubio Navarrete to Joaquín Téllez, 14 and 15 October 1913: two federal telegrams in the División del Bravo syllabary (CEHM DLXXIII)

Status: read. 14 October: 14 of 16 cipher words exact, two holes (rule for short texts). 15 October: 30 of 30, 21 from the key and 9 more from a clear draft of the time ([edition of 30 December 2026](herrington_2026-12/reading.md), section "30 December 2026" below; [page](../../docs/tellez1913.html)). The counts that follow are those of 25 December: read in part: the telegram of 14 October. The telegram of 15 October is decoded, not read (its runs stand alone, because most of the clear words between them are not transcribed yet). (Strict outside-source count under `unified_bravo_key.tsv`, 99 outside-sourced entries: 14 Oct **12 of 16** sure cipher words = **75.0%**; 15 Oct **19 of 30** = **63.3%**; combined **31 of 46** = **67.4%**, or **30 of 46** = **65.2%** excluding the single Zacatecas-only entry `206 = noticia`). Catalogue 1468.

Original target contributed by Andrew Beling (`ajbeling`), with AI agents, 18–22 Nov 2026; sibling runs and 24 proposed values contributed by Vincent Johansson (`OrjanLax345`, PRs #2700 and #2740, Dec 2026); outside-source provenance audit, strict recount, permutation test, and mechanical replay added by Feng-Yi Wang (`agp1p7`, 25 Dec 2026).

## How this folder relates to rubio1913

`targets/rubio1913/` is Brice Dudout's target: three Rubio Navarrete telegrams to the Minister of War in the printed
"Clave núm. 109", read in full, with the key sheet transcribed in `rubio1913/key.tsv`. His NOTES already note that the
Téllez and División del Bravo traffic in the same fonds uses a different table, an alphabetical numerical syllabary of
1 to 255, and that the 19 July 1913 draft carries a pencil decipherment. This folder takes up that traffic. It has its
own key, so under the one-key rule it is a target of its own. The Blanquet telegram of 19 May 1914, which uses Clave
109, is in `targets/blanquet1914/`. Nothing in `rubio1913/` is changed.

## Documents

Centro de Estudios de Historia de México (CEHM-Carso, Fundación Carlos Slim), fondo DLXXIII (Manuscritos del General
Guillermo Rubio Navarrete):

- DLXXIII.1.32.5-41, 14 Oct 1913, Rubio to Téllez, [Lampazos] to Laredo, one typed sheet, 53 cipher groups in 8 runs.
  [Record 137927](https://www.cehm.org.mx/Buscador/FichaBasica/137927?Tipo=A)
- DLXXIII.1.32.6-41, 15 Oct 1913, Rubio to [Téllez], [Lampazos] to Laredo, two handwritten sheets, 104 groups in 21
  runs. [Record 137928](https://www.cehm.org.mx/Buscador/FichaBasica/137928?Tipo=A)
- Outside key sources:
  - 19 July 1913 draft DLXXIII.1.30.17-49 with pencil syllables over the groups ([record 137860](https://www.cehm.org.mx/Buscador/FichaBasica/137860?Tipo=A))
  - 8 Oct 1913 telegram DLXXIII.1.32.3-41 sheets 1–2 ([record 137925](https://www.cehm.org.mx/Buscador/FichaBasica/137925?Tipo=A); `oct8.consensus`, `sib_1-32-3-41_p2.runs`)
  - Sibling telegram DLXXIII.1.29.12-30 (`sib_1-29-12-30.runs`, unshifted table)
  - 10 July 1913 letter DLXXIII.1.30.15-49 (`clave10_1-30-15-49*.runs`, Clave #10 = same syllable/word table shifted by `-1` for codes `>= 51`)
  - Printed Zacatecas syllabary list DLXXIII.1.29.15-30 (CEHM 137828, same alphabetical layout with a `+12..+14` offset in the syllable/word blocks)

Images: CEHM public viewer. The site has no terms-of-use page and its pages state no reuse licence; the footer reads
"Todos los Derechos Reservados". So the images are linked, not committed. Only text recognised from them is committed
(the transcriptions, and Apple Vision text in `*.jpg.vision.tsv`).

The `*.sha256` files record the paths of the working folder where the November 2026 runs were made, so `shasum -c` on
them fails here; `AUDIT.py` and `rerun_tests.py` check them against the files in this folder. Andrew Beling's original
`SHA256SUMS` (and his `decryption_oct14.txt`, `decryption_oct15.txt`, `reading_oct14.md`, `reading_oct15.md`) are
preserved verbatim from `main`. Checksums for the 2026-12-25 edition are in `SHA256SUMS_2026-12-25.txt`.

## System and key

A numerical syllabary: numbers 1 to 255 for letters, syllables and a few words (`133 = par`, `170 = vía`, `195 = fuerza`,
`203 = marcha`, `215 = rebeldes`), set in the clear text of the telegram and joined by spaces. The table was rebuilt
across three stages:

- `diez_gloss.tsv` (26 entries) and `candidate.tsv` (71 entries, Nov 2026): July 19 pencil glosses (`july_extensions.tsv`)
  plus 13 values from the 8 Oct telegram (`oct8_training_values.tsv`). Frozen before the 14 Oct holdout test.
- `candidate15.tsv` (78 entries, Nov 2026): `candidate.tsv` plus seven values first proposed on 14 Oct
  (`20 = i`, `53 = al`, `108 = le`, `113 = me`, `132 = pa`, `140 = pu`, `147 = ri`). Frozen before the 15 Oct holdout test.
- `proposed_24_values_johansson.tsv` (24 new values + `255 = ciento`, PR #2700, Dec 2026) and Clave #10 runs (PR #2740,
  Dec 2026): sibling runs `1.29.12-30`, `1.32.3-41` sheet 2, and `1.30.15-49` (Clave #10 `-1` shift).
- **`key_provenance.tsv` (102 rows) and `unified_bravo_key.tsv` (99 outside-sourced entries, 25 Dec 2026):**
  Every value from the 102-entry union (`candidate15.tsv` + `proposed_24_values_johansson.tsv`) is audited line by line
  in `key_provenance.tsv` against outside sources strictly excluding `oct14.runs` and `oct15.runs`:
  - **98 entries (`outside_confirmed`)** are backed by the 19 July glosses, 8 Oct sheets 1–2, sibling `1.29.12-30`,
    and/or Clave #10 `-1` (`1.30.15-49`). Notably, six of the seven values originally guessed on 14 Oct are now
    outside-confirmed in Clave #10 (`53 = al` via `52`, `108 = le` via `107`, `113 = me` via `112` [13 hits],
    `132 = pa` via `131` [7 hits], `140 = pu` via `139` [4 hits], `147 = ri` via `146` + Oct 8 sheet 2 L1 *Rivero*),
    and two values originally guessed on 15 Oct are outside-confirmed in Clave #10 and Zacatecas (`99 = im` via Clave #10
    `98` P2.L22 *imprevisto* + Zacatecas `86+13`; `137 = pi` via Clave #10 `136` P1.L7b *pies de largo* + Zacatecas `125+12`).
  - **1 entry (`outside_zacatecas`)**: `206 = noticia` is supported by the Zacatecas table `DLXXIII.1.29.15-30`
    (`192+14 = 206`, matching the `+14` word-block offset of `181+14 = 195 fuerza` and `201+14 = 215 rebeldes`), but is
    not yet attested in Clave #10 or unshifted siblings.
  - **3 entries (`target_only_excluded`)**: `13 = d`, `20 = i`, and `42 = x` have **no outside source** (first guessed on
    oct14/oct15 only; `oct8.consensus` L6 has `13 1` = spaced `131 = or`, not `13 = d`). They are **excluded** from
    `unified_bravo_key.tsv` and counted as holes in the 2026-12-25 reading.

Two later blind readers checked twelve July glosses (`JULY_GLOSSES.md`). DLXXIII.1.28.8-23, catalogued as "alfabeto y
sílabas", is a letter grid ("Clave Nº 10"), not this table (checked 18 Dec 2026).

## Historical frozen holdout tests (Nov 2026)

Plans were written and hashed before each November 2026 run (`PLAN_OCTOBER.md`, `PLAN_OCT15.md`, the `*_plan.sha256` and
`*_time.txt` files). Score: mean Spanish trigram log-probability across group boundaries, against 1,000 shuffled tables.

| Telegram | Table | Groups known | Shuffles beaten | Result |
|---|---|---:|---:|---|
| 14 Oct | original 26 July values | 17/53 | 667/1,000 | miss |
| 14 Oct | candidate.tsv (71, frozen) | 43/53 | 999/1,000 | pass |
| 15 Oct | candidate15.tsv (78, frozen) | 76/104 | 1,000/1,000 | pass |
| 15 Oct | the seven additions on their own | 7 occurrences | 984/1,000 | miss |

Details: `NOTES_october.md` and `NOTES_oct15.md`. Replays from the repository root:
`python3 -I targets/tellez1913/AUDIT.py` and
`python3 -I targets/tellez1913/rerun_tests.py targets/esp318/lit/quijote.txt`. Andrew Beling's November 2026 edition
under `candidate.tsv`/`candidate15.tsv` (before the Dec 2026 sibling and Clave #10 confirmations) is preserved unchanged
in `decryption_oct14.txt`, `decryption_oct15.txt`, `reading_oct14.md`, and `reading_oct15.md`.

## Newer keys tested, 22 Nov 2026

Plan frozen before the run: `keytest_2026-11-22/PLAN.md`, SHA-256
`e4ddf8a5dc81ad6d49e18f99a91eb44ee72c96008a40926abe82412505452ecf` (time in `PLAN.sha256`). Keys: the limantour1909 key
(`targets/limantour1909/key.tsv`), the Villa key of open pull request #865 (not upstream), and Daniel Jalkut's
two-digit syllabary card of 20 Nov filed in `targets/duron1911/` (`siblings/syl.py`, read row-column and column-row).
1,000 shuffles each, on these two telegrams and on blanquet1914.

- Limantour's key and the Villa key cover too few groups to test (19–31%).
- Jalkut's card missed on all three: on 14 Oct it beat 542 and 370 of 1,000 shuffles, on 15 Oct 196 and 192.
- On both October telegrams the positive control, this folder's table, beat all shuffles but failed the plan's word
  criterion, so by the plan's rule the test is void here. Only the May result (in blanquet1914) is a clean test.

Summary: `keytest_2026-11-22/results_summary.tsv`. Script: `keytest_2026-11-22/keytest.py`.

## Sibling & Clave #10 evidence (Vincent Johansson, PRs #2700 & #2740, Dec 2026)

Vincent Johansson (`OrjanLax345`; AI-assisted) contributed transcriptions of two unshifted siblings and Clave #10:
- `sib_1-29-12-30.runs` (8 runs, 35 groups; checked on CEHM scans: *Monclova*, *Casso López*, *Saltillo*, *mil ciento cincuenta*).
- `sib_1-32-3-41_p2.runs` (5 runs, 21 groups, sheet 2 of 8 Oct; checked on CEHM scans: *Rivero*, *de Matamoros*, *no espere Ud. tropas*).
- `clave10_1-30-15-49.runs` (paragraph 3, 33 runs, 231 groups; 46/46 overlapping codes `>= 51` agree at `code - 1`, verified on CEHM scans), plus `clave10_1-30-15-49_p1p2.runs` (62 runs, 447 groups, single reader), `clave10_1-30-15-49_sheet2.runs` (14 runs, 124 groups, single reader), `clave10_letter_block_johansson.tsv`, `clave10_1-30-15-49_p3_decode.md`, `clave10_1-30-15-49_p1p2_sheet2_decode.md`, `clave10_new_discoveries.tsv`, and `verify_clave10_p1p2_sheet2.py`.
- Brice Dudout's independent cross-check in PR #2740 agreed on 52 codes under the `-1` shift (0 conflicts; one local slot difference at *es*: 79 in Clave #10 vs 81 in Bravo) and converged 7/7 on `[72]=di, [81]=ex, [85]=fi, [101]=ja, [102]=je, [124]=ño, [145]=ren`.
- `proposed_24_values_johansson.tsv` proposed 24 new Bravo values plus `255 = ciento`; its outside-sourced values are now adopted into `unified_bravo_key.tsv` (excluding `13 = d` and `42 = x`, which have no outside source).

## 2026-12-25 Reading Edition (31/46 = 67.4% of the cipher words)

Strict outside-source rule: a cipher word counts as read only when every letter comes from an outside-sourced key value
in `unified_bravo_key.tsv` (99 entries; `13 = d`, `20 = i`, `42 = x` excluded for lack of an outside source) with no
supplied letter or spelling repair. Accents are editorial.

- **14 Oct (`oct14.runs`, `decryption_oct14_2026-12-25.txt`, `reading_oct14_2026-12-25.md`, `translation_oct14.md`):**
  `51/53` groups mapped (`96.2%`), **`12/16` sure cipher words (`75.0%`)** (`material`, `la`, `reparación`, `Laredo`,
  `de`, `esa`, `plaza`, `tren`, `reparación`, `desvías`, `en`, `puentes`), 4 marked holes (`d[o→e]`, `repa[?]ción`,
  `[con→com]pletamente`, `destru[i]da`).
- **15 Oct (`oct15.runs`, `decryption_oct15_2026-12-25.txt`, `reading_oct15_2026-12-25.md`, `translation_oct15.md`):**
  `93/104` groups mapped (`89.4%`), **`19/30` sure cipher words (`63.3%`)** (`está`, `fuerza`, `mandé`, `relevara`,
  `detenida`, `para`, `marcha`, `sin`, `relevo`, `es`, `elementos`, `sin`, `fuerza`, `amagado`, `fuerzas`, `rebeldes`,
  `temo`, `sin`, `noticias`), 11 marked holes (`destru[i]da`, `pr[u→o]pi[u→o]`, `R[u→o][d]r[i]guez`, `La[?]do`,
  `imposib[ll→l]e`, `[?]do`, `mani[p→o]br[??]`, `[en→em]pleada`, `marcha[?]`, `au[x][i]lio`, `re[?]strución`). Run 6
  (`prupiupara`) segments into two words (`pr[u→o]pi[u→o]` + `para`), revising the preliminary 29-word estimate in
  `oct15_words.tsv` to 30 words. Excluding the single Zacatecas-only entry (`206 = noticia`), 15 Oct is `18/30` (`60.0%`)
  and the combined total is `30/46` (`65.2%`).
- **Value-permutation test (`control.py`, 5,000 shuffles, `lang/lexicons/es.json.gz`):**
  - 99-entry outside-sourced table on `oct14 + oct15` (`145` cross-boundary 4-gram windows): real `-10.768842` vs null
    `-13.679791 ± 0.559068` (max `-11.692028`), **`z = +5.21`**, **`0/5,000`** ties (`p = 0.0002`).
  - 98-entry subset (without Zacatecas-only `206 = noticia`) on `oct14 + oct15` (`141` windows): real `-10.735249` vs
    null `-13.709879 ± 0.568452` (max `-11.686894`), **`z = +5.23`**, **`0/5,000`** ties (`p = 0.0002`).
  - 99-entry table on sibling runs `1.29.12-30` + `1.32.3-41 p2` (`51` windows): real `-11.656091` vs null
    `-13.673169 ± 0.739403` (max `-11.103056`), **`z = +2.73`**, **`16/5,000`** ties (`p = 0.0034`).
  - *Scope note:* Because several entries in `candidate15.tsv` and `proposed_24_values_johansson.tsv` were initially
    hypothesized on `oct14`/`oct15` before being cross-confirmed in Clave #10, sibling telegrams, or the Zacatecas list,
    shuffling the table tests whether this specific code-to-syllable mapping beats random permutations of the same value
    inventory; it is not a blind holdout test on `oct14`/`oct15`.
- **Mechanical replay (`docs/_replay.py --check`):** reproduces `reading_oct14_2026-12-25.md` and
  `reading_oct15_2026-12-25.md` against `unified_bravo_key.tsv` with `0.0%` unmarked differences.

## Prior work

Not in the repository before this folder (Brice Dudout's `rubio1913` notes list this traffic as unread), not in the
Tomokiyo index, and no reading in Narváez's 2015 or 2025 articles (`NOTES_october.md`).

Roberto Sergio Rodríguez Narváez, *Criptografía diplomática, política y militar en México, 1813-1926* (Mexico City,
SRE, Dirección General del Acervo Histórico Diplomático, 2019), ISBN 978-607-446-152-7, was checked on 21–22 Nov 2026
from Andrew Beling's photographs of a loan copy: chapters VII–XI (pp. 261–410) and the name index (pp. 487–495). The
book prints neither these telegrams nor their table. Its index has Manuel Téllez (pp. 391, 393), not Joaquín, and no
Rubio Navarrete. It prints the Carranza-Madero train telegrams of 3–4 Feb 1913 in another alphabet (pp. 294–295,
302–303, figs. 1–3) and the 1921 Argumedo letters (pp. 359–364), where 34 = A against 34 = s here.

## Transcription doubts

- 14 Oct, line 1, last group - read: 143; checked: image, decode; was open until 30 December 2026.
- 15 Oct, six places open until 30 December 2026 - read: 148, 141, 5 33, clear word yo, 69; checked: image, decode, clear copy (draft 1.28.4-23, page 2).
- slips 74, 69, 39, 32, 25, 78 and 148 - read: as written; checked: image (30 December 2026, both telegrams), decode, clear copy for the 15 October telegram; they are the clerk's.

## Doubts as they stood on 25 December 2026

- 14 Oct, line 1, last group (`repa[?]cion`) — read: `?` (`143` or `123` under the watermark); blind visual reading `october14.txt` and Apple Vision disagree; kept as `?`.
- 15 Oct, six positions (`oct15_boundaries.tsv`, `oct15_visual1_ambiguities.txt`) — read: `?`; two blind readers disagree or flag a cut digit; kept as `?`.
- 15 Oct, sheet 2, line 3, the sign after `203` (`marcha[?]`) — read: `?` (group `40` for both blind readers); scan shows `203 yo- Con` with a descending stroke like `y`, probably clear *yo* (issue #2634); kept as `?` until verified by a person.
- 8 Oct (`1.32.3-41`), sheet 1, line 3 — read: `2` (`oct8.consensus`); scan shows `107  2 55 119 67` with a wide space before `2` and no visible `9` (unlike Johansson's note of `92`); kept as `2`.
- Five clerk/encoding slips in `oct14.runs` and `oct15.runs` (`74 = do` for `72 = de`, `69 = con` in `conpletamente`, `39 = u` for `30 = o` in `pr[u]pi[u]`/`R[u]dríguez`, `25 = ll` for `23 = l` in `imposib[ll]e`, `78 = en` in `enpleada`) are preserved verbatim in `decryption_oct14_2026-12-25.txt`/`decryption_oct15_2026-12-25.txt` and counted as holes.

## Remaining gaps

- 14 October: 74 (do) where *de* is wanted, and 69 (con) in *completamente* - blocker: no-key-material (slips of the clerk; no clear copy of these words is known).

Gaps as they stood on 25 December 2026, all others closed since:

- **14 Oct, 4 of 16 cipher words** (`d[o→e]`, `repa[?]ción`, `[con→com]pletamente`, `destru[i]da`): 1 illegible `?` under watermark (`blocker: illegible`), 2 clerk slips (`do`/`con`), and 1 target-only letter code (`20 = i`, lacking an outside source).
- **15 Oct, 11 of 30 cipher words** (`destru[i]da`, `pr[u→o]pi[u→o]`, `R[u→o][d]r[i]guez`, `La[?]do`, `imposib[ll→l]e`, `[?]do`, `mani[p→o]br[??]`, `[en→em]pleada`, `marcha[?]`, `au[x][i]lio`, `re[?]strución`): 6 illegible `?` positions in the blind two-reader consensus (`blocker: illegible`), 4 clerk/handwriting slips (`39 = u` for `30 = o`, `25 = ll` for `23 = l`, `32 = p` for `30 = o`, `78 = en` for `em`), and 3 target-only letter codes (`13 = d`, `20 = i`, `42 = x`) lacking an outside source.

## Escalation

- [x] siblings: cross-checked `1.32.3-41` sheets 1–2 (8 Oct), `1.29.12-30`, and `1.30.15-49` (Clave #10 `-1`).
- [x] clear-pages: 19 July 1913 pencil draft (`DLXXIII.1.30.17-49`) used; `DLXXIII.1.29.15-30` (Zacatecas syllabary list) compared.
- [x] known-keys: Limantour, Villa (#865), and Jalkut (`duron1911`) tested and ruled out; Clave 109 (`rubio1913`) belongs to War Ministry traffic; 99 outside-sourced Bravo entries unified in `unified_bravo_key.tsv` with per-value provenance in `key_provenance.tsv`.
- [x] print: Narváez 2015, 2025, and 2019 (chapters VII–XI and index) checked; no reading.
- [x] key-rebuild: frozen holdout tests (`rerun_tests.py`: 999/1,000 on 14 Oct, 1,000/1,000 on 15 Oct) plus 5,000-trial value-permutation test on the 99-entry outside-sourced table (`control.py`: `z = +5.21` primary, `z = +2.73` siblings).
- [x] retry: verified mechanical replay (`docs/_replay.py --check`, `0.0%` unmarked) and preserved Andrew Beling's November 2026 files verbatim.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- CEHM, DLXXIII.1.29.12-30, 1913 (file): https://www.ww1ciphers.com/m/3444 (Groups read: site 35 of 35; Cyphersolver 0 read (decoding runs used as key evidence)). Credit asked: Modern decryption by George Lasry, December 2026, with the list of Andrew Beling (Cyphersolver, November 2026), Vincent Johansson and Feng-Yi Wang (Cyphersolver, December 2026)
- CEHM, DLXXIII.1.32.3-41, 8 October 1913: https://www.ww1ciphers.com/m/3449 (Groups read: site 114 of 118; Cyphersolver 0 read (decoding runs used as key evidence)). Credit asked: Modern decryption by George Lasry, December 2026, with the list of Andrew Beling (Cyphersolver, November 2026), Vincent Johansson and Feng-Yi Wang (Cyphersolver, December 2026)
- CEHM, DLXXIII.1.30.17-49, 19 July 1913: https://www.ww1ciphers.com/m/3446 (Groups read: site 86 of 88; Cyphersolver 0 read (contemporary glosses only)). Credit asked: Modern decryption by George Lasry, December 2026, with the list of Andrew Beling (Cyphersolver, November 2026), Vincent Johansson and Feng-Yi Wang (Cyphersolver, December 2026)

## 30 December 2026: both telegrams read (issue #5250, Oakly Herrington)

Oakly Herrington, with Claude, found that the struck-out pencil draft DLXXIII.1.28.4-23, page 2, is the telegram of 15 October in clear. The project's hunt
of 23 December had noted the same draft (`research/hunt_2026-12-23/cehm4/attach.json`), but nobody had used it here. It gives:

- an outside source for `13 = d`, `20 = i` and `42 = x`, the three values that were left out on 25 December;
- a check of `206 = noticia`; where the telegram has `215` (rebeldes) the draft has *enemigo*;
- the words in which the clerk slipped.

The six open places of the 15 October telegram read on the scan as 148, 141, 5 33, nothing (203 is followed by the clear word *yo*) and 69. An AI reviewer looked
at the two sheets and agrees. The same reviewer reads the open number in line 1 of the 14 October telegram as 143 (*ra*), so *reparación* is exact there.
The hunt of 23 December reads page 1 of the draft as the wording of part of the 14 October telegram, with *desvíos* over 72 34 170 34 (*desvías* by the table).
The review did not look at that page again.

The new edition is in [herrington_2026-12](herrington_2026-12/): [transcription](herrington_2026-12/transcription.txt), [key](herrington_2026-12/key.tsv) (99 + 3 values),
[words](herrington_2026-12/words.tsv), [output](herrington_2026-12/decryption.txt), [reading](herrington_2026-12/reading.md), [English](herrington_2026-12/translation.md).
`replay.py` at the top of the folder now runs this edition. The files of November and of 25 December are unchanged; the checksums of 25 December for
NOTES.md, profile.json and the replay files no longer hold.

| telegram | numbers | cipher words | from the key | more from the draft | holes |
|---|---|---|---|---|---|
| 14 October | 53 | 16 | 13 | 1 | 2 |
| 15 October | 103 | 30 | 21 | 9 | 0 |

The words that count from the draft: *propio, Rodríguez, Laredo, imposible, maniobrar, empleada, reconstrucción* (slips), *marche* twice (203 stands for the verb), *desvíos*.
By the contributor's report the best of 2,000 shuffled tables misses 126 of 195 letters; the table misses 7. No person has checked the scans or the texts.

## Verification of George Lasry's readings (30 December 2026)

His three messages (1.29.12-30, m/3444; 1.32.3-41 of 8 Oct, m/3449; 1.30.17-49 of 19 July, m/3446) were checked group by group against unified_bravo_key.tsv and our run files (lasry_verification.tsv, lasry_verification.md). 216 of his 221 group values are those of our key and none contradicts it; five are new one-off values (191 coronel, 237 seis, 167 ve, 193 ya, 13 d), plausible only. 13 = d does not give the 15 October gap an outside source: in his own 8 Oct reading it stands in *re(or)ganizaran*. The three messages are outside sources of the key, not counted texts, so they do not change fraction_read (0.6739 when they were checked; the same-day additions of issue #5250, above, changed it). Adding them as texts would be circular for the July draft and the 8 Oct sheets; left to the maintainer.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Guillermo Rubio Navarrete, Lampazos, to General Jefe de la División del Bravo, Monterrey, 19 July 1913](https://www.ww1ciphers.com/m/3446) (his count: none given). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
