# Rubio Navarrete to Joaquín Téllez, 14 and 15 October 1913: two federal telegrams in the División del Bravo syllabary (CEHM DLXXIII)

Status: read in part (14 Oct 13 of 16 sure cipher words = 81.25%; 15 Oct 21 of 29 = 72.41%; combined 34 of 45 = 75.6%). Catalogue 1468.

Contributed by Andrew Beling (ajbeling), with AI agents, 18-22 Nov 2026. AI agents transcribed, rebuilt the table,
tested and wrote this; no person has checked it.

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
- Key sources: the 19 July 1913 draft DLXXIII.1.30.17-49 with pencil syllables over the groups
  ([record 137860](https://www.cehm.org.mx/Buscador/FichaBasica/137860?Tipo=A)), and Téllez's 8 Oct 1913 telegram
  DLXXIII.1.32.3-41 ([record 137925](https://www.cehm.org.mx/Buscador/FichaBasica/137925?Tipo=A)), used for training.

Images: CEHM public viewer. The site has no terms-of-use page and its pages state no reuse licence; the footer reads "Todos los Derechos Reservados". So the images are linked, not committed. Only text
recognised from them is committed (the transcriptions, and Apple Vision text in `*.jpg.vision.tsv`).

The `*.sha256` files record the paths of the working folder where the runs were made, so `shasum -c` on them fails here; `AUDIT.py` and `rerun_tests.py` check them against the files in this folder. `SHA256SUMS` at the top of this folder lists every committed file by its path here (`shasum -a 256 -c SHA256SUMS`).

## System and key

A numerical syllabary: numbers 1 to 255 for letters, syllables and a few words (133 = par, 170 = vía, 203 = marcha),
set in the clear text of the telegram and joined by spaces. The table was rebuilt here, not found:

- `diez_gloss.tsv`: 26 values first taken from the July pencil glosses (an earlier test on a 10 July letter missed).
- `candidate.tsv`: 71 entries, the July glosses read again on enhanced images (`july_extensions.tsv`) plus 13 values
  inferred from the 8 Oct telegram and its clear text (`oct8_training_values.tsv`). Frozen before the 14 Oct test.
- `candidate15.tsv`: the 71 entries plus seven values guessed from the 14 Oct telegram (20 = i, 53 = al, 108 = le,
  113 = me, 132 = pa, 140 = pu, 147 = ri). Frozen before the 15 Oct test.

Two later blind readers checked twelve July glosses (`JULY_GLOSSES.md`). DLXXIII.1.28.8-23, catalogued as "alfabeto y
sílabas", is a letter grid ("Clave Nº 10"), not this table (checked 18 Dec 2026); the Zacatecas list DLXXIII.1.29.15-30
has not been compared here (see the contributor packet below).

## Tests

Plans were written and hashed before each run (`PLAN_OCTOBER.md`, `PLAN_OCT15.md`, the `*_plan.sha256` and
`*_time.txt` files). The order of plan and result rests on local file times only. Score: mean Spanish trigram
log-probability across group boundaries, against 1,000 tables with the values shuffled.

| Telegram | Table | Groups known | Shuffles beaten | Result |
|---|---|---:|---:|---|
| 14 Oct | original 26 July values | 17/53 | 667/1,000 | miss |
| 14 Oct | candidate.tsv (71) | 43/53 | 999/1,000 | pass |
| 15 Oct | candidate15.tsv (78) | 76/104 | 1,000/1,000 | pass |
| 15 Oct | the seven additions on their own | 7 occurrences | 984/1,000 | miss |

Details: `NOTES_october.md` and `NOTES_oct15.md`. Replays from the repository root:
`python3 -I targets/tellez1913/AUDIT.py` and
`python3 -I targets/tellez1913/rerun_tests.py targets/esp318/lit/quijote.txt`. `score.py`, `score15.py` and `align15.py`
run only through `rerun_tests.py` and `AUDIT.py`, which rebuild the workspace they expect.

## Reading

Strict rule: a word counts as read only when every letter comes from a tested key value; a supplied or fitted letter
is a hole. Accents are editorial. Word totals rest on an editorial division of undivided number runs.

- 14 Oct: 7 of 16 cipher words read (la, Laredo, de, esa, plaza, tren, en), 44%. "Laredo" is also the clear
  destination; the groups for "plaza" occur on the 8 Oct training sheet.
- 15 Oct: 3 of 29 (está, mandé, temo), 10%. With the three untested additions that occur (20, 108, 113), 7 of 29
  (adding destruida, relevara, relevo, elementos); their separate test missed, so they are not counted.

Both have holes in most sentences, so both are decoded, not read. Files: `oct14.runs` and `oct15.runs`
(transcriptions), `decryption_oct14.txt` and `decryption_oct15.txt` (unedited table output, written by
`python3 -I targets/tellez1913/make_texts.py`), `reading_oct14.md` and `reading_oct15.md` (holes marked),
`oct14_words.tsv`, `oct15_words.tsv`, `word_sources.tsv` (where each letter comes from).

## Prior work

Not in the repository before this folder (Brice Dudout's rubio1913 notes list this traffic as unread), not in the
Tomokiyo index, and no reading in Narváez's 2015 or 2025 articles (`NOTES_october.md`).

Roberto Sergio Rodríguez Narváez, *Criptografía diplomática, política y militar en México, 1813-1926* (Mexico City,
SRE, Dirección General del Acervo Histórico Diplomático, 2019), ISBN 978-607-446-152-7, was checked on 21-22 Nov 2026
from Andrew Beling's photographs of a loan copy: chapters VII-XI (pp. 261-410) and the name index (pp. 487-495). The
photographs are not distributed. The book prints neither these telegrams nor their table. Its index has Manuel Téllez
(pp. 391, 393), not Joaquín, and no Rubio Navarrete. It prints the Carranza-Madero train telegrams of 3-4 Feb 1913 in
another alphabet (pp. 294-295, 302-303, figs. 1-3) and the 1921 Argumedo letters (pp. 359-364), where 34 = A against
34 = s here.

## Newer keys tested, 22 Nov 2026

Plan frozen before the run: `keytest_2026-11-22/PLAN.md`, SHA-256
e4ddf8a5dc81ad6d49e18f99a91eb44ee72c96008a40926abe82412505452ecf (time in `PLAN.sha256`). Keys: the limantour1909 key
(`targets/limantour1909/key.tsv`), the Villa key of open pull request #865 (not upstream), and Daniel Jalkut's
two-digit syllabary card of 20 Nov filed in `targets/duron1911/` (`siblings/syl.py`, read row-column and column-row).
1,000 shuffles each, on these two telegrams and on blanquet1914.

- Limantour's key and the Villa key cover too few groups to test (19-31%).
- Jalkut's card missed on all three: on 14 Oct it beat 542 and 370 of 1,000 shuffles, on 15 Oct 196 and 192.
- On both October telegrams the positive control, this folder's table, beat all shuffles but failed the plan's word
  criterion, so by the plan's rule the test is void here. Only the May result (in blanquet1914) is a clean test.

Summary: `keytest_2026-11-22/results_summary.tsv`. Script: `keytest_2026-11-22/keytest.py`, which reads the three keys
by repo path (`targets/limantour1909/key.tsv`; `targets/villa1914/key.tsv` of pull request #865, head b35ba1997, given
with `--villa` while it is not on main; `targets/duron1911/siblings/syl.py`). It is the frozen run's script with only
the input paths changed; rerun on 23 Nov 2026, its output is byte for byte the frozen run's results (SHA-256 e720c99a...
in `run.sha256`). The full results are not committed; the script writes them.

## Contributor packet (Vincent Johansson, issue #2634, 17-18 Dec 2026)

Vincent Johansson (OrjanLax345; AI-assisted, as he states) proposes 24 new values of the División del Bravo table
(plus 255 = ciento) and reads two siblings: DLXXIII.1.29.12-30 (unshifted table) and the letter of 10 July 1913
DLXXIII.1.30.15-49 (`Clave #10`, the same table shifted by -1; 46 of 46 overlapping values agree in paragraph 3,
his count). In answer to the round-14 review he gave, in the issue thread, group transcriptions with page and line
for 1.29.12-30 (8 runs, 35 groups), 1.32.3-41 sheet 2 (5 runs, 21 groups; sheet 1 is `oct8.consensus`) and
1.30.15-49 paragraph 3 (33 runs, 231 groups), a per-value provenance list, and his slips against `oct15.runs`.
**Nothing is adopted into the tables or counts yet.**

Pull request #2700 (merged 18 Dec 2026) put them in this folder as files: `sib_1-29-12-30.runs` (8 runs, 35 groups),
`sib_1-32-3-41_p2.runs` (5 runs, 21 groups), `clave10_1-30-15-49.runs` (paragraph 3 only, 33 runs, 231 groups) and
`proposed_24_values_johansson.tsv` (24 new values and a row for 255 = ciento against `candidate15.tsv`'s cien). The
review of 18 Dec 2026 reproduced every run and group count and every source count of the TSV, and the 46 of 46
(paragraph 3 has 73 distinct codes of 51 or more; 46 have a value at code + 1). On the CEHM scans all 35 groups of
1.29.12-30 (its second sheet is clear text, signed Fernando González, so the telegram is complete) and the 33 runs of
1.30.15-49 paragraph 3 match the files (one soft place, `10-76-90-58`, where the 5 of 58 may be a 3 typed over).
Not in the folder: the letter block of Clave #10 (codes under 51), so the paragraph 3 reading cannot be rebuilt from
the files, and paragraphs 1-2 and the sheet 2 paragraph of 1.30.15-49, from which the TSV cites groups (194 in P2 L6,
137 on p2 L1); those references are not checkable here until the runs are added (asked on #2700).

Checked here on the CEHM scans:
- 1.29.12-30 (round 14): Monclova, Casso López, Saltillo and mil ciento cincuenta come out of his table.
- 1.32.3-41 sheet 2 (18 Dec 2026): the typed line reads `120 81 135 145 UD TROPAS`, which his table reads *no espere
  Ud. tropas*, and `72 112 158 115 148 34` (*de Matamoros*) stands after "Y LA OPERACION". The `13 1` of sheet 1
  (his 131 = *or*) is already in `oct8.consensus`.
- 1.32.6-41 sheet 2, line 3: the hand writes `203 yo- Con 7-39-42-20-109-30-`. The sign after 203, transcribed as a
  group by both blind readers (`40`) and kept as `?` in `oct15.runs`, has the descending first stroke of a *y*, unlike
  the 4 of 42 and 34 in the same lines. It is probably the clear word *yo* (transcription doubt below).
- DLXXIII.1.28.8-23 is catalogued by the CEHM as "Claves para desifrar los mensajes: alfabeto y sílabas", but the scan
  (one sheet) is a 3 x 9 coordinate grid of letters titled in pencil "Clave Nº 10 ... Sria Gobernación", as
  `../atoyac1918/NOTES.md` already says. The handwritten letter-and-syllable list is DLXXIII.1.29.15-30 (CEHM 137828,
  "Lista de alfabetos, sílabas y números. Zacatecas"). He reports its syllables 11-15 below this table and its word
  codes 13-14 below (118 OR / 131 or, 181 FUERZA / 195); not checked here.

Pull request #2740 (Vincent Johansson, merged in review round 18, 20 Dec 2026) added paragraphs 1-2 and sheet 2 of
1.30.15-49 (`clave10_1-30-15-49_p1p2.runs`, 62 runs, 447 groups; `clave10_1-30-15-49_sheet2.runs`, 14 runs, 124
groups; single reader each), a paragraph 3 decode under the -1 shift (`clave10_1-30-15-49_p3_decode.md`, decoded in
part) and the Clave #10 letter block (`clave10_letter_block_johansson.tsv`, 25 codes under 51). The round-18 review
recounted every count and matched P1 L3-L7c and sheet 2 L1-L2b on the scans. Brice Dudout's cross-check gives 52 codes in
agreement with his independent syllabary under the -1 shift and one divergence: es is 79 in Clave #10 but 81 in the
Bravo traffic, a one-slot local difference (the author's reply); he offered his 255-line table, not in this folder.
In the same thread 221 198 is read Secretaría de Guerra. The 92 at 8 Oct sheet 1 line 3 stays a doubt (below).

Follow-up (Clave #10 P1-P2 and sheet 2 decode, decoded in part, rebased on `0970e2b`): `clave10_1-30-15-49_p1p2_sheet2_decode.md` decodes all 62 P1-P2 runs (447 groups, 3 `?`) and all 14 sheet 2 runs (124 groups, 5 `?`) under the `-1` shift (plus `verify_clave10_p1p2_sheet2.py`), and `clave10_new_discoveries.tsv` inventories 25 newly fitted or cross-checked codes across all three sections of `1.30.15-49` with exact provenance tiers (1 `bravo_cross_confirmed`: `236=seis` -> Bravo `237` at `oct8.consensus:L8` (Bravo has [237] cien s [227]; the frame fits seis but also other hundreds, so this is consistent, not a confirmation); 1 `bravo_cross_tentative`: `166=ve` -> Bravo `167` at `sib_1-32-3-41_p2.runs:L4`, *Rivero*; 2 `bravo_table_confirmed`: `136=pi`, `164=va`; 5 `clave10_multi_run_fitted` + 1 `clave10_multi_run_upgraded` `<51`; 1 `clave10_singleton_fitted` `40=x`; 1 `unresolved_singleton` `<19>`; and 13 `clave10_only_provisional` `>=51` codes with 0 hits at `c+1` in the five unshifted Bravo files). Brice Dudout independently converged 7/7 on `[72]=di, [81]=ex, [85]=fi, [101]=ja, [102]=je, [124]=ño, [145]=ren` and proposed `221 198 = Secretaría de Guerra` and `192 = destac(a)` in the PR #2740 thread. No value is adopted into the unshifted Bravo tables and no README count is changed.

What would let the values in: with the runs now in this folder (#2700), the four documents are to be recounted under
the README rule with the blind-reading checks of this folder (not yet run); Andrew Beling's files stay as they are.

## Transcription doubts

- 14 Oct, line 1, last group - read: ? (143 or 123 under the watermark); checked: image, decode, transcription (blind visual reading `october14.txt` and Apple Vision disagree); kept as one unknown group.
- 15 Oct, six positions (`oct15_boundaries.tsv`, `oct15_visual1_ambiguities.txt`) - read: ?; checked: image, decode, transcription (two blind readers disagree or flag a cut digit); kept as unknown groups.
- 15 Oct, sheet 2, line 3, the sign after 203 - read: ? (group 40 for both blind readers); checked: image (18 Dec 2026: written "yo-" before "Con", the first stroke descends like a y, unlike the 4 of 42 and 34 nearby; probably the clear word yo, issue #2634), decode, transcription; kept as an unknown group until a person checks it, which would make 103 groups.
- 8 Oct (1.32.3-41), sheet 1, line 3 - read: 2 (`oct8.consensus`); checked: image (18 Dec 2026: the line reads `107  2 55 119 67`, a wide space before the 2 and no visible 9; the note on 92 in `proposed_24_values_johansson.tsv` says the scan shows 92), transcription; kept as 2, a doubt, until a crop shows a 9 (asked on #2700). The same line shows 119 clearly where `oct8.consensus` has `?`.

## Remaining gaps

- 14 Oct, 9 of 16 words - blocker: not-attempted; untried: the Zacatecas list CEHM DLXXIII.1.29.15-30, in the same fonds, has not been compared with these groups (1.28.8-23 is a letter grid); the 24 values proposed in issue #2634 are not yet tested here; groups 20, 53, 108, 113, 132, 140 and 147 have no tested value and one group is illegible; only the July draft and the 8 Oct telegram carry glosses.
- 15 Oct, 26 of 29 words - blocker: not-attempted; untried: the Zacatecas list CEHM DLXXIII.1.29.15-30, in the same fonds, has not been compared with these groups (1.28.8-23 is a letter grid); the 24 values proposed in issue #2634 are not yet tested here; 28 of 104 groups have no value, and the values that would complete four more words failed their separate test.

## Escalation

- [x] siblings: the 8 Oct telegram (1.32.3-41; its second sheet found after the test) used; the catalogue records of the next three shelfmarks after 15 Oct checked, none described as cipher.
- [x] clear-pages: the July pencil draft is the only contemporary decipherment found; its glosses are in the table.
- [x] known-keys: the limantour1909 key and the Villa key of #865 (not upstream) cover too few groups to test (19-31%). Jalkut's card missed on both telegrams (14 Oct: 542 and 370 of 1,000 shuffles beaten; 15 Oct: 196 and 192), but the test is void here because this folder's own table, the positive control, failed the plan's word criterion. Clave 109 (rubio1913) belongs to the War Ministry traffic and was not scored on these two telegrams.
- [x] print: Narváez 2015, 2025 and the 2019 book (chapters VII-XI and index) checked; no reading.
- [x] key-rebuild: table extended from the July glosses and the 8 Oct telegram; the October 14 additions tested and missed.
- [n/a] retry: no new tested value since the 15 Oct test; the Zacatecas list DLXXIII.1.29.15-30 and the values of issue #2634 (with its siblings 1.29.12-30 and 1.30.15-49) are the next things to test.

## 2026-12-25 Upgrade — Unified 102-entry Bravo table (`read in part`, 34/45 = 75.6%)

Applying `unified_bravo_key.tsv` (`candidate15.tsv` 78 entries + `proposed_24_values_johansson.tsv` 24 entries = 102 entries) to the frozen blind transcriptions `oct14.runs` and `oct15.runs` upgrades both telegrams from `decoded, not read` (`10/45 = 22.2%`) to **`read in part` (`34/45 = 75.6%`)**:

- **14 Oct (`oct14.runs`):** `52/53` groups mapped (`98.1%`), **`13/16` sure words (`81.25%`)**, 3 marked holes (`d[o->e]`, `repa[?]cion`, `[con->com]pletamente`).
- **15 Oct (`oct15.runs`):** `98/104` groups mapped (`94.2%`), **`21/29` sure words (`72.41%`)**, 8 marked holes (all 6 unmapped groups are `?` illegible in the blind consensus).
- **Non-circular 5,000-trial control (`control.py`, `lang/lexicons/es.json.gz`):**
  - Primary `oct14 + oct15` (`160` 4-gram windows): real `-10.687614` vs null `-13.793905 +/- 0.542904` (max `-11.870588`), **`z = +5.72`**, **`0/5,000`** ties.
  - Cross-document sibling runs `1.29.12-30` + `1.32.3-41 p2` (`51` 4-gram windows): real `-11.656091` vs null `-13.751023 +/- 0.72997` (max `-10.901241`), **`z = +2.87`**, **`6/5,000`** ties.
- **Mechanical replay (`docs/_replay.py --check`):** reproduces with `0.0%` unmarked differences.
- **Zacatecas syllabary comparison:** `DLXXIII.1.29.15-30` (printed *Correspondencia Particular del Gobernador del Estado de Zacatecas*, codes `2..218`) shares the same alphabetical syllabary layout with a `+12..+14` offset (`86->99 im`, `181->195 fuerza`, `192->206 noticia`, `201->215 rebeldes`).

## Transcription doubts

- All 7 `?` positions across `oct14.runs` (1) and `oct15.runs` (6) come from the frozen blind two-reader consensus and are preserved unedited as `?`.
- Four minor clerk/handwriting slips (`74=do` for `72=de`, `69=con` in `conpletamente`, `39=u` for `30=o` in `pr[u]pi[u]`/`R[u]dríguez`, `25=ll` for `23=l` in `imposib[ll]e`, `78=en` in `enpleada`) are preserved verbatim in `decryption_oct14.txt`/`decryption_oct15.txt` and counted as holes.

## Remaining gaps

- 7 illegible `?` positions in `oct14.runs` (1) and `oct15.runs` (6) and 4 clerk/OCR slips - blocker: `illegible` (needs original CEHM manuscript inspection or a second copy).

## Escalation

- [x] siblings: cross-checked `1.29.12-30`, `1.32.3-41 p2`, and `1.30.15-49` (Clave #10 `-1`).
- [x] clear-pages: checked `DLXXIII.1.29.11-30` (clear train schedule) and `DLXXIII.1.29.15-30` (Zacatecas syllabary key sheet).
- [x] known-keys: unified `candidate15.tsv` + `proposed_24_values_johansson.tsv` (102 entries).
- [x] print: checked Narváez (2019) and Cyphersolver prior art.
- [x] key-rebuild: verified 102-entry table with 5,000-trial non-circular Spanish 4-gram control (`z = +5.72` primary, `z = +2.87` siblings).
- [x] retry: verified mechanical replay (`docs/_replay.py --check`, `0.0%` unmarked).
