# Plutarco Elías Calles to Álvaro Obregón: the Suaqui Grande telegram in the ZZZR table, 10 May 1916

Status: read in part. All 131 cipher groups decode under one four-row table, ZZZR, recovered from the ciphertext alone.
18 of the 25 cipher words read exactly (72%); the other 7 each contain one letter repaired or supplied, and are
counted as holes. Every hole has an outside blocker (Remaining gaps).
The repository's reading verdict for this telegram is "not established": the statistical test is underdetermined (one telegram, 131 groups, 49 sign types). The maintainers keep the label "read in part" because every repair is marked and the Spanish reads as sense (PR #1902 review, 11 Dec 2026).

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5771](reading.md) | 10 May 1916 | Calles (Agua Prieta) → Obregón (Ciudad Juárez) | 25 | 7 | 72.0% | [English](translation.md) |

## The document

Catalogue 5771. Telegram no. 10, Agua Prieta, 10 May 1916 (header time 5 p.m.), to General Álvaro Obregón, Ciudad Juárez,
marked “muy urgente”, signed “Gral. P. Elías Calles”. A typed received copy on a Telégrafos Federales form. FAPECFT,
Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inventory 81, fol. 8; University of New Mexico facsimile, fapecft
item 507, PDF p. 8 ([scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/507/download#page=8)).

## What the telegram says

Calles reports that in the region of Suaqui Grande (central Sonora) a large party of Yaquis attacked the force of
Captain R. Valenzuela and defeated it; the captain and, probably, nine soldiers are missing; forces have been sent to
protect the region. In May 1916 Calles commanded in Sonora, and Obregón, Secretary of War, was at Ciudad Juárez for his
talks with General Hugh L. Scott on the Punitive Expedition (the telegram is addressed there); Yaqui raids in central Sonora were reported in the US
press the same month (Outside accounts).

The place (*Suaqui Grande*), the attackers (*yaquis*), *derrotándola* and the number are in cipher; the captain's name
and the words around the runs are in clear, and every join between clear and cipher is grammatical: the cipher
phrase *el referido capitán* refers back to the clear *capitán R. Valenzuela*.

## The key

Four rows of signs, 01–26, 27–52, 53–78 and 79–99, each counting forward through A–Z (with wraparound) from the
letters Z, Z, Z and R: A = 02, 28, 54, 88. 00 does not occur in the telegram, so its value is not known. The full
table is in [key.tsv](key.tsv). This table family was first shown on FAPECFT telegrams by Prabal Gupta (1915
traffic) and by impossiblebearclaw (BZBK and QJSV, PRs #1857 and #1845); ZZZR itself occurs in no other telegram found.

Method: key recovered from ciphertext-only. The search ([fit.py](fit.py), results in [fit.json](fit.json)) scores
every one of the 26⁴ = 456,976 row starts on the 131 groups with a Spanish letter 4-gram model built from the 1918
*Libro Rojo* (Internet Archive text, [sources.tsv](sources.tsv)), counted inside each cipher run. It is given no clear
word, crib or reading.

| Test | Result |
|---|---|
| Whole telegram | ZZZR first, −5.017 (log10 per 4-gram); next ZZZV −5.184, ZZZF −5.346 |
| Held out | search on the first two runs (67 groups, before the clear word *infórmanme*) again gives ZZZR; on the other 64 groups the frozen key scores −5.087, first of all 456,976 keys; 0 of 2,000 within-run shuffles and 0 of 20,000 random keys as high (best shuffle −5.873) |
| Key choice | the full search refitted on 200 telegrams made by shuffling all 131 groups: best −6.250, mean −6.697; 0 of 200 reach −5.017 |
| Rows kept | the full search refitted on 199 telegrams with the groups permuted only within each row of each run, so every position keeps its row: best −6.246; 0 of 199 reach −5.017 |
| Planted | 60 *Libro Rojo* passages with the telegram's run lengths, random key and homophone choice, 7% one-digit faults: the search recovers the key in 60 of 60 (best scores: median −4.54, 5th percentile −5.01) |
| Second model | the frozen fit of PR #1861 (group `calles`, a Larra Spanish model, natural log per sign) chose the same table, −2.391, from the same telegram with an empty crib list |
| Repository test | `docs/_validate.py` on all 131 groups: the reading scores −2.91 (natural log per letter) against −6.25 for random keys (z 8.3), but a free homophonic key annealed onto the shuffled groups reaches −2.62 (mean −2.74), so the verdict is *underdetermined*: with 49 sign types over 131 groups (2.7 per type) the test, which lets every type take any letter, cannot tell; it does not use the four-row structure that the search above tests |
| Published tables | the eleven tables published for this correspondence and LFVC (Obregón's telegram to Calles of the same day, 5774, which answers Calles's message of 9 May relaying General Estrada's report of a lack of ammunition, not 5771) score −7.39 or lower on 5771 ([known_tables.py](known_tables.py)) |

Limits. One telegram of 131 groups; no other document in ZZZR is known. The held-out split is inside the telegram
and was examined after the whole text had been seen, so it is not a prospective blind test, and the controls do not
account for the choice of this telegram among the archive's. The fourth row (79–99) rests on 9 signs, the fewest; the
first three rows and the fourth are jointly supported on this sheet. The planted passages come from the scoring corpus.

## The repairs

Eight groups decode to a letter the sense does not take, and one letter is missing. Each faulty group is one digit
away from a group for the needed letter (one also by swapping its two digits). The digits were checked on enlargements
of the scan: the faults are on the sheet, not in the transcription. The same copy has typing slips in its clear words
(CSLLES, PARATICIPANDOLE, SUPERIO). Line numbers count typed lines of [transcription.txt](transcription.txt);
groups count the two-digit groups of that line. From [faults.py](faults.py), [faults.json](faults.json).

| Word | Line, group | Typed | Gives | Needed | Groups for it | One digit away |
|---|---|---|---|---|---|---|
| un[a] | 5, 15 | 12 | k | a | 02 28 54 88 | 02 |
| a[s]altó | 6, 20 | 22 | u | s | 20 46 72 80 | 20, 72 |
| [+d]errotándol[a] | 7, before group 3 | – | – | d | – | letter missing |
| [+d]errotándol[a] | 8, 2 | 20 | s | a | 02 28 54 88 | 28; 02 by swap |
| ca[p]itán | 9, 13 | 12 | k | p | 17 43 69 | 17 |
| nue[v]e | 10, 2 | 46 | s | v | 23 49 75 83 | 49 |
| en[v]iaron | 11, 5 | 33 | f | v | 23 49 75 83 | 23, 83 |
| fu[e]rza[s] | 12, 3 | 33 | f | e | 06 32 58 92 | 32 |
| fu[e]rza[s] | 12, 7 | 48 | u | s | 20 46 72 80 | 46 |

The one-digit neighbours show that each fault is a plausible slip. They do not verify the repairs, which were chosen
by sense after the Spanish was read. The clear *capitán* on the same sheet supports *ca[p]itán*. *Nue[v]e* is the
only number that fits the literal *nuese*; the count of missing men rests on that one repaired letter, so the English
gives it as “probably nine”.

## How to read the texts

[transcription.txt](transcription.txt) is the whole telegram as typed, one line per typed line, clear words in braces.
[decryption.txt](decryption.txt) gives each transcription line with the table's letter for each group under it,
unedited; [decryption.tsv](decryption.tsv) gives each cipher run, its literal output and a word audit
(`[literal|reading]` for a repaired word). [reading.md](reading.md) is the Spanish: white square brackets enclose what
was sent in cipher, `[x]` replaces the letter a faulty group gives, `[+x]` supplies a letter where the sheet has no
group; spaces, accents and punctuation are editorial. [translation.md](translation.md) is the English, with the
repaired words in brackets.

Counting: each word inside the cipher spans is one cipher word, and each word with a bracket is a hole; the 27 clear
words are not counted. `python3 targets/calles1916/replay.py` checks every letter of the reading against the table
and recomputes the counts.

## Outside accounts

A local chronicle printed in 1993 describes the same encounter: Federico Gurrola Encinas, municipal chronicler,
“Generalidades de Suaqui Grande”, in *Memorias* (Estado de Sonora, 1993), p. 111 (Google Books id ZMgkAQAAIAAJ,
snippet view; the contents page, p. 7, gives the author and the opening page). The snippets read: “… 1916, en vista de
la amenaza constante en que vivían los vecinos, se organizó un grupo defensor que tenía como jefe …”, and of a Yaqui
“… a ratos se escondía y después salía al arroyo para que la tropa lo viera y lo siguiera. Los que componían el grupo
de la defensa presintieron una emboscada, y se lo hicieron saber al capitán Valenzuela. Pero éste hizo caso omiso de
la advertencia y ordenó continuar. La tropa, apegándose a una disciplina militar …”. The visible snippets do not give
the day, the outcome or the number of men, and do not mention a telegram.

The telegram names Captain R. Valenzuela in clear; Suaqui Grande and the Yaquis come only from the cipher groups. The
chronicle gives the same place, the same attackers, a Captain Valenzuela and the same year.

US Spanish-language press of the same month: *La Prensa* (San Antonio), 19 May 1916, p. 5, reports Yaqui activity “en
la región comprendida entre La Colorada y Mátape”, which includes Suaqui Grande
([page](https://www.loc.gov/resource/sn83045395/1916-05-19/ed-1/?sp=5)); *La Prensa*, 29 May 1916, p. 5, reports eight
freighters on the road from Suaqui to Hermosillo killed by a Yaqui party
([page](https://www.loc.gov/resource/sn83045395/1916-05-29/ed-1/?sp=5)). Neither names Captain Valenzuela.

## Remaining gaps

- un[a], a[s]altó, ca[p]itán, en[v]iaron, fu[e]rza[s] (5 words) - blocker: needs-physical-access; every group is legible and the table gives a wrong letter (a slip with no parallel); only the sending office's copy or Calles's own retained copy, not among the scans, could show the groups as sent
- [+d]errotándol[a] - blocker: needs-physical-access; one group missing and one faulty group on the received copy (a slip with no parallel); only another copy of the telegram could supply them
- nue[v]e - blocker: needs-physical-access; the number of missing soldiers rests on one faulty group (a slip with no parallel); another copy of the telegram, or Calles's follow-up report, would fix the number

## Escalation

- [x] siblings - Obregón's telegram to Calles of the same day, 10 May 1916 (5774, UNM item 507, PDF p. 35; it answers Calles's message of 9 May relaying General Estrada's report of a lack of ammunition, not 5771) was tested under ZZZR and does not read (it is in another table, LFVC; transcribed and read in [targets/obregon1916_calles](../obregon1916_calles/NOTES.md), PR #2587); 754 pages of 24 UNM dossiers of the Obregón papers were screened and no other Calles cipher telegram or second copy of this one was found; the UNM catalogue searches for *Suaqui*, *Valenzuela yaquis* and *Calles Agua Prieta 1916* return no further cipher telegram (the descriptions do not index the text of each leaf); the Cyphersolver catalogue lists only 5771 and 5774 between Calles and Obregón in 1914–1920.
- [x] clear-pages - the clear header, the clear passages between the runs and the closing were read for a decipherment of the time: no decipherment of the time is written on the form, and the clear text does not restate the cipher passages.
- [x] known-keys - every four-row table published for this correspondence (BZBK, QJSV, UTLH, ZFLH, JKGM, CEED, RBHD, OHQT, RDTU, COEN, DTOR) and LFVC were applied to the whole telegram: none reads; the exhaustive search covers every table of the family.
- [x] print - the 1918 *Libro Rojo*, Google Books full text, Zenodo, GitHub, DECODE, Cryptiana and Lasry's list, and *La Prensa* (San Antonio) for May 1916 were searched (PRIOR_ART.md); Fabela's *Documentos históricos* XII and Narváez (2019) are not available to us in full.
- [x] key-rebuild - exhaustive search of all 456,976 row starts, with a held-out half, shuffle and planted controls, and a second language model (The key).
- [x] retry - each faulty group and the missing letter were checked on enlargements of the scan; the digits are as transcribed, so no repair can be replaced by a better reading of the sheet; each faulty group has a one-digit neighbour that gives the letter the sense takes.

## Transcription doubts

- 42 (line 9, group 14) - read: 42; checked: image, decode; overtyped on the sheet but legible as 42; it gives the second o of *momento*.
- every 2 (all lines) - read: 2; checked: image, decode; the typewriter's 2 prints faintly throughout but each is legible, and every group containing it gives a letter that fits its word or is listed under The repairs.
- 12, 22, 20, 12, 46, 33, 33, 48 (the faulty groups, The repairs) - read: as typed; checked: image, decode; the digits are clear on the enlarged scan, so the faults are on the sheet and are marked in the reading, not corrected in the transcription.
- none other: a second, blind reading of the first two body lines (38 groups) by another AI model agreed in every group.

## Prior-art search

Cyphersolver pull requests and issues in all states, DECODE, Cryptiana, Lasry's list, Zenodo, GitHub, Google Books,
the *Libro Rojo* and Chronicling America were searched; no earlier reading of this telegram was found. PR #1861 (this
contributor) holds the frozen fit that chose ZZZR from this telegram but no reading of it. Fabela's *Documentos
históricos* XII and Narváez's *Criptografía diplomática, política y militar en México, 1813–1926* (2019) have not been
checked in full; a plaintext of this telegram there would change the priority of the reading. [Searches and
results](PRIOR_ART.md).

## Sources and rights

The original is in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca
(FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the
digital surrogates under CC BY-NC-ND 4.0. The scan is linked, not copied; no reproduction was ordered and no other
conditions were agreed. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Reproduce

```sh
python3 targets/calles1916/replay.py                 # every letter of the reading against the table; the counts
python3 docs/_replay.py calles1916 --check
python3 docs/_validate.py calles1916
python3 targets/calles1916/fit.py                    # the key search and controls (NumPy; about 2 minutes)
python3 targets/calles1916/known_tables.py           # the published tables on 5771 (after fit.py)
python3 targets/calles1916/faults.py                 # the repair table
```

`fit.py` fetches the *Libro Rojo* text from the Internet Archive and checks its SHA-256 against
[sources.tsv](sources.tsv). [SHA256SUMS](SHA256SUMS) lists the hashes of the transcription, key, decryption and
reading; `replay.py` checks them with carriage returns removed, so a Windows checkout still verifies.

## Credit and AI disclosure

Reading, translation and transcription by Craig Vander Galien, made with AI tools under his direction. Anthropic's
Claude (Fable 5.2 and Opus 5.5) checked the digits on the scan, ran the key search and controls, made the reading and
translation and prepared this folder; OpenAI Codex made the earlier fits of this telegram (including the frozen fit in
PR #1861) and reviewed the reading and the controls. No person outside this workflow has checked the reading; the
maintainers' review is pending. Responsibility for the reading rests with Craig Vander Galien.

Four-row table family: Prabal Gupta (1915 telegrams) and impossiblebearclaw (PRs #1845, #1857). Facsimile: FAPECFT
via the University of New Mexico. Newspapers: Library of Congress, Chronicling America. Chronicle: Federico Gurrola
Encinas, via Google Books.

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review p. 8 of the same PDF was compared with the transcription, not blind: all 131 groups agree.)

Performed an independent blind verification directly from UNM FAPECFT item `507` PDF (SHA-256 `e8a5baee79318c9c0b8c084ffaa5e9fb922c784bdbc58e8f6e25163dd76772f6`, exact match to `sources.tsv`). PDF p. 8 (fol. 8) was rendered at 300 dpi (with a tight crop of the typed body and neighbor context pages 7 and 9 at 150 dpi), and a complete blind transcription was frozen before opening any repository transcription, key, or reading files. All existing contributor files (`transcription.txt`, `key.tsv`, `decryption.*`, `reading.md`, `translation.md`, `faults.*`, `fit.*`, `known_tables.*`, `replay.*`, `SHA256SUMS`, `sources.tsv`, `validation.tsv`) were left untouched.

- **Cipher transcription (`131/131` exact match):** Every single two-digit group across all four cipher runs (`R1 = 40`, `R2 = 27`, `R3 = 30`, `R4 = 34`; `49` distinct types) matched `transcription.txt` verbatim with `0` discrepancies. Every typed fault (`12, 22, 20, 12, 46, 33, 33, 48`) and the overtyped `42` on line 9 group 14 are visually confirmed on the scan as genuine features of the received copy, not transcription errors. Minor spacing note in the clear text: the sheet prints `VD.PARA` without a space (`transcription.txt` prints `VD. PARA`); clear typos `SUPERIO`, `PARATICIPANDOLE`, and `CSLLES` match the scan.
- **Neighboring folios check:** Confirmed fol. 7 (PDF p. 7, clear telegram no. 91 from Guadalajara concerning payroll) is unrelated, and fol. 9 (PDF p. 9, telegram no. 10 from Durango, 10 May 1916) is a separate cipher telegram by a different sender.
- **Key table check:** Verified programmatically that every entry of `key.tsv` (`01..99`, `00 = ?`) strictly follows the cyclic four-row `ZZZR` rule (`01–26 = Z..Y`, `27–52 = Z..Y`, `53–78 = Z..Y`, `79–99 = R..L`; `0` mismatches).
- **Replay & fault-table re-runs (`python -B`):**
  - `targets/calles1916/replay.py`: exit `0` — `5771, table ZZZR: 4 cipher runs, 131 groups; 18 of 25 cipher words read, 7 holes (72.0%); 8 faulty groups and 1 supplied letter marked in the reading`.
  - `docs/_replay.py calles1916`: exit `0` — `25` words: `18` exact (`72.0%`), `7` marked, `0` unmarked; `131` units: `123` exact (`93.9%`), `8` marked, `0` unmarked; `result: reproduces (every difference marked)`.
  - `targets/calles1916/faults.py`: exit `0` — confirmed all 8 faulty groups and their one-digit (and one swap) neighbours plus supplied `d` in `[+d]errotándol[a]` (`faults.json` restored after running).
  - Note: `fit.py` / `known_tables.py` (which fetch the *Libro Rojo* corpus and run the exhaustive NumPy search) were not re-run during this verification.
- **Verdict:** **Independently verified** on facsimile, transcription (`131/131`), `ZZZR` key formula, mechanical replay (`18/25 = 0.72`, `123/131` exact units), and repair-fault audit. The repository's own `docs/_validate.py` verdict remains `underdetermined` for a single 131-group telegram under an unconstrained homophonic null.
