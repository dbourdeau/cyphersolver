# carrillo1869: J. A. G. Cuervo & Col. José de Jesús Carrillo to the Minister of War, 8 Telegrams (June 1869–October 1871, Catalogue #13020)

Status: **read in part, open avenues** (173 of 202 cipher words = 85.6% exact; 29 words have a corrected or supplied letter; 1,082 of 1,097 cipher tokens have a value; 5,000-trial Spanish trigram permutation control: `Z = +9.22`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/9288` (PDF pp. 9–10, 19, 21) and `exp. XI/481.4/10846` (PDF pp. 5, 8–11, 18–19), via Memórica México.
- **Image conditions:** Clean, high-contrast 19th-century telegraph fair copies across all 11 pages; linked by URL and PDF SHA-256 in `sources.tsv`.

## Cipher System & Prior Scholarship
- **System:** Numerical substitution using 27 arbitrary two-digit numbers (`15`–`95`), including Spanish digraphs `45=ll` and `69=rr`, `29=ñ`, and homophones `58=j` and `88=j`. Telegram 2 (19 June 1869) is wholly enciphered; the other 7 telegrams intersperse cipher spans with clear Spanish. Numbers are separated by periods, hyphens, or spaces (`=` occasionally marks word or clause boundaries in Telegrams 6 and 8). Uses standard 19th-century Mexican orthography (`lejislatura`, `estraordinario`, `situasión`, `Días`, `Treviño i Martínez`, `apprehendido`).
- **Prior key publication & unpublished SEDENA decipherments:** Roberto Narváez (*Historia Mexicana* 65/2, 2015, p. 854, `https://doi.org/10.24201/hm.v65i2.3164`) prints Carrillo's numerical key table alongside two other telegrams. Twenty-three of our original 26 recovered values appear in Narváez's table (`29=ñ`, `45=ll`, and `58=j` are not in his table); his table also gives `88=j`, which we adopt in `key.tsv` (27 entries total: 24 in Narváez's table plus 3 extended from these telegrams), so `de trabajos` in Telegram 6 (L60) decodes cleanly without emendation. Narváez also reports delivering decipherments of 16 of the 18 enciphered telegrams of `exp. XI/481.4/9288` to the SEDENA archive on 7 December 2013; that unpublished submission likely includes Telegrams 3, 6, and 8 here, though we have not seen it.
- **Independent collation:** Brice Dudout (`@bdudout`) independently transcribed all 8 telegrams with Claude agents (1,091/1,097 initial token agreement) and flagged 6 sheet-verified transcription points, 3 clear-text notes, and the Narváez (2015) `88=j` entry and 2013 SEDENA submission; all 6 cipher locations and 3 clear-text spots were re-verified directly against the page scans and incorporated here.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 27 plaintext values in `key.tsv` evaluated on the 1,082 mapped tokens (1,091 characters) under `es.json.gz` Spanish character-trigram log-likelihood: real = `-7.9806`, null = `-12.3906 +/- 0.4784` (max `-10.3218`), **`Z = +9.22`**, **`0/5000`** hits (`p < 0.0002`).

## Transcription Doubts, Clear-Text Notes & Clerical Slips
- **Overwritten / open token (`10846 p. 10` line 5, no. 1, L6):** The first digit of `[m]i` has a `4` and a `1` written directly over one another (`19` or `49`). We leave it open as `49` in `transcription.txt` and bracket `[m]i` in `reading.md` (if read as `19`, mapped tokens would be 1,083/1,097).
- **Unmapped single-token slips (15 tokens across 13 types, left unmapped in `key.tsv` and bracketed in `reading.md`):**
  - **L5 (`97`, `8`, `2`):** in `conf[i]n[a]do[s]` (`97` for `27=a`, split `8 2` for `42=s`).
  - **L6 (`91`, `77`, `49`, `25` [2x], `92`, `51`):** `91` for `19=m` (`[m]ilitares`); `77` for `67=l` (`imperia[l]istas`); `49` (overwritten `19`/`49`, open) for `19=m` and `25` for `15=n` in `[m]i ma[n]do uno de mi ma[n]do` (note: line 5 no. 3 is `19`, so `m` in `ma[n]do` is correct in the cipher); `92` for `42=s` and `51` for `71=b` in `[s]etiem[b]re`.
  - **L14 (`25`):** `delic[a]da` (`25` for `27=a` on `9288 p. 9` line 13, no. 8).
  - **L18 (`31`):** `auto[r]ice` (`31` for `35=r`).
  - **L47 (`57`):** `noc[h]e` (`57` for `37=h`).
  - **L61 (`41`):** `s[i]` (`41` for `81=i`).
  - **L66 (`16`):** `[ele]mentos` (`16 71` garble for `21 67 21`, matching Carrillo's own clear phrase *Tengo elementos* later in the same telegram).
- **In-key clerical slips (18 tokens in replay):** `95` for `21`, `61` for `81`, and `21` for `81` (L2); `61` for `81` (L5, L68); `37` for `27`, `71` for `61`, `61` for `67`, `37` for `32` [2x], `67` for `61` (L6); `42` for `43` (L46, L49); omitted `27` in `ab[a]ndonaremos` (L55); `61` for `67` and `81` for `61` in `a[l]gunos soldad[o]s` (L56, where `67` = `l` is correct in the cipher); `28` for `27` in `fug[a]rse` (L57); `42` for `32` in `síg[u]eseles` (L59).
- **Clear-text notes:**
  - **Signatures (`F. Carrillo`):** Telegrams 2, 6, 7, and 8 (`10846` pp. 10, 5; `9288` pp. 19, 21) are signed *F. Carrillo* on the sheets, whereas Narváez and the catalogue identify the sender as Col. José de Jesús Carrillo; we transcribe the sheet signature as *F. Carrillo* and note the discrepancy.
  - **Signature (`G. Cuervo`):** Telegram 4 (`10846 p. 9`) is signed *G. Cuervo* (matching Telegram 5).
  - **`esto` on sheet (Telegram 5, `10846 p. 18`):** The clear text reads *esto* before `noc[h]e` where the sense requires *esta noche*; recorded as `esto [sic: esta]` in `reading.md`.
- **Interlinear insertion:** On `10846_p10` line 9 (L6), a caret `^67-27-` inserts `la` (`67 27`) into `de la ley`.

## Remaining gaps
- 29 words with a telegraphist's slip - blocker: workable; listed under Transcription doubts; a second copy could settle them

## Escalation
- [x] siblings: no other text in this key was found among the project's Mexican folders (review, 28 December 2026).
- [x] clear-pages: the clear words on the same sheets fit the reading; no decipherment seen there.
- [x] known-keys: compared by script with every key.tsv of the project's Mexican folders (review, 28 December 2026).
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [ ] retry: the bracketed words, from the scan.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues, and documented Narváez (2015, p. 854) and his 7 Dec 2013 SEDENA submission in `PRIOR_ART.md`.
- [x] Verified high-resolution renders and zoomed crops of all 11 scan pages from `AHSEDENA XI/481.4/9288` and `XI/481.4/10846`, including all 6 cipher spots and 3 clear-text points from Brice Dudout's collation; URLs and SHA-256 hashes recorded in `sources.tsv`.
- [x] Verified mechanical replay (`_replay.py --check`, 0.0% unmarked diff; 1,064/1,082 mapped tokens exact, 15 open/unmapped) and 5,000-trial Spanish trigram permutation control (`Z = +9.22`, `0/5000`).

## Open avenues
- Compare every bracketed word with the scan again, writing down the sign on the sheet before looking at the key.
- Look for a second copy of the messages (sender's book, Ministry copies) in the same series.
