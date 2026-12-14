# Glückstadt letter, both faces, dated 14 February 1644 (contribution of 14 Dec 2026)

Contributed by `<credit line to be set by the submitter>`, working with AI models (named under "Method"). This
folder is the contributor's own record, kept as submitted; nothing in the earlier files of `targets/pentz1636/`
is changed. Tags: [sourced] [measured] [derived] [unverified].

**Document.** Christian Pentz, governor of Glückstadt, to Christian IV, [Glückstadt], 14/[24] February [1644].
Rigsarkivet, Tyske Kancelli, Indenrigske Afdeling, SHLK A IV 89, Arkivalieronline unit 274999:
[image 2, recto](https://api.rigsarkivet.dk/ao/v1/images/52788770) (right side),
[image 3, verso](https://api.rigsarkivet.dk/ao/v1/images/52788771) (left side), address on
[image 4](https://api.rigsarkivet.dk/ao/v1/images/52788772). It is the letter filed here as "Glückstadt c.1629-30"
(`glueckstadt_c1630_img2`, recto only) with its verso, and lead / catalogue entry 2565. Brackets in the date are
editorial: the day and month are written (in clear, at the foot of the verso), the year is inferred and the lower
number of the double date is cut off.

## What the letter says

Pentz has written four letters to the king and received one answer. Only three thousand (probably Reichstaler; the
cipher gives no unit) have come from Hamburg. He asks for an admiral, timber from Norway, provisions, gunners
(*Conestables*) and fireworkers, and a sum to repair the fortress. The bearer knows more; otherwise things are in
confusion. Kai von Ahlefeldt wants to be general [break conjectural]; the king must send an order. Pentz asks for a
letter in the king's own hand to govern himself by. "Berg" (or "Bera") is growing much stronger. The major-general
has given good assistance so far; two Romance words before *di Vos[tra] Mai[es]tà* remain unresolved; "he is a
soldier and understands". He commends the bearer and signs off in a mixture of Italian and Spanish (*rest divoto criado
fin a la morte*), with the date and a name, *Liander* [?], in clear. Written in the first winter of the war with Sweden
(1643-45), when Glückstadt was short of men, money and orders; the 23 February 1644 memorial of the same file
repeats the requests (see `DATE.md`).

## Files

| file | what |
|---|---|
| `transcription/glueckstadt_1644-02-14.txt` | both faces, line by line, adopted figure first, alternatives kept, lost digits as `?`, struck groups, clear writing, secondary marks |
| `transcription/signs.tsv` | every sign (566) with its box on the image (pixel coordinates on 52788770 / 52788771), figure, alternatives, T1 letter, basis and the reviewer's note |
| `key.tsv` | the key as identified: tables T1-T3 of the chancery sheets 150 and 149 (`sheet149`, `sheet150`, the combined 1644 system, gloss counts). This letter uses **T1 only** (`used_here`) |
| `decryption/glueckstadt_1644-02-14.txt` | the unedited output of T1 on the adopted figures, line by line under the transcription |
| `reading/glueckstadt_1644-02-14.md` | the reading in sentences, holes marked in this target's convention, the normalised text, word classes and counts |
| `translation/glueckstadt_1644-02-14.md` | English translation with the same holes |
| `DATE.md` | the date evidence, with links to each archive image |
| `DOUBTS.md` | every doubtful sign in the README Conventions format (101 signs plus the two show-through marks) |
| `second_reader/` | the blind transcription and decode of Gemini 4 Neon (see "Blind review") |

Paths such as `transcription/high_review.psv` in the notes of `signs.tsv` and `DOUBTS.md` refer to the
contributor's reproduction package (below), not to this folder.

## The key

T1 is table 1 of key v1 (b106) and key v3 (Dudout) unchanged, and row 1 of the chancery sheet 150 found by Malcolm
McBratney (`../keysheet_260610_150/`): a-i = 37 down to 29, k-z = 14 up to 28 (24 values, i = j, u = v), all 24
values identical to `../key.tsv` [measured]. Every two-digit figure in the lines falls in T1's range, 14 to 37
(22 of its 24 values occur; 20 = q and 27 = y do not). No index figure stands in the lines; the sloping mark in the margin before R01.01 is read 67 or
69, or no figure at all, by the edition and 64 (the T1 index of key v3) by the blind review, and is left outside the
text. The ten three-digit groups (R02 and R04-R05) have no T1 value: sheet 150 calls every value above 247 null,
sheet 149 every value above 178, and neither rule is shown to hold for the alphabet Pentz says he used (see
`DATE.md`). They are counted as open codes, not as nulls. Nothing in this contribution changes or extends the key.

Under T1 the frozen first pass (before any key was applied) scores 5.45 bits per character on the recto and 4.90 on
the verso against German models; none of 10,000 random letter permutations, seed 2565, comes near (best 8.04 and
8.10) [measured; contributor's package].

## Method

- **First pass.** GPT-6.3 Astra (an AI agent) transcribed both faces from the archive's images, with only the
  challenge, the file list and the headings of this NOTES.md seen, and no earlier numeric transcription. The raw files
  were frozen by SHA-256 (recto `3f64c8fd…`, verso `f919c3bd…`) before the key sheet was opened. No external timestamp
  and no entry in the freeze registry (#1023): the order rests on the contributor's record. [unverified]
- **Review.** The same agent then compared its reading with b157/b193, Dudout and Prizmic, matched the two faces by
  a projective fit of the show-through (to tell ink from bleed-through), ran shape tests on disputed digits and
  reviewed each doubtful sign. Every change after the key is logged with its reason (`DOUBTS.md`; 42 letters differ
  from the frozen first choices). The agent also found the dated letters that fix the date (`DATE.md`).
- **Edition.** A reproducible edition (PDF, offline HTML viewer, Markdown and a reproduction package that rebuilds
  all three byte for byte). The agent worked largely unattended over 13-14 Dec 2026, about 12 hours by the operator's
  record. A person set the task and read the results; no person transcribed a figure or checked one against the image.
- **Blind review.** Gemini 4 Neon (a second model, from another developer) transcribed both faces from the images
  before opening any of the edition's files, decoded them with row 1 of sheet 150, then checked the edition against
  the images, the dated letters and the package. Its first choices agree with the edition on 1,020 of 1,062 digits
  (96.0%). Verdict: the reading and the date hold, with corrections. Its transcription and decode are in
  `second_reader/` as written (one reader, not frozen: a notice, not a held-out test).
- **Corrections.** Claude Opus 5.5 applied every correction the review required and rebuilt the edition (second
  edition, 14 Dec 2026); it did not reread the manuscript. The main changes: the opening register is 228 270 730 ·
  260 280 (not 220 220 730 · 260 220); the Romance conjecture *E[x]speta comm[a]ndo* ("he awaits the command") left the
  reading and is now only a conjecture in the notes; the cross and point under V15.13-14 are mirrored show-through of
  R19.01; R11.09, R15.08 and R21.13 rest on context, V17.06 has a lost first digit, and V20.01, R20.08 and R22.05
  carry a 2x alternative; two Kurrent slips are corrected, in the clear words of the verso (*guter assistentz biß
  dahero ge- / than,*) and in the quotation from the letter of 15 February (*mehr nicht als 3000. Rthlr.*). The files here are the second edition.

## Coverage

**Words of this reading** (`reading/glueckstadt_1644-02-14.md`; cipher words only, clear writing excluded, each large
group one word) [measured]:

| | cipher words | strict: key gives every letter, no alternative figure (S) | no mark in the reading (S + D) | with a proposed reading, supplied letters included (S + D + E) |
|---|---|---|---|---|
| recto | 69 | 26 (37.7%) | 46 (66.7%) | 57 (82.6%) |
| verso | 54 | 30 (55.6%) | 42 (77.8%) | 51 (94.4%) |
| both | 123 | 56 (45.5%) | 88 (71.5%) | 108 (87.8%) |

The strict column follows the README read bar as the integration check of PR #522 applied it (a supplied, corrected
or completed letter, a doubtful figure, a doubtful or unresolved word and a large group are all holes). The 15 words
without a proposed reading are the 10 large groups, *mher* [?], *Berg* / *Bera*, the letter after the large groups at
R02.14 (s or t) and the two Romance words.

**The 119 earlier units** (b193's unit list, 68 recto + 51 verso, the denominator of the figures of record):

| | direct | expanded | repaired / context | open | large group | strict direct (no recorded alternative) | readable (direct + expanded + repaired) |
|---|---|---|---|---|---|---|---|
| recto | 41 | 6 | 10 | 1 | 10 | 25 / 68 = 36.8% | 57 / 68 = 83.8% |
| verso | 34 | 7 | 5 | 5 | 0 | 20 / 51 = 39.2% | 46 / 51 = 90.2% |
| both | 75 | 13 | 15 | 6 | 10 | 45 / 119 = 37.8% | 103 / 119 = 86.6% |

For comparison, the figures of record: recto first pass 25/68 = 36.76%, strict 23/68 = 33.82% (b157); b193 recto
27/68 = 39.71%, verso 19/51 = 37.25%. The edition's strict count is harsher than the integration check (any recorded
alternative anywhere in a unit removes it), which is why it stays near the earlier strict figures while the readable
share more than doubles. The blind review counted 44 strict; it also removed R42 *und* without naming a position.

**Class proposed: read in part.** Under the read bar the letter is not read (71.5% of its cipher words carry no mark,
below 95%), and under 80% it does not reach the "open avenues" tier. It builds coherent sentences on both faces,
with holes in a few. Characters: 531 letter positions, 525 read with T1, 6 with a lost digit (completed by context
and marked), 10 large groups.

## What is open

- The ten large groups (228 270 730 · 260 280 · 260 232 280 767 182): padding or a lost code list; R02.01 may be 220
  or 248. Blocker: open-codes.
- The two Romance words before *di Vos[tra] Mai[es]tà* (*ezspeta commendo* as written); "he awaits the command" is a
  conjecture only. Blocker: workable.
- The unit of the three thousand; *Berg* or *Bera* (V10.03, 31 or 37) and what it names; *mher*. Blocker: workable.
- The year (inferred, see `DATE.md`) and the cut-off lower number of the double date; *Liander* [?]. Blocker:
  needs-physical-access for the Royal Library transfer records (F 96, F 98) that might tie the leaf to a year.
- No person has checked the figures against the image; a human sign check (README Conventions, 19 Nov 2026) is
  wanted. Blocker: not-attempted.

## Images and their conditions

All work used the archive's public Arkivalieronline images. The archive's instructions distinguish individual images
from larger downloads, which need its permission. During the research the agent retrieved a larger set of publicly
accessible images by script for comparison before it read that page; it stopped further downloads when it did, and the
reproduction scripts fetch nothing. No archive image, crop or plate is in this pull request: every image is linked
by its Rigsarkivet id. Printed sources are linked to their public scans.

## Reproduction package

The edition (`Pentz.pdf`, 39 pages; `Pentz.html`, offline viewer; `Pentz-reading.md`) and its reproduction package
(`Pentz-research.zip`, 241 files, 14 MB; Python 3.12, numpy, opencv, reportlab) are not committed, because the
package and the PDF contain study crops of the manuscript. `reproduce.py --full` rebuilds all three editions byte for
byte from the package and checks them against its manifests (SHA-256 of the second edition's zip:
`600351a7…098e`). The submitter can share it with the maintainers.

## Credits

- Malcolm McBratney (with Claude): the key from the Vienna letter (key v1), the Glückstadt letter brought in and first
  read (b157), the second reading of both faces (b193), the hooked-1 correction (PR #558), the chancery key sheet 150
  (PR #974), and the first suggestion that the leaf may date to February 1644 (his unverified note on #522, recorded in
  NOTES.md). The comparison units here are his.
- Brice Dudout: key v3 from the 1644 interlinear gloss, which fixed table 3 and the index layer, and the readings of
  the 1644-45 letters of the same unit.
- Mark Vladimir Prizmic: the Vienna working paper and its Glückstadt transcription (Zenodo 10.5281/zenodo.24212497,
  CC BY 4.0), the reading *Liander* and the Vienna values used in `DATE.md`.
- Daniel Bourdeau: catalogue entry 2543 and the project.
- C. F. Bricka and J. A. Fridericia, *Kong Christian den Fjerdes egenhændige Breve* III (1878-80), p. 461: the
  identification in print of the 15 May 1632 note on the key sheet, in the king's hand.
