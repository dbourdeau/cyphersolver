# WORKLOG: catalogue 11646, targets/seggerde1540 (addendum of 26 Dec 2026)

One line per step, failures included. Work by Nithin Nagarajan with Claude (Claude Code, model claude-opus-5-5).
Credit for what this builds on: Brice Dudout (key, transcription, reading, #3057), the escalation passes and the blind
copy of 24-25 Dec 2026 (draft PR #3826). Times are UTC, from the claim issue and file times where they exist.

## 2026-12-26

- Read the brief (solve/11646), NOTES.md and the folder on main; checked open claims and pull requests by title for
  Seggerde / 11646: none seen.
- 19:20 Claim posted as issue #4300 (Working on: catalogue 11646), after Nithin approved the text.
- 19:21-19:24 Fetched images 1-13 and 35-51 from `digitalisate-he.arcinsys.de`, one at a time with a pause (all HTTP
  200). Kept outside the repository.
- 19:23 Date line (image 50) read on a crop: "Dat[um] Donnerstag nach Margarethe Anno etc 40", not "Montag". One look by
  Claude, not blind.
- 19:23 Copies of images 11 and 41-50 put in a separate folder for a blind copyist; blind agent started (no repository,
  no readings, no web).
- 19:25 R19 and R11 looked at by Claude on crops, with the decode known: R19 first sign taken for b, R11 sign 4 for r.
  Both looks were wrong or unsafe: the R11 crop stopped at x = 2000 of a 2171 px image and cut off the g's tail (see
  19:53); R19 is left to the blind copies.
- 19:26-19:27 May letter image 35 (f. 18r) and image 37 (f. 19r) looked at; two cipher lines on f. 18r after "sein+",
  a margin note beside them, and a short group on f. 19r l. 1.
- 19:30 Copies of images 7-11 put in a folder for a second agent (April passages 9-24); agent started with the order:
  transcribe, freeze, decode, then read f. 3.
- Web search for a print (Seggerde, Stechau, 1540; Münchhausen; "Jost von Münchhausen"): nothing. A third agent
  searched further (section 5 of README.md); www.lwl.org timed out, lehmanns.ch and core.ac.uk refused (403), the
  Niedersächsische Bibliographie timed out.
- A fourth agent read CONTRIBUTING.md, the PR template, issue #2495 and recent merged follow-up PRs, for the form of
  this pull request.
- 19:45:38 April copy frozen (transcription-avril-9-24.tsv, SHA-256 59747d66...05db); then decoded, then f. 3 read:
  letters 550/556 agree (98.9%).
- 19:48:49 Blind July copy frozen (blind_transcription.tsv, SHA-256 45d32e65...7dec); then decoded and a second look
  written.
- 19:52-19:57 Claude collated the blind copy with transcription.txt by script (386/400 signs agree) and looked at the
  disputed places on full-width crops: R11 sign 4 is the g compound (its C-tail lies at the right edge of image 46);
  R12 word 2 has the tall k sign of R14 *knecht* and the m sign of R13 *-tumb*; the w of *wenig* is the ξ sign, not the
  blind copy's k. These looks came after the decode and change no count.
- 19:57 Key sheet rows l-o enlarged: m is a q-loop with a dot, o a q-loop with a crossed descender.
- 19:58 Found the draft pull request #3826 (opened 25 Dec, title not naming the target) that already rewrites this
  folder: May passage, a blind copy of images 35, 46-47, the strict recount, Remaining gaps and Escalation. Not seen
  at claim time because the check was by title only. Decided: no edits to NOTES.md, profile.json, reading.txt or
  translation.md, which #3826 rewrites; corrected reading files drafted earlier deleted; everything goes into this
  addendum folder, and the comparison is written against #3826's collation.
- 19:59 Third agent started on the May lines and the f. 19r group, from crops without the margin note.
- 20:00:14 May copy frozen (may_transcription.tsv, SHA-256 a4e3a61b...53ba); the copyist reports it read words in its
  head while copying line 1. Decode: "dem kaiser nicht so hefftig angelegen als seine aigne sachen"; f. 19r group
  `Cb? 3 Cb Qe En` = buben (first sign doubted).
- Grotefend (Heiligenverzeichnis, M): Margaret 13 July in the nearby dioceses; Thursday after = 15 July 1540.
- Wrote README.md and this log; reran compare_blind.py, april decode.py and compare.py, may decode.py: same results.
