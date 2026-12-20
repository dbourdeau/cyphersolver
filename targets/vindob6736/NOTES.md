# P.Vindob. A. P. 06736: an Arabic amulet with Qur'anic words and magic signs, not a cipher (lead 11300)

Status: no write-up (closed, not a cipher; 19 Dec 2026): an amulet. Read in small part (about 4 probable words, none sure).

Lead 11300, from the ONB Arabic papyri image screen of 18 Dec 2026 (`research/sweep_2026-12-18_onb_arabic_papyri`).
Worked 19 Dec 2026. Attempt notes posted first as issue #2803 (with a follow-up comment after the second plate).

## The document

- Vienna, Österreichische Nationalbibliothek, Papyrussammlung, P.Vindob. A. P. 06736. Egypt, 2nd-3rd c. AH /
  8th-9th c. CE (catalogue). 13.1 x 11.7 cm. Recto only; the verso is blank (checked on canvas 2).
- ÖNB record: "Magischer Text (?)", "unpubliziert" (Mellon project description, H. Ahlili, 2014); "einige kleine
  Zeichnungen dazwischen; einige Wörter zusammengeschrieben".
- Images: ÖNB IIIF manifest [DTL_5068667](https://api.onb.ac.at/iiif/presentation/v3/manifest/DTL_5068667),
  record [data.onb.ac.at/dtl/5068667](https://data.onb.ac.at/dtl/5068667). The largest image served is 829 x 989 px.
  Not committed here: they were viewed and cropped for private study, and ÖNB's conditions apply. No reproduction
  was ordered and no other conditions came with them.

## Prior work

- The ÖNB record says the piece is unpublished.
- It is not in Reinfandt & Hodecek, *Handlist of Published Arabic Papyri from the Vienna Collection*, version 07
  (Feb. 2014): nothing between A.P. 6631 and A.P. 6918.
- Bilabel and Grohmann 1934 (P.Bad. V, "Islamische Zaubertexte", pp. 418-447) edits Heidelberg papyri, not Vienna.
- Web searches for the number, and Brill 2022 (*Amulets and talismans of the Middle East and North Africa in
  context*): no mention found. Not in DECODE (lead record). No issue or pull request here before #2803.
- Not checked one by one: publications after 2014. So: unpublished as far as we can tell.

## What is on the papyrus

Eleven lines. Lines 1-5 are Arabic letters, written mostly one by one, with almost no dots. Lines 6-11 hold a
cross shaped like a "4", ring-letters, looped crosses, Ξ, Δ and lunate ε (charaktêres); line 7 has a run of signs
that look like Greek or Coptic letters (I Γ N U Y O … P) and then a joined Arabic word. Small drawings stand between
the lines. This is the usual layout of an Arabic amulet: a Qur'anic or pious formula, then signs of power. No
canonical "seal of Solomon" (seven signs) was found.

## How it was read

Three readers, kept apart (`transcription.txt` gives every sign with each reader's value and a merged value):

1. **Claude Opus 5.5** transliterated the image into undotted letter classes. This was frozen by SHA-256 before any
   test (`verification/TRANSCRIPTION.txt`, `verification/FREEZE.txt`).
2. **Brice Dudout** answered two blind sign plates (PV1, 15 questions; PV2, 13 questions; 19 Dec 2026). One boxed sign
   per question; the options were letter shapes with no names (printed forms, and in PV2 two thumbnails of alif and
   lām cut from the papyrus), plus "other / none / blot"; no reading shown. Controls: 4 of 4 right (the same two known
   signs, l. 7 alif and l. 5 ṭāʾ, on both plates). The plates and the scoring were built by Claude; the rule for
   choosing the signs (the doubtful ones on which the Qur'an hypotheses turned) was written before each plate.
   The plates do not meet the format of a `sign_check` record (the options were not cut from the document), so
   they are reported here and as solution steps only.
3. **Claude Fable 5.2**, one pass through the API on 13 crops of the same image, with neither Opus's reading nor
   Brice's answers. Fable reports that it recognised the group احاط while listing the signs, so it is not strictly
   blind. Its readings are labelled model readings.

## Tests

Protocol: `verification/PREREG.md`, written and hashed before computing. Script: `scripts/qtest.py` (needs numpy and
the alquran.cloud "quran-simple-clean" JSON, whose SHA-256 is in `verification/FREEZE.txt`; the Qur'an file is not
committed). Each line, as undotted skeleton classes, is slid without gaps over the whole Qur'an; "?" counts as a
miss; a set of alternatives counts as a match if one fits. Controls: 200 permutations of the line's own signs,
seed 6736. Pass: best >= 0.80 and above every control.

- **Test (a), Opus's transcription, lines 1-5: 0 of 5 pass** (`verification/MESURE-a.txt`). Line 1 lands on
  Q 72:28 (ربهم وأحاط) at 0.800, tied with the best control. Declared deviation: the 72:28 idea was formed by eye on
  lines 1 and 5 before the protocol, so lines 1 and 5 are not held out; lines 2-4 were fitted to nothing.
- **Addendum 1, Fable's sign list for lines 4-5** (26 signs), pre-registered and hashed before running
  (`verification/AVENANT-1-PREREG.md`, `verification/TRANSCRIPTION-FABLE-L4L5.txt`): the best place in the whole Qur'an
  is **Q 65:12**, found by the search on its own, but at 0.538 against a best control of 0.577: **fail**
  (`verification/MESURE-avenant1.txt`). Seen afterwards: two unread signs inside the run shift an ungapped alignment.
  The measure was not re-run on the same lines.
- **The plates** then removed both word-for-word readings: in line 1 there is no م and the letter before ه is ر
  (not ربهم); after أحاط in line 5 come ر and ر/د (not بكل, not بما); line 3 begins with و (not عددا); the two doubtful
  spots in lines 4 and 5 are letters, not defects. They confirmed الله in line 4.
- Qualitative tests (not scored): magic alphabets (lines 6-11 match the charaktêr type; no clear "lettres à lunettes"
  at this resolution); substitution (no sign of one, too few signs); Greek or Coptic in line 7 (possible, not read).

Nothing more can be measured at this resolution: a further test on the same lines would be a second look at the
same data.

## Result

Not a cipher. An amulet whose Arabic part uses God's name and the Qur'anic verb أحاط twice (probably from Q 65:12 or
a talismanic phrase built on it), followed by charaktêres and pseudo-Greek. Sure words: none. Probable: الله (l. 4),
أحاط (l. 1 and l. 5), أن (l. 4). The reading is in `reading.md`. The lead can be closed as "not a cipher (magic /
amulet)"; that is left to the maintainers (no change to `research/leads.json` here).

## Transcription doubts

- l. 1 sign 6, the loop before أحاط (l. 1) - read: و or ف; checked: image (enlarged crop), independent transcription
  (Fable), blind plate (PV1-06 و shape, PV1-02 one clear dot); unresolved: the dot points to ف, the shape to و.
- l. 1 signs 2-5 (l. 1) - read: ر ر ه, then no sign; checked: image, Fable, plates PV1-07, PV1-08, PV2-02, PV2-04,
  PV2-11; Opus's tokens here may be shifted by one against Fable's.
- l. 4 signs 8-10 (l. 4) - read: ا ل ل; checked: image, Fable, plate PV2-07 to PV2-09 (thumbnails from the papyrus);
  Opus had read three alifs.
- l. 5 sign 5, pale circle (l. 5) - read: a letter, unread; checked: image, Fable ("letter or defect"), plate PV2-10
  ("a letter"); keeps its mark (?).
- l. 5 sign 7 (l. 5) - read: ر/د; checked: image, Fable (د or kāf), plates PV1-01 (ر) and PV2-12 (د): the two answers
  differ, so it stays ر/د.
- l. 4 sign 14 (l. 4) - read: a letter, unread; checked: image, Fable (illegible), plate PV2-13 ("a letter").
- l. 6 sign 1 and l. 7 signs 2-9 (l. 6-7) - read: not settled; checked: image, Fable, plates PV1-10, PV1-11, PV1-15;
  the "4" cross (PV1-05) and the "Y" (PV1-15) are signs, not letters.
- Line 2 (l. 2) - read: unresolved; checked: image and Fable; the readers count 10 and 9 signs and their last three do
  not align.

## Remaining gaps

- Line 2 (about 10 signs) - blocker: illegible; faint, undotted, the two readers' sign counts differ; needs a sharper
  image.
- Lines 1-5 outside the four probable words (about 16 groups) - blocker: illegible; undotted single letters at 829 px;
  the dots that would separate ب/ت/ن/ي or ف/ق cannot be seen.
- Lines 6-11 - blocker: no-key-material; charaktêres and pseudo-Greek are not text to be read; the Greek-looking run in
  line 7 might be readable on a better image.

## Escalation

- [x] Literature search for an edition (ÖNB record, Handlist v07, P.Bad. V, web, Brill 2022).
- [x] Pre-registered test against the whole Qur'an, with controls (failed).
- [x] Second, independent transcription (Claude Fable 5.2) and a pre-registered counter-test on it (failed).
- [x] Blind human sign check on the doubtful signs (two plates, controls 4/4).
- [ ] Higher-resolution image from the ÖNB: the next step. At 829 px the dots and the faint line 2 are lost.
- n/a Key recovery: no cipher.

## Files

- `transcription.txt`: merged sign-by-sign transcription, three readers, with confidence.
- `reading.md`: sure / probable words, hypotheses tested and rejected, English summary.
- `verification/`: PREREG, addendum 1 (in French), the two frozen transcriptions (Fable's file header is in French),
  the two measurement outputs, FREEZE (SHA-256 and UTC times; the local path of the Qur'an file was shortened).
- `scripts/qtest.py`: the measurement script.

## Credits

Brice Dudout (L'Europe chiffrée): direction, the two blind plates. Work done with Claude Opus 5.5 (transcription,
protocol, tests, plates, write-up) and one pass of Claude Fable 5.2 through the API (independent transcription and
the 65:12 proposal).
