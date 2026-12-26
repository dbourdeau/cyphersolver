# WORKLOG: targets/haga1623_1628 (further/haga1623-1628, gap 2)

One line per step, failures included. Work by Nithin Nagarajan with Claude (Claude Code, model claude-opus-5-5).
Credit for what this builds on: the transcriptions and readings of Brice Dudout's sessions and minimumnz (NOTES.md).
Times are UTC, from the claim issue and file times.

## 2026-12-26

- Read join.txt (refreshed 2026-12-26) and the brief further/haga1623-1628. Checked open claims and the target folders
  changed by open pull requests (not only titles): nothing on haga1623_1628. www.nationaalarchief.nl and
  service.archief.nl answered (HTTP 200 and 301), unlike in the review sessions of 9-11 Dec.
- 20:13 Claim posted as issue #4308 (Working on: haga1623-1628, the 13 probable tokens).
- `recount.py`: catalogue 2,542/2,573, 13 probable. Listed them: grotelick, thyen, secundus (4522); sexcentesimo (4522
  Latin); trans- (4523 unit A); bodem (4524); wel ken, nie{t} and the code (2?) (4543); Cahi-, gelycx (4544); sub-
  (4545); in (4546). Six are copyists' forms or a division (holes by rule whatever the scan shows); seven are sign doubts.
- The viewer page of each inventory lists every scan with a direct JPEG link (service.archief.nl/api/file/v1/default/
  <id>); 20:20-20:21 fetched the ten scans needed, one at a time with a 2 s pause (all 5000 px wide). Not in the
  repository.
- 20:22 Two task files written: each line as transcribed with the doubtful word replaced by [MASK]; reader A got 4522,
  4522 Latin, 4523 unit A, 4524 and their scans; reader B 4543, 4544, 4545, 4546 and theirs; both got
  ../haga1620/KEY_ALPHABET.md and nothing else (no reading, no NOTES, no web).
- 20:27:49 Reader A froze its answers (SHA-256 5562dbb1...194f). groetilic, secundes, seicentesimo, trant and bodem
  read with high confidence; thyen's first sign under a blot, not settled.
- 20:31:48 Reader B froze its answers (SHA-256 7065791a...c985). welken, nien, gelycx high; Cahi- ending, sub-, in and
  the (2?) not settled. Reader B wrote the first four signs of Cahi- as "c h a i".
- Claude looked at the crops of gelycx, Cahi- and bodem: the last sign of gelycx is the two-lobed B (x), not the 6
  (q); Cahi- shows 8 φ 9 ɛ = c a h i, as the existing transcription (reader B's order was a slip), with the last
  sign blotted at the gutter; the m of bodem is the 4-shape, retraced, as the m of *met* after it.
- Edited: 4524_reading.txt (bodem sure), 4544_reading.txt (gelycx sure), 4544_transcription.txt (gelyc[q|x] -> gelycx,
  with a dated comment). `recount.py`: catalogue 2,544/2,573, 11 probable; all blocks 3,183/3,222.
- profile.json: counts, holes of 4524 and 4544, the probable gap (blocker needs-physical-access for the five places the
  scans do not settle), a solution step, a credit. A first run of `_check_profile.py` failed: "blind second reading"
  is not an allowed technique; changed to "manual reconstruction"; then valid. `_check_terms.py`: 0 hits.
- NOTES.md: dated section, Remaining gaps, Transcription doubts, Escalation (retry), the Documents table and the count
  line brought to the new figures. The site page (docs/haga1623-1628.html) was not edited (docs/ is generated); its
  counts need the maintainers' update.
