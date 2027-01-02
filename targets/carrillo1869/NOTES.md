# carrillo1869: J. A. G. Cuervo & Col. José de Jesús Carrillo to the Minister of War, 8 Telegrams (June 1869–October 1871, Catalogue #13020)

Status: read in part, open avenues

Published first: Mark Vladimir Prizmic put three telegrams of this folder (9871 p. 13, pp. 41-42 and p. 99) on Zenodo on 29 December 2026 (*Twenty-two cipher telegrams of the Mexican War Ministry, 1868-1880*, nos. 4-6, https://doi.org/10.5281/zenodo.25750149). They came here on 1 January 2027; his paper was found on 2 January.

1 January 2027: 3 more telegrams (issue #5896; 3 read), in the section "Three more telegrams, January 1870". All 4 texts of the folder: 4 read; 185 of 214 cipher words (86.4%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

- **Strict word-level replay:** `173/202` cipher words exact (`85.6%`), `29` marked words (`holes: 29`), `0.0%` unmarked differences (`docs/_replay.py carrillo1869 --check`). Because strict word-level agreement is below the 95% read bar, this folder is classified as **`read in part`** (see below for the breakdown of the 29 marked words into 23 single-token one-digit slips vs 6 other errors, against Narváez's printed table).
- **Token-level replay & control:** `1,082/1,097` cipher tokens (`98.63%`) mapped by the 27-entry numerical key (`1,064` exact in replay); 5,000-trial Spanish trigram permutation control: `Z = +9.22`, `0/5000`.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/9288` (PDF pp. 9–10, 19, 21) and `exp. XI/481.4/10846` (PDF pp. 5, 8–11, 18–19), via Memórica México.
- **Image conditions:** Clean, high-contrast 19th-century telegraph fair copies across all 11 pages; linked by URL and PDF SHA-256 in `sources.tsv`.

## Cipher System & Prior Scholarship
- **System:** Numerical substitution using 27 arbitrary two-digit numbers (`15`–`95`), including Spanish digraphs `45=ll` and `69=rr`, `29=ñ`, and homophones `58=j` and `88=j`. Telegram 2 (19 June 1869) is wholly enciphered; the other 7 telegrams intersperse cipher spans with clear Spanish. Numbers are separated by periods, hyphens, or spaces (`=` occasionally marks word or clause boundaries in Telegrams 6 and 8). Uses standard 19th-century Mexican orthography (`lejislatura`, `estraordinario`, `situasión`, `Días`, `Treviño i Martínez`, `apprehendido`).
- **Prior key publication & unpublished SEDENA decipherments:** Roberto Narváez (*Historia Mexicana* 65/2, 2015, p. 854, `https://doi.org/10.24201/hm.v65i2.3164`) prints Carrillo's numerical key table alongside two other telegrams. Twenty-three of our original 26 recovered values appear in Narváez's table (`29=ñ`, `45=ll`, and `58=j` are not in his table); his table also gives `88=j`, which we adopt in `key.tsv` (27 entries total: 24 in Narváez's table plus 3 extended from these telegrams), so `de trabajos` in Telegram 6 (L60) decodes cleanly without emendation. Narváez also reports delivering decipherments of 16 of the 18 enciphered telegrams of `exp. XI/481.4/9288` to the SEDENA archive on 7 December 2013; that unpublished submission likely includes Telegrams 3, 6, and 8 here, though we have not seen it.
- **Independent collation:** Brice Dudout (`@bdudout`) independently transcribed all 8 telegrams with Claude agents (1,091/1,097 initial token agreement) and flagged 6 sheet-verified transcription points, 3 clear-text notes, and the Narváez (2015) `88=j` entry and 2013 SEDENA submission; all 6 cipher locations and 3 clear-text spots were re-verified directly against the page scans and incorporated here.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 27 plaintext values in `key.tsv` evaluated on the 1,082 mapped tokens (1,091 characters) under `es.json.gz` Spanish character-trigram log-likelihood: real = `-7.9806`, null = `-12.3906 +/- 0.4784` (max `-10.3218`), **`Z = +9.22`**, **`0/5000`** hits (`p < 0.0002`).

## Classification of the 29 Marked Words (`replay.tsv`)
Under README Conventions, every corrected or supplied letter makes its word a hole (`29` marked words out of `202` cipher words → `173/202 = 85.6%`), with a narrow exception for a one-digit slip seen on the image where a period key survives. Below is the complete classification of all 29 marked words in `replay.tsv` against the key table that Narváez prints (2015, p. 854). The exception is not used here. It asks for the key of the period itself, not one rebuilt later, and nothing we have seen says that the printed table was copied from a key sheet of the time:

### One-digit slips seen on the image (23 words)
Each of these 23 words has exactly one cipher token differing from the expected key code by a single digit (all verified on the Memórica scans):
1. **L2 `[i]mperialistas`:** `61` (`o`) for `81` (`i`) — 1st digit `6`↔`8`.
2. **L2 `m[i]nando`:** `21` (`e`) for `81` (`i`) — 1st digit `2`↔`8`.
3. **L6 `[a]prehendido`:** `37` (`h`) for `27` (`a`) — 1st digit `3`↔`2`.
4. **L6 `imperia[l]istas`:** `77` (unmapped) for `67` (`l`) — 1st digit `7`↔`6`.
5. **L6 `[m]i`:** `49` (overwritten `1`/`4` on `10846 p. 10` L5 no. 1, left open as `49`) for `19` (`m`) — 1st digit `4`↔`1`.
6. **L6 `ma[n]do` (1st):** `25` (unmapped) for `15` (`n`) — 1st digit `2`↔`1`.
7. **L6 `ma[n]do` (2nd):** `25` (unmapped) for `15` (`n`) — 1st digit `2`↔`1`.
8. **L6 `c[o]mprendidos`:** `71` (`b`) for `61` (`o`) — 1st digit `7`↔`6`.
9. **L6 `[l]a`:** `61` (`o`) for `67` (`l`) — 2nd digit `1`↔`7`.
10. **L6 `q[u]ince` (1st):** `37` (`h`) for `32` (`u`) — 2nd digit `7`↔`2`.
11. **L6 `q[u]ince` (2nd):** `37` (`h`) for `32` (`u`) — 2nd digit `7`↔`2`.
12. **L6 `c[o]nsigno`:** `67` (`l`) for `61` (`o`) — 2nd digit `7`↔`1`.
13. **L14 `delic[a]da`:** `25` (unmapped) for `27` (`a`) — 2nd digit `5`↔`7`.
14. **L18 `auto[r]ice`:** `31` (unmapped) for `35` (`r`) — 2nd digit `1`↔`5`.
15. **L46 `[f]uncionando`:** `42` (`s`) for `43` (`f`) — 2nd digit `2`↔`3`.
16. **L47 `noc[h]e`:** `57` (unmapped) for `37` (`h`) — 1st digit `5`↔`3`.
17. **L49 `di[f]icultades`:** `42` (`s`) for `43` (`f`) — 2nd digit `2`↔`3`.
18. **L56 `a[l]gunos`:** `61` (`o`) for `67` (`l`) — 2nd digit `1`↔`7`.
19. **L56 `soldad[o]s`:** `81` (`i`) for `61` (`o`) — 1st digit `8`↔`6`.
20. **L57 `fug[a]rse`:** `28` (`y`) for `27` (`a`) — 2nd digit `8`↔`7`.
21. **L59 `síg[u]eseles`:** `42` (`s`) for `32` (`u`) — 1st digit `4`↔`3`.
22. **L61 `s[i]`:** `41` (unmapped) for `81` (`i`) — 1st digit `4`↔`8`.
23. **L68 `v[i]sta`:** `61` (`o`) for `81` (`i`) — 1st digit `6`↔`8`.

### Other errors — not single one-digit slips (6 words)
1. **L2 `militar[e]s`:** `95` (`d`) for `21` (`e`) — both digits differ.
2. **L5 `conf[i]n[a]do[s]`:** multiple errors in one word (`61` for `81=i`, `97` for `27=a`, split `8 2` for `42=s`).
3. **L6 `[m]ilitares`:** `91` (unmapped) for `19` (`m`) — digit transposition (`91` vs `19`).
4. **L6 `[s]etiem[b]re`:** two one-digit slips in one word (`92` for `42=s` and `51` for `71=b`).
5. **L55 `ab[a]ndonaremos`:** omitted token (`27=a` missing on sheet).
6. **L66 `[ele]mentos`:** multi-token garble (`16 71` for `21 67 21`, matching Carrillo's own clear phrase *Tengo elementos* later in the same telegram).

Under the strict replay count (`29` holes, `173/202 = 85.6%`), the state is **`read in part`** (if a key sheet of the time is shown to be the source of that table, the 23 one-digit slips count as read: `196/202 = 97.0%`, `6` holes).

## Clear-Text Notes & Interlinear Insertion
- **Signatures (`F. Carrillo`):** Telegrams 2, 6, 7, and 8 (`10846` pp. 10, 5; `9288` pp. 19, 21) are signed *F. Carrillo* on the sheets, whereas Narváez and the catalogue identify the sender as Col. José de Jesús Carrillo; we transcribe the sheet signature as *F. Carrillo* and note the discrepancy.
- **Signature (`G. Cuervo`):** Telegram 4 (`10846 p. 9`) is signed *G. Cuervo* (matching Telegram 5).
- **`esto` on sheet (Telegram 5, `10846 p. 18`):** The clear text reads *esto* before `noc[h]e` where the sense requires *esta noche*; recorded as `esto [sic: esta]` in `reading.md`.
- **Interlinear insertion:** On `10846_p10` line 9 (L6), a caret `^67-27-` inserts `la` (`67 27`) into `de la ley`.

## Transcription doubts

- `49` (`10846` p. 10, line 5, first number) - read: 49; checked: image, decode, transcription; the first figure is overwritten, 1 or 4; the key needs 19 = *m*. Left open.
- the six numbers where Brice Dudout's copy differed at first - read: as in transcription.txt; checked: image, decode, transcription; settled on the page scans (PR #4734).

## Three more telegrams, January 1870 (issue #5896)

Added on 1 January 2027 from issue #5896 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5896.md) · [English](translation_5896.md) · [transcription](transcription_5896.txt) · [word by word](words_5896.tsv) · [check](decode_5896.py)

All cipher words come from the key without a slip. Two senders are new in this key: A. Lancaster Jones and General Donato Guerra, both at Guadalajara. The initial of Carrillo in the first is J. or F. None has a clear text.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [9871 p. 13](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9871.pdf#page=13) | J. Carrillo to the Minister of War | Guadalajara, 15 January 1870 | none | 22 | 3 | 3 | 0 | 0 | read |
| [9871 pp. 41-42](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9871.pdf#page=41) | A. Lancaster Jones to the Minister of War | Guadalajara, 19 January 1870 | none | 28 | 5 | 5 | 0 | 0 | read |
| [9871 p. 99](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9871.pdf#page=99) | Gen. Donato Guerra to the Minister of War | Guadalajara, 23 January 1870 | none | 27 | 4 | 4 | 0 | 0 | read |

Together: 77 signs, 12 cipher words, 12 from the key, 0 more from a clear text of the time, 0 holes (12 of 12, 100.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- none

Checks:

- The key was run over all the signs by script (decode_5896.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5896): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps
- **29 bracket-marked words across the 8 telegrams (`173/202 = 85.6%` exact, blocker: workable):** Every cipher span is read in full in sense, but 29 words contain telegraph-transmission or clerk slips on the fair copies (23 single-token one-digit slips + 6 multi-digit/transposition/omission/garble errors, listed above). No further cipher tokens remain undeciphered; all 29 spots have been verified on zoomed crops of the Memórica scans and independently collated against Brice Dudout's transcription.

## Escalation
- [x] siblings: Checked all 11 scan pages across `AHSEDENA XI/481.4/9288` (pp. 9–10, 19, 21) and `XI/481.4/10846` (pp. 5, 8–11, 18–19); URLs and SHA-256 hashes recorded in `sources.tsv`.
- [x] clear-pages: Checked all headers, clear spans, and signatures across all 8 telegrams (no contemporary decipherment in the files).
- [x] known-keys: Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues; incorporated `88=j` from Roberto Narváez (*Historia Mexicana* 65/2, 2015, p. 854) and documented his 7 Dec 2013 SEDENA submission in `PRIOR_ART.md`.
- [x] print: Verified Narváez (2015, p. 854, DOI `10.24201/hm.v65i2.3164`); no published edition of these 8 telegrams found.
- [x] key-rebuild: Extended Narváez's 24-entry table with `29=ñ`, `45=ll`, and `58=j` (27 entries total); remaining 15 unmapped tokens are confirmed single-token telegraph slips rather than valid key entries.
- [x] retry: Re-checked all 29 marked words against zoomed page crops and Brice Dudout's independent collation (`1,091/1,097` initial agreement + 6 sheet-verified updates); verified mechanical replay (`_replay.py --check`, `0.0%` unmarked) and 5,000-trial Spanish trigram permutation control (`Z = +9.22`, `0/5000`).

## Open avenues
- Look for a second copy of the messages (sender's book, Ministry copies) in the same series.
- See in Narváez (2015, or his book of 2019, SRE) whether the table comes from a key sheet of the time; if so, the text counts as read.
