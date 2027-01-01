# Catalogue 12220 · 14th Army order of 23 December 1920, keyword МОСКВА

Status: in progress. Read in part, 287 of 403 words (71.2%); under the 80% needed for a write-up while gaps can still be worked. Key recovered by Tarruck Wheeler (issue #3606, PR #4003); full witness collation (Part 4 + Parts 5–7), marked Russian reading (`reading_2026-12-26.md`), English translation (`translation.md`), key replay (`replay.py`, `replay.json`, `replay.tsv`, `0.0%` unmarked), and 5,000-trial controls (`control.py`) completed on 26 December 2026 (`agp1p7`). On 30 December 2026 Tarruck Wheeler sent the station 11 pencil reception of Part 4 (664/1 pp. 127-136), which makes eight more words exact. Key replay reproduces **287 of 403 words exact (71.2%)** and **2,500 of 2,711 letter-units exact (92.2%)**, with 109 marked words, 7 unread words across 4 sized holes, 0 open codes, and 0 unmarked differences.

## The documents

The Polish typed copies of the traffic of 5LCH and 5ZU to 7CO, CAW-WBH I.301.8.664, part 2, PDF pp. 38-45 (Lwów
no. 1651, 23 December, 16.05 to 19.30), 14 segments and 691 group positions in `transcription.tsv`. PR #4003 (25 Dec 2026) put
back three typed rows (42 positions) and corrected 14 digits; `corrections.tsv` gives old group, new group, page and basis.
`pencil_receptions.tsv` has the handwritten receptions of 664/2 pp. 2-7 and 16-20, group by group. S6 repeats groups of
S1 to S3 and adds no text. `pencil_receptions_664_1.tsv` (30 Dec 2026) has the reception of station 11, 664/1 pp. 127-136,
sheets 686/I to 686/X headed "4 czast", signed off on 23 December at 14.45: 347 entries, Part 4 again. Lined up with the 341
groups of `P4a`-`P4e` by script, 198 are the same figure for figure.

`alignment.tsv` (909 groups across 15 non-duplicated segments in order of the text) collates `transcription.tsv` and
`pencil_receptions.tsv` (and, for eight groups, `pencil_receptions_664_1.tsv`) verbatim without inventing any digits: Part 4 (`P4a`–`P4e`, pencil pp. 2–5, with `P4d_S5` collated
against typed `S5` p. 41) followed by Parts 5–7 (`S1`–`S4`, `S7`–`S8`, `S13`, `S14` collated with `S9`, `S10`, and `S15`
collated with `S11`).

## Key

Subtract the additive given for each group in `transcription.tsv` / `alignment.tsv` (whole six-figure numbers, modulo 1,000,000); the
remainder is three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped,
then the unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the
keyword; the columns are numbered in turn from the left downwards and from the right upwards (first column down, last
column up, second down, next to last up ...). The rule is the Polish cipher bureau's typed sheet, CAW-WBH
I.301.8.631, part 1, PDF p. 80; the same rule gives the bureau's own Kursk table (01 к, 02 а, 03 д, 04 и, 05 о ...).
`python decode.py` writes `decryption.txt`, the unedited output of the key.

End-of-segment padding:
- A final group ending in `3333` holds one letter, with only its first two figures enciphered (no borrow from the `3333`
  padding: e.g. `273333` with `237821` gives `27 - 23 = 04 = у`, ending `телеграфу`; `323333` with `237821` gives `09 = а`,
  ending `фронта`; `213333` with `128732` gives `09 = а`, ending `года`; `163333` with `128732` gives `04 = у`, ending `ковсу`;
  `153333` with `128732` gives `03 = и`, ending `донести`; `263333` with `237821` gives `03 = и`, ending `Цепинскии`).
- A final group ending in `33` holds two letters, with only its first four figures enciphered (`239733` with `128732` gives
  `11 10 = го`, ending `кавалериискаго` in `P4d_S5`; `139033` with `128732` gives `01 03 = ми`, ending `казначеиствами` in `S7`).

Additives 128732 and 237821 in turn, restarting with 128732 at each copy and after each toczka (two segments start
with 237821); where a copy lost a group the turn is repeated (`transcription.tsv`, note "turn repeated"). 128732 is on
the bureau's sheet 631/1 p. 80; 237821 and the keyword МОСКВА were found by Tarruck Wheeler by search (issue #3606,
24 Dec 2026).

## Controls

1. **Keyword control (review, 24 Dec 2026)**: every Russian word form of 4 to 12 letters found in the repository's
   Russian texts (26,834 forms) tried as the keyword with the same additives, scored with a 4-gram model built from the
   same texts: `МОСКВА` ranks 1st (-11.022 vs mean -14.423, sd 0.204; runner-up `московского` -12.136); the bureau's
   other keywords (КУРСК, КУЗНЕЦ, ЗВЕЗДА, ЖУРНАЛ) stay at the mean.
2. **5,000-trial Monte Carlo controls (`control.py`, 26 Dec 2026, seed 20261226)**:
   - *Shuffled-key control*: 5,000 random permutations of the 29-letter table on the 2,599 valid adjacent pairs of
     `alignment.tsv`, scored with Russian unigram frequencies (Lyashevskaya & Sharov, 2009) combined with a hand-set
     list of common Russian bigrams (`TOP_BI`): observed `-2.9278` vs null mean `-3.9100`,
     sd `0.1546`, max `-3.4161`, **`z = 6.35`**, `0/5000` beats (`p < 0.0002`).
   - *Random-additive control*: 5,000 random 6-digit additive pairs on the 886 full six-figure groups of `alignment.tsv`:
     observed `97.42%` in-range `01–29` pairs vs null mean `29.38%`, sd `13.46%`, max `83.33%`, **`z = 5.06`**,
     `0/5000` beats (`p < 0.0002`).

## Reading and structure

An order of the 14th Army (23 December 1920) over the names of Yakir (for the commander), Zorin (RVS), Terpilovsky
(chief of staff), Adamovich (commissar), Vasilyev (head of administrative directorate), and Tsepinsky (commissar).
In continuous order of its lettered/numbered clauses:
- end of `а)` -> `б)` UPVOSO and army motor units (`P4a`) -> `в)` Air Fleet staff, units, bases, trains (`P4a`–`P4c`) ->
  `[г])` Armoured department, armoured trains and detachments (`P4c`–`P4d_S5`) -> `д)` Inspectorates of infantry, cavalry,
  and artillery, with cavalry inspectorate sent to the 1st Cavalry Corps (`P4d_S5`–`P4e`, `S1`) -> `е)` Chief Engineer
  (`S1`) -> `ж)` Army supply apparatus, depots, workshops, technical trains, and Finance Directorate (`S1`–`S2`) ->
  `з)` (enciphered `три скоба`, i.e. `3)`, from Cyrillic `з)` misread as digit `3`) Sanitary department and liaison cell
  with KOVSU (`S3`–`S4`) -> `и)` Veterinary department (`S4`–`S7`) -> `к)` Army treasury (`S7`) -> `6)` Reaffirmation
  that freed personnel and equipment go to field divisions and brigades (`S8`, `S13`) -> `7)` Report execution of points
  3 and 5 (`S14`) -> `8)` Put order into effect by telegraph (`S10`) -> Signatures (`S15`).

Tarruck Wheeler's original passages (`contributor_passages.md`) and marked reading (`reading.txt`, 198/287 whole words
on Parts 5–7 including S5) are preserved unchanged. The 26 December 2026 edition (`reading_2026-12-26.md`,
`translation.md`, `alignment.tsv`, `replay.py`) verifies cleanly under `docs/_replay.py moskva1920 --check`:
- **All 15 segments (Part 4 + Parts 5–7, 403 words)**: **287 / 403 words exact (71.2%)**, 109 marked, **7 unread**, **0 open codes**, **0 unmarked (0.0%)** (`2,500 / 2,711` letter-units exact = **92.2%**, 183 marked, 28 unread, 0 open codes); strict token tally in `replay.py`: **285 / 403 whole (70.7%)**, 111 marked, 7 unread. Before the station 11 copy it was 279 / 403 (69.2%).
- **The eight words from station 11** (`source` = `pencil 664/1` in `alignment.tsv`): P4a/18 329323 for 229323 (запятая), P4a/24 329733 for 329723 (управлениями), P4c/13 250942 for 250952 (полном), P4c/15 329441 for 329541 (составе), P4c/28 329332 for 329322 (г, the letter of the clause), P4d_S5/19 340049 for 340609 (начбронечасти), P4d_S5/28 270041 for 210041 (инспекции), P4d_S5/76 410451 for 410541 (резерв). The whole group is taken from one copy each time.
- **Not counted**: six more words (поезда, передаются, югзап, состоящую, в, комкорп) come out only when single figures are taken from one copy and the rest of the group from the other (P4c/6, P4c/9, P4c/25, P4c/74, P4d_S5/74, P4d_S5/104). No copy has those groups, so the letters stay marked.
- **Counts of 26 December 2026, before the station 11 copy. Like-for-like comparison on Parts 5–7 (without S5)**: `reading.txt` (excluding S5's 20 words: 11 whole, 6 marked, 3 unread) had **187 / 267 whole (70.0%)**, 51 marked, 29 unread; `reading_2026-12-26.md` (`S1`–`S4`, `S7`–`S8`, `S13`, `S14`, `S10`, `S15`) has **200 / 264 whole (75.8%)**, 57 marked, 7 unread. Including S5's 20-word overlap (`12 / 20` whole, 8 marked, 0 unread inside `P4d_S5`), Parts 5–7 + S5 moves from **198 / 287 (69.0%, 32 unread)** to **212 / 284 (74.6%, 7 unread)**.
- **Genuinely new Part 4 (outside S5)**: **65 / 119 whole (54.6%)**, 54 marked, 0 unread (plus 12 / 20 whole from the S5 overlap inside `P4d_S5`, making 77 / 139 whole in `P4a`–`P4e` total).
- **Sized unread holes (7 estimated words across 4 stretches)**:
  - `S1` `[… 3]`: `поиюначинжю·зчапа` (17 cipher letters, ≈ 3 words; extent unknown; replaces 4 `…` in `reading.txt`, while the earlier 1 `…` is now read as `е с[к]оба`).
  - `S7` `[… 1]`: `???еволо` (8 cipher letters, ≈ 1 word, e.g. *полевого*).
  - `S8` `[… 1]`: `иреор` (5 cipher letters at the truncated end of S8, ≈ 1 word; extent unknown).
  - `S13` `[… 2]`: `ставасм` (7 cipher letters at the truncated start of S13, ≈ 2 words, matching `… …` in `reading.txt`; extent unknown).

## Remaining gaps

- 4 unread stretches (7 estimated words; extent unknown on `S1`, `S8`, `S13`) and bracketed letters - blocker: workable; all known copies are now transcribed. Many slips of Part 4 stand in both copies (239149 in расформировать, 247138 and 229641), so they may have been in the broadcast.

## Escalation

- [x] siblings - pencil receptions of 664/2 (including Part 4) and of 664/1 pp. 127-136 (Part 4 again, station 11) collated into `alignment.tsv`.
- [x] clear-pages - no gloss.
- [x] known-keys - Kawalerja and Kursk tables fail.
- [ ] print - not searched.
- [x] key-rebuild - additive and lexicon search; review control + 5,000-trial Monte Carlo controls.
- [x] retry - full collation, Part 4 reading, English translation, and key replay completed (26 Dec 2026).

## Credit

Tarruck Wheeler (`tarruckwheeler`, issue #3606, PR #4003, CC BY 4.0 for the transcription, reading and translation): keyword, transcription and initial reading, with Claude (Anthropic); 30 Dec 2026: the station 11 copy of Part 4 and the eight words it settles. Feng-Yi (Hamilton) Wang (`agp1p7`, 26 Dec 2026, with Gemini): witness collation including Part 4, marked Russian reading (`reading_2026-12-26.md`), English translation (`translation.md`), key replay (`replay.py`), and 5,000-trial controls (`control.py`). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the scans (not licensed with this folder).

## Transcription doubts

- 329323 (664/1 p. 127, group 18), fifth figure written over - read: 2; checked: decode; gives а in запятая. The review did not see the scan (the archive's server did not answer on 30 Dec 2026).
- 299241 (664/1 p. 131, group 17), second figure may be a 3 - read: 9; checked: decode; the group is not used in the reading.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Stations 5LCH and 5ZU to Station 7CO, 23 December 1920](https://www.ww1ciphers.com/m/4234) (his count: 656 of 691 (deciphered)). 70% of his words stand without brackets; our key on our transcription gives 29% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (read in part).
