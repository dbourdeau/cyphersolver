# seggerde1540 addendum, 26 Dec 2026: date line, a second blind copy of the July cipher (images 41-50), April passages 9-24 against f. 3 (Nithin Nagarajan with Claude)

Work by Nithin Nagarajan with Claude (Claude Code, Claude Opus 5.5; claim issue #4300). It builds on Brice Dudout's key,
transcription and reading (#3057, merged through #3301) and on the escalation passes and the blind copy of 25 Dec 2026
in the draft pull request #3826. No existing file of this folder is changed: everything is in this folder, because
#3826 (draft, open) rewrites `NOTES.md`, `profile.json` and `reading.txt`, and a second set of edits to those files would
only make conflicts. The findings can be folded into `NOTES.md` after #3826 lands; nothing here changes a count.

All copies and decodes below were made by AI agents. A person (Nithin Nagarajan) set the rules and the order of work;
no palaeographer has checked any sign. Step log: `WORKLOG.md`. Images: Arcinsys digital copy of HStAM 3 Nr. 774
(https://arcinsys.hessen.de/arcinsys/detailAction.action?detailid=v3200165), fetched one by one from
`digitalisate-he.arcinsys.de` with a pause between requests (that host's robots.txt disallows crawlers; the images are
used here as on other targets of the project, and none is in this pull request).

## 1. The date of the July letter (question of 22 Dec 2026 on #3057)

NOTES.md gives the date line as "Montag nach Margarethe", which would be 19 July 1540, against the pencil date 15 July
on f. 22r. The date line at the end of the letter (image 50) reads "... Dat[um] **Donnerstag** nach Margarethe Anno etc
40". The weekday word begins with a small round d; it is not the large M with which the same hand writes "Margarethe"
on the next line. Grotefend's Heiligenverzeichnis (https://bilder.manuscripta-mediaevalia.de/gaeste/grotefend/h_m.htm)
gives Margaret on 13 July for Halberstadt, Hildesheim (also 12 July), Mainz, Minden and Verden. 13 July 1540
(Julian) was a Tuesday, so the Thursday after it is **15 July 1540**, the pencil date (the same with 12 July, a Monday).
This reading of the date line is one look at the image by Claude, not a blind copy.

## 2. A second blind copy of the July cipher, images 41-50 (`blind_2026-12-26/`)

**How it was made.** An AI agent (a Claude Opus 5.5 subagent) could open only copies of images 11 (the key sheet) and
41-50; no repository file, no reading, no decode, no web. It labelled the signs by their shapes against the key sheet,
found the runs itself, wrote `blind_transcription.tsv`, hashed it (SHA-256 45d32e65...7dec, 19:48:49 UTC, `FREEZE.txt`)
and only then decoded it (`blind_decode.txt`) and wrote a second look (`blind_second_look.txt`, which does not change
the frozen file). Unlike the blind copy of 25 Dec 2026 in #3826, this copyist **had the key sheet in view**, so it is
blind to the transcription and the decodes, not to the key. It is the first second copy of R01-R10 (images 41-44).

**Collation** (`compare_blind.py`, output `compare_blind_output.txt`; its labels mapped to `key.tsv` by shape):
386 of the 400 signs of `transcription.txt` agree (96.5%). The 14 differences:

| Run | Word | `transcription.txt` | Blind copy 26 Dec | Note |
|---|---|---|---|---|
| R01, R04, R07, R10 | Rauens_urg x3, _lato | Zp | R2 (r) | the copy does not separate the flat Z from r; #3826 (image look) calls it a distinct sign |
| R04 | georg | Fo | phi? | doubted; its second look reads PHI ALPHA = "Georg", as the first copy |
| R05, R16 | anzurichten, zerung | Hz | ZE (the g compound) | the blind copy of 25 Dec also gives the g compound in *zerung*; z by sense in both |
| R07 | rauens | 3 | S5? | doubted; its second look reads U3, as the first copy |
| R08 | (before dan) | - | CDOT? | doubted; possibly a point of the clear text |
| R11 | bur[g]er | 2 | ZE (g) | not doubted; the C-tail of the g lies at the right edge of image 46 |
| R12 | holen | th, beta | S8 (k), O9X (m) | **komen**; the 25 Dec blind copy also gives (k/w)omen |
| R12 | wenig | xi | S8 | the copy's k shape for the w here; elsewhere it gives w its own label (werden, wissen, widerabgreiffung) |
| R13 | furstentumb | 3 | S5 | its second look reads U3 at 8x, as the first copy |
| R19 | bost / [J]ost | Cb | I8? | doubted, alternative EC (b); the 25 Dec blind copy also gives the i sign |

What it adds to the collation of 25 Dec 2026 in #3826, for the reviewer to weigh (no count is changed here):

- **R01-R10** now have a second copy: every sign agrees except the four flat Z signs, two doubted signs that its
  second look settles as the first copy, the z of *anzurichten* and one doubtful point.
- **w and k.** This copy gives k one label (S8: kan, komen, knecht, kuntschafft, schencken) and w another (WXI: werden,
  wissen, widerabgreiffung), except *wenig*. So it separates the two signs that the 25 Dec copy merges under S5, in
  every place but one.
- **widerabgreiffung** has no extra sign between b and g in this copy (EC ZE, as the first copy).
- **gar** (R12) is ZE A4 R2 = g a r here, as the first copy (the 25 Dec copy has r a r).
- **betretten, vberfeld, stetten** agree sign for sign with the first copy, undoubted.
- **R11** bürger: the g compound, undoubted. **R12**: two blind copies now give *komen* against the first copy's
  *holen*. **R19**: two blind copies give the i sign (this one doubted), so *Jost* is the reading both copies favour.
- **The flat Z** stays open: this copyist read it as r in all four places.

## 3. Schmidt's letter of 4 April 1540, passages 9-24, against the f. 3 reading (`april_2026-12-26/`)

#3826 lists these passages as not done. An AI agent transcribed the cipher runs of f. 2r-v (images 7-8) after passage 8
from the images, with the sign labels of `frozen/transcription-avril-P.tsv`, froze the file
(`transcription-avril-9-24.tsv`, SHA-256 59747d66...05db, 19:45:38 UTC, `FREEZE.txt`), decoded it with the f. 4 key
(`decode.py`, `decode-9-24.txt`) and only then transcribed the f. 3 reading of the same passages (images 9-10;
`lecture-f3-9-24.txt`, with notes on the corrections in darker ink on f. 3). `compare.py` (`compare-9-24.txt`):

- 16 runs, cut at the same places as f. 3 items 9-24; 562 signs, 556 of them key letters (6 doubted u/b forms) and 6
  signs not on the key.
- **Letters: 550 of 556 agree (98.9%)**; words with letters equal, spacing ignored, 102 of 107 (95.3%); with spacing,
  93 of 107. The six letters: P9 *schalck* (f. 3 *chalck*, s clear in the cipher), P15 *gehabt* (f. 3 *gehai[t]*, word at
  the paper edge), P17 *es* (f. 3 *er*), P17 *dar ie* (f. 3 two dots for an unread group; the i is doubted), P17
  *vnlieb* (f. 3 *anlieb*, the v triangle is clear).
- **Signs not on the key**, each standing where a whole word stands: a large barred H (P15, P16; f. 3 writes "ff"), a
  doubled H (P16; f. 3 "fff."), a C enclosing a K-like stroke (P16, P19; f. 3 "G." once, left out once) and a barred II
  (P21; f. 3 copies it). f. 3 does not resolve them either; they look like code signs for persons.
- **No p** (nor q, x or y) in these passages, so they do not test the flat Z sign.
- Limits: the copyist sometimes chose between look-alike signs (b/i, a cursive d) with the German in mind, and checked
  each at 4-6x; the copy is blind to f. 3, not to the key.

This extends the held-out test of 22 Dec 2026 (passages 1-8, 0.966) to the whole April letter.

## 4. The May letter

#3826 already transcribes, tests and reads the May passage (f. 18r ll. 13-14) with the margin decipherment of the time.
A third copy (`may_2026-12-26/`) was made by an AI agent that could open only the key sheet and two crops: image 35,
pixels 640-2171 x 1270-1460 (the two cipher lines, without the margin), and image 37, pixels 540-1000 x 280-650. It
had the key and was given the key's sign labels; it says it worked out words in its head while copying line 1, so the
copy is blind to the earlier transcriptions and to the margin, **not to meaning**. Frozen before decoding
(`may_transcription.tsv`, SHA-256 a4e3a61b...53ba, 20:00:14 UTC).

- **f. 18r:** "dem kaiser nicht so hefftig angelegen als seine aigne sachen", no letter changed; doubtful by shape: the
  m of *dem* and the c of *nicht* (c or n, told apart in this hand by a dot). As in the 25 Dec blind copy in #3826, it
  reads *nicht*, *angelegen* and *aigne* where the first copy has holes.
- **f. 19r, line 1 (image 37):** a five-sign group before "von Braunschweig", `Cb? 3 Cb Qe En` = **buben** ("die buben
  von Braunschweig"?). The first sign is doubted (b, or g: "guben"). #3826 counts the bracketed groups of ff. 18v-19r as
  clear abbreviations; this group uses the u, e and n signs of the cipher, so it may be a second cipher word of the May
  letter. It rests on one copy with a doubted first sign and is not counted; a look by a person would settle it. The
  copyist took the marks at the start of line 3 for a clear abbreviation (perhaps "f. g.") and the "8" of line 2 for
  a clear Kurrent g.
- **Key sheet:** the copyist notes that f. 4 draws o as a q-loop with a crossed descender, while the letters write o as
  the "αx" loop with a cross; the copyist of `blind_2026-12-26/` likewise matched the letters' m sign to the sheet's
  drawing of o (its labels ALPHA and O9X; it reads them as o and m by sense). The values that give sense are those of
  the sheet; only the sheet's drawing of o differs from the letter forms.

## 5. Print search (26 Dec 2026)

Web searches for an edition of the April, May or July letters, or of their cipher passages (Stephan/Stefan Schmidt,
Stopler, Seggerde, Rauenspurg, Schenck, Münchhausen, with Chiffre/Edition): nothing found. Two leads, seen only in
search results and **not checked**: the Niedersächsische Bibliographie person record of Stefan Schmidt (1510-1596),
which describes him as Heinrich the Younger's secretary taken prisoner near Kassel by Landgrave Philipp's men in 1538
(https://personen.niedersaechsische-bibliographie.de/person/export/1786800675, timed out); and the study *Duell unter
Abwesenden. Die Druckschriftenfehde um Herzog Heinrich d. J. von Braunschweig vor der Reichsöffentlichkeit (1538-1542)*
(Böhlau, ISBN 9783412531874), whose table of contents has a section on the capture of the Wolfenbüttel secretary.
Whether either mentions these letters is not checked. Bruns, Koldewey and Brenneke were not checked in print, and
Samtarchiv III 114, 62 and III 116, 63 are not located.
