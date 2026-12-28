# carrillo1869: J. A. G. Cuervo & Col. José de Jesús Carrillo to the Minister of War, 8 Telegrams (June 1869–October 1871, Catalogue #13020)

Status: **read** (1,080 of 1,097 cipher tokens = 98.45% decoded mechanically by a 26-entry 1-to-1 monoalphabetic numerical key; 5,000-trial Spanish trigram permutation control: `Z = +8.52`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/9288` (PDF pp. 9–10, 19, 21) and `exp. XI/481.4/10846` (PDF pp. 5, 8–11, 18–19), via Memórica México.
- **Image conditions:** Clean, high-contrast 19th-century telegraph fair copies across all 11 pages; linked by URL and PDF SHA-256 in `sources.tsv`.

## Cipher System
- **System:** Pure 1-to-1 monoalphabetic numerical substitution using 26 arbitrary two-digit numbers (`15`–`95`), including Spanish digraphs `45=ll` and `69=rr` plus `29=ñ` and `58=j`. Telegram 2 (19 June 1869) is wholly enciphered; the other 7 telegrams intersperse cipher spans with clear Spanish. Numbers are separated by periods, hyphens, or spaces (`=` occasionally marks word or clause boundaries in Telegrams 6 and 8). Uses standard 19th-century Mexican orthography (`lejislatura`, `estraordinario`, `situasión`, `Días`, `Treviño i Martínez`, `apprehendido`).
- **Prior key publication:** Roberto Narváez (*Historia Mexicana* 65/2, 2015, p. 854) prints Carrillo's key table with two other telegrams; these 8 telegrams are not in his article. All 26 key entries were independently recovered and verified directly from the 8 telegrams.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 26 plaintext values in `key.tsv` evaluated on the 1,080 mapped tokens (1,089 characters) under `es.json.gz` Spanish character-trigram log-likelihood: real = `-7.9672`, null = `-12.2571 +/- 0.5038` (max `-10.1396`), **`Z = +8.52`**, **`0/5000`** hits (`p < 0.0002`).

## Transcription Doubts & Clerical Slips
- **Unmapped single-token slips (17 tokens across 14 types, left unmapped in `key.tsv` and bracketed in `reading.md`):**
  - **L5 (`97`, `8`, `2`):** in `conf[i]n[a]do[s]` (`97` for `27=a`, split `8 2` for `42=s`).
  - **L6 (`91` [2x], `77`, `49`, `25` [2x], `92`):** `91` for `19=m` (`[m]ilitares`) and `71=b` (`[s]etiem[b]re`); `77` for `67=l` (`imperia[l]istas`); `49` for `19=m` and `25` for `15=n` in `[m]i [m]a[n]do uno de mi ma[n]do`; `92` for `42=s` (`[s]etiem[b]re`).
  - **L18 (`31`):** `auto[r]ice` (`31` for `35=r`).
  - **L47 (`57`):** `noc[h]e` (`57` for `37=h`).
  - **L56 (`57`):** `so[l]dad[o]s` (`57` for `67=l`).
  - **L57 (`23`):** `fug[a]rse` (`23` for `27=a`).
  - **L60 (`88`):** `traba[j]os` (`88` for `58=j`).
  - **L61 (`41`):** `s[i]` (`41` for `81=i`).
  - **L66 (`16`):** `[ele]mentos` (`16 71` garble for `21 67 21`, matching Carrillo's own clear phrase *Tengo elementos* later in the same telegram).
- **In-key clerical slips:** `95` for `21` and `61` for `81` and `21` for `81` (L2); `61` for `81` (L5, L68); `37` for `27`, `17` for `19`, `71` for `61`, `61` for `67`, `37` for `32` [2x], `67` for `61` (L6); `42` for `43` (L46, L49); omitted `27` in `ab[a]ndonaremos` (L55); `61` for `67` and `81` for `61` (L56); `42` for `32` in `síg[u]eseles` (L59).
- **Interlinear insertion:** On `10846_p10` line 9 (L6), a caret `^67-27-` inserts `la` (`67 27`) into `de la ley`.

## Remaining Gaps
- None in the message sense; all 71 cipher spans across all 8 telegrams are read in full.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, open/closed PRs, and issues (no prior write-up).
- [x] Verified high-resolution renders and tight body crops of all 11 scan pages from `AHSEDENA XI/481.4/9288` and `XI/481.4/10846` and recorded URLs and SHA-256 hashes in `sources.tsv`.
- [x] Verified mechanical replay (`_replay.py --check`, 0.0% unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +8.52`, `0/5000`).
