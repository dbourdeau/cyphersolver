# Lars Grubbe to Gustav II Adolf, (Torgau) 30 October 1632 (Riksarkivet R0000791, images 259 and 260)

Status: in progress. **Already solved in the archive** (found 3 Dec 2026, after our reading): a later decipherment
sheet of the whole letter is bound after it (images 262-264). Our contribution is an independent key with the source
of every value, checked on the duplicate 260 and, fresh, on the end of the letter (image 261): 0.954 vs 0.308, PASS
(172 letters, indicative). Nomenclator 1253 = "E. M:t(s)" (Your Majesty['s]). Our own reading of 260 stands at
144/158 words by sense (91.1 %) with 1253; the sheet gives the rest. A reading corrected after the sheet is kept
apart from ours, every word taken from the sheet marked (`dudout/reading_after_sheet.md`, see "Reading after the
sheet"). Catalogue lead 2569 stays as it is: its row is the maintainers' to change (see "Prior work").

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.
Lead 2569: Daniel Bourdeau, Riksarkivet paging sweep of 13 Nov 2026.

## Source and images
Riksarkivet, Skrivelser till konungen, SE/RA/1133/1133.07/11 (G), image series **R0000791**:
- image **259**: the letter, headed "30. Octob. 632", signed by Grubbe; clear Swedish with long cipher passages; faint
  contemporary letter-by-letter glosses over its first three cipher rows (about 50 letters);
- image **260**: the same letter again, marked "Doublett" in the margin, with no gloss. Its cipher runs on past the
  end of 259's page; the end of the letter is on image 261 (see "Neighbouring leaves").
IIIF: `https://lbiiif.riksarkivet.se/arkis!R0000791_00259/full/max/0/default.jpg` (and `_00260`); Public Domain Mark.
**No image, crop or thumbnail is in this repository**; positions are cited by image, line and pixel box only.

## What was done (all in `dudout/`, see `dudout/README.md`)
1. Transcription of 260 by eye (`transcription_260.txt`, 38 lines, 766 groups), hashed and timestamped (freetsa.org,
   RFC 3161, 2 Dec 2026 15:03:59 GMT) before any key was applied.
2. The glosses of 259 read code by code (`gloss259_pairs.tsv`) and a key taken from them alone (28 codes).
3. One pre-registered measurement (timestamp 15:08:25 GMT): the passage of 260 that matches 259's glossed rows,
   decrypted with the gloss key, against the glossed plaintext. **A = 0.920 against 0.420 for the best of 200 permuted
   keys: PASS** (rule fixed in advance: >= 0.85 and >= best + 0.30). Since 260 is the same letter, this validates the
   transcription and the alignment, **not an independent key recovery** (`measure/validation.txt`).
4. Reading of the whole of 260 (`reading_30oct1632.md`): gloss key, then the Salvius 1633 key
   (`targets/oxenstierna1633/key.tsv`, PR #1141) as a **hypothesis** for the other codes, then seven values from the
   sense (44 k, 23 f, 61 y/ü, 55 p, 33 y, 37 x, 18 m). Every value and its source is in `key.tsv`.
5. Blind sign plate (`sign_check_0212/`): rule hashed before any answer, 6 targets and 3 hidden controls, answered by
   Brice Dudout, **controls 3/3**. 259's 85, 45 and 14 (where 260 has 75, 75, 17) and the 54 of "wid" are 7s badly
   formed by the hand of 259, so the glosses attest 75 = g (twice) and 17 = s; no word changes status for that. Two
   interlinear corrections on 260 read 25 and 57: "efter een deel" and "på thet wiiset" (two unresolved words become
   read, counted probable).

## Reading and count
Grubbe reports that the troops that can be spared from the garrisons are to assemble at Magdeburg, with part of the
Brunswick foot, for a general rendezvous there; he hopes to bring 4,000 foot and 2,000 horse. In his view the Elector
of Saxony's counsels aim only at holding his passes and leave his land to plunder; the enemy will hardly be driven from
here; 1,600 horse and about 2,000 foot are expected.

158 cipher words, about 805 letters: **114 sure, 23 probable, 4 restored, 17 unresolved; 141/158 = 89.2 % by sense**
(139/158 = 88.0 % before the plate). Under the 95 % bar: read in part. `read_share` = sure words only, 0.722.
The word split is the one frozen before the plate ("efter een deel" counted as one token, so the plate could not
raise the denominator); split into three words it would be 143/160 = 89.4 %.
Caveat: many sure words rest on Salvius values or values from the sense, not on the 28 glossed codes.
Compared word by word with the archive's decipherment sheet (3 Dec 2026, see "Reading after the sheet"): of our 141
read words, 134 agree, 6 were wrong (word division or restoration) and 1 cannot be checked. This count is left as it
was, not raised with the sheet's help.
`_check_reading` scores few sentences clean (8 % on `decryption.txt`): the decode is unspaced and its 1632 spelling
(hafwer, thetta, knechtar, tysende) is far from the Swedish word list; the review read it sentence by sentence.

## Prior work (checked 2-3 Dec 2026)
- **Correction of the catalogue note on lead 2569.** The vetting of 14 Nov 2026 (issue #540) closed 2569 as printed in
  clear in *Arkiv till upplysning om svenska krigens historia* II. That holds for other letters of the run, not for
  this one. The volume prints Grubbe's letters of 28 Oct (no. 850, "Huruledes Hertig Georg ..."),
  31 Oct (no. 854, "I aftons sent är Hertig Georgs lakej ...") and 4 Nov 1632 (no. 855); its list of nos. 846-855 has
  no letter of Grubbe of 30 Oct, and none of the printed letters opens like 259/260 ("Effter E. K. M:ts nådigste
  befallning skrifver jag nu med all flijt oppå ..."). Checked on the OCR of archive.org `arkivtillupplys01mankgoog`.
  Nos. 850 and 855 report the same situation and figures (Arnheim's 1,600 horse and over 2,000 foot, the Elector's
  2,000 horse), which supports the reading but is not this letter.
- **Already deciphered in the archive** (found 3 Dec 2026): the decipherment sheet of images 262-264 (see
  "Neighbouring leaves"). So the letter is "already solved"; it is not printed as far as checked.
- *Axel Oxenstiernas skrifter och brefvexling* (3 Dec 2026, archive.org OCR of series II vols. 1, 2, 5, 7, 8, 10, 11;
  e.g. `rikskanslerenax00styfgoog`): no Grubbe letter of 30 Oct 1632 (series II prints letters to Oxenstierna; Grubbe
  has no volume of his own there). *Handlingar rörande Skandinaviens historia* (archive.org OCR of the volumes
  found, incl. the general register of its 40 parts, `handlingarrrand03scangoog`): Lars Grubbe only in documents of
  1630 and 1633-1636. Volumes not on archive.org (AOSB I:7 and series II vols. 3, 4, 6, 9, 12-15) not checked.
- This repository (main 8b048e9ed7): "Grubbe" and "R0000791" occur only in lead 2569 (`research/leads.json`); in
  `targets/` only as Lars Grubbe the correspondent or decipherer of other letters (camerarius1630, riksarkivet4284).
  Nothing in `catalogue.json` or `unsolved.htm`. Open pull requests (23): no file and no leads/catalogue diff naming
  Grubbe, R0000791 or 2569; no pull request or issue on Grubbe besides #540.
- DECODE: no record for "Grubbe" (13 Nov 2026).

## Neighbouring leaves and fresh test (3 Dec 2026)
Images of R0000791 opened through the IIIF manifest (`https://lbiiif.riksarkivet.se/arkis!R0000791/manifest`, rights:
Public Domain Mark 1.0); no image is added here.
- **254**: left, the end of Grubbe's letter of 13 Oct 1632 (clear, printed in Arkiv II); right (folio 70), Grubbe,
  Dorten by Dessau, 21 Oct 1632, cipher with contemporary interlinear glosses, pencil "Tryckt i Krigshist. Archiv II
  N:o 847". The gloss over the cipher reads "Als E. M:tz Fotfolk hafwe wij lämnat widh Elffwen", and the cipher has
  `74,27,82,1253,22,65,...` there; Arkiv II no. 847 prints the passage in italics: "Allt E. M:ts fotfolk hafve vi
  lemnat vid Elfven".
- **256**: left, address leaf ("Presentert i Arnstadt uthi Landt Düringen den 27 Octobris 1632"); right (folio 72),
  Grubbe, Wittenberg 22 Oct 1632, cipher passages, pencil "Tryckt i Krigshist. Archiv II N:o 850" (but no. 850 in the
  printed volume is dated Torgau 28 Oct: not resolved).
- **258**: left, address leaf; right (folio 74), Grubbe, Torgau 28 Oct 1632, short cipher passages; a strip of figures
  pasted at the right edge.
- **261**: left page, the end of the cipher of our letter (7 lines and a margin column), "Datum Torgau den 30
  Octobris A:o 1632", a clear postscript (the enemy joined with Pappenheim, Wallenstein's strength ...), signed
  Grubbe; right page blank.
- **262**: left, the address leaf of our letter ("An die Königl. Majt. zu Schweden", two seals); right, pencil "75a":
  **a later decipherment sheet** headed "Torgau d. 30 Oktober 1632", "Stormechtigste Konung, Allernådigste herre",
  which copies every cipher group of the letter and writes the plaintext letter under each group.
- **263**: right, pencil "75b", the sheet continued; left, its end is on 264.
- **264**: left, the last lines of the sheet; right (folio 76), Grubbe, Torgau 31 Oct 1632, cipher with interlinear
  glosses, pencil "Tryckt i Krigshist. Archiv II N:o 854".

**1253 = "E. M:t(s)"** (Ers/Eders Majestät[s], Your Majesty['s]): five times on the sheet (four in the 261 portion,
"E.M:ts" once); glossed so over Grubbe's cipher of 21 Oct (254); printed so in Arkiv II no. 847. It fits our three
places: "alla E. M:ts trouppar", "och E. M:t aht Behmen", "och at E. M:t sigh ... honom wid ... conjungrade". The
"Gallits?"/"Cellits?" reading of the faint gloss on 259 was wrong. 1252 is also written "E.M:t" on the sheet.

**Fresh test** (`dudout/fresh_test_261/`, see its `validation.txt`): `key.tsv` frozen as in commit 28afbb9612, the
cipher of 261 (176 letter groups, never used for the key) and the sheet's letters, each timestamped (freetsa
23:03:38, 23:09:00 and 23:09:34 GMT, 2 Dec) before one run. **A = 0.954 against 0.308 for the best of 200 permuted
keys: PASS** (>= 0.85 and >= best + 0.30). 172 letters, under 300: indicative. This covers the non-gloss values too
(Salvius 1633 and the sense), so they now have support on this letter.

## Reading after the sheet (3 Dec 2026, not independent)
`dudout/reading_after_sheet.md`: our reading of 260 corrected and completed from the decipherment sheet (images
262-263, transcribed in two passes; groups aligned by script with `transcription_260.txt`: 762 identical, 9
differences). Every word whose value, division or restoration comes from the sheet is marked ° (24 of 159). It is a
reading, not a measurement; `key.tsv`, `decryption.txt` and `reading_30oct1632.md` are unchanged.
- **Our six slips** (word division or restoration, no key value wrong): skul[l]e -> skola; {dagars} -> dagar (sijn);
  förwaras / i -> förwara / sijna (we used the 15 twice); tilbaka -> tilbakars; starck -> starcka.
- **Read from the sheet** (15 of our 17 unresolved): 1253 = E. M:t(s) (x3); uu (the sheet writes the German "vom": af);
  "widh otta dagar sijn koos innan"; the blot of L19 = rr (och); "att wij stoor hazard moste uhtstå"; "tilbakars åth
  Mehren" (towards Moravia); "widh Koningzgretz" (Königgrätz, the margin column of L28 inside the line); "starcka".
- **The sheet confirms** the two blind-plate answers (25 in "efter", 57 in "wiiset") and our two word-split conjectures
  (widh otta, widh Koningz...).
- **Left open**: aa (the sheet has "nach", which reads badly; the Salvius word code aa. = medh fits better: not
  settled); 9987 (not copied, dots); 97 (no value, "...?..." on the sheet, no word).
- Count after the sheet: 157/159 words by sense (98.7 %). That is the sheet's reading checked against our key, not
  ours: our count stays 141/158 (144/158 with 1253).

## Key: what is validated and what is not
- 28 codes from the glosses of 259 (+ 75 = g and 17 = s after the plate): checked on the glossed passage.
- Salvius 1633 values: an earlier pre-registered test of that key on 259 (2 Dec, freetsa) gave 0.963 against 0.849
  for the best control, with 83 % coverage: FAIL on the +0.30 margin alone. On the 22 codes the glosses share with it,
  19 agree (the three differences are the badly formed 7s). Same family of table; identity not shown.
- Codes 17, 44, 66, 67, 83, 23, 61 are frequent in Grubbe and absent from Salvius.

## Maintainer review (3 Dec 2026, PR #1187)
Integrated from PR #1187 (Brice Dudout) as sent, with these records, each a decision by Daniel Bourdeau, 3 Dec 2026:

- **Reading reviews**, by Claude (AI agent) for Daniel Bourdeau, after reading both readings as Swedish sentences
  against their translations: the independent reading (`dudout/reading_30oct1632.md`) **B**, coherent but raw, every
  unresolved word marked; the reading after the sheet (`dudout/reading_after_sheet.md`) **A**, coherent sentences with
  two holes (9987, aa), every word taken from the sheet marked °. The authoring agent's own grades (B and B, Claude
  Opus 5.5 for Brice Dudout, not independent) are kept as author notes in the review notes of `profile.json`.
- **Lead 2569** amended through `docs/_check_catalogue.py --close` (it stays closed, verdict `read`): the print in
  Arkiv II holds for the other letters of the run (nos. 847, 850, 854, 855), not for this letter of 30 Oct 1632
  (images 259-261), which is unprinted; its decipherment is the archive's sheet on images 262-264, found by Brice
  Dudout on 3 Dec 2026. Our sweep row of 13 Nov had seen the letters over the numbers on 262-263 without recognising
  them as this letter's decipherment. The pencil "N:o 850" on image 256 (Wittenberg, 22 Oct) against the printed
  no. 850 (Torgau, 28 Oct) is noted in the lead as unresolved. The sentence in the status paragraph above ("Catalogue
  lead 2569 stays as it is") is the contributor's, written before this amendment.
- **Status stays in progress** until the end of the letter on image 261 is read (key plus sheet, marked like
  `reading_after_sheet.md`); then the folder is written up.

## Transcription doubts
Line numbers are those of `dudout/transcription_260.txt` (L01-L38); "259 row n" counts 259's own cipher rows.
- 85, 45 (259 glossed rows 1 and 2, where 260 has 75) - read: 75 (g); checked: image, decode, transcription of 260, blind sign plate (D1, D2: the 7 form chosen); the glosses then attest 75 = g twice.
- 14 (259 glossed row 1, where 260 has 17) - read: 17 (s); checked: image, decode, transcription of 260, blind sign plate (D3: second figure 7).
- 54 in "wid" (259 row 7; 260 L09 has 57) - read: 57 (w); checked: image, decode, transcription of 260, blind sign plate (D4: second figure 7).
- 25 above 83 (260 L06, interlinear, in "eftreendeel") - read: 25 inserted after t, "efter een deel"; checked: image, decode, blind sign plate (E1); counted probable.
- 57 above 83 (260 L29, interlinear, in "tiiset") - read: 57 in place of 83, "wiiset"; checked: image, decode, blind sign plate (E2); counted probable.
- 14, 54, 64 of 259 row 6 (260 L07-L08 "Brunswiich hemptas muste så": 17, 57, 67) - read: as in 260; checked: image, transcription of 260; not put on the plate (D3/D4 show this hand makes the second 7 like a 4).
- 82 (260 L21, an extra stroke: 82 or 87) - read: 82 (t); checked: image, decode ("forwaras ... passar" side of the line reads with t).
- blotted groups (260 L19 after 30, L20 last group, L34 before n) - read: unread; checked: image; no form to compare (ink blots).
- 23 (260 L35, "efter": the 3 ambiguous 3/5) - read: 23 (f); checked: image, 259 has a clear 23 at the same place.
- struck passage (260 L28 after "75 12", mark F; margin "75, 30, 25, 82, 12,") - read: struck text left out, margin not inserted; checked: image; the margin probably gives "gretz" (Königgrätz), see gaps.
- struck passage replaced above by "83, 60" (260 L34) - read: the replacement taken; checked: image.
- 97 (260 L12) - read: no value, skipped; checked: image, decode.

## Remaining gaps
In our independent reading the unresolved words stay unresolved; the sheet reads all of them but two (see "Reading
after the sheet").
- 9987 - blocker: open-codes; not read on the sheet either.
- aa - blocker: open-codes; the sheet's "nach" reads badly, the Salvius word code aa. = medh fits better ("sigh medh
  honom ... conjungera"), but that key is not validated on this letter: not settled.
- 97 - no value; no word in our split, unread on the sheet.
- The date and the maker of the sheet - blocker: not-attempted (19th-century hand, perhaps the editors of Arkiv II).
- The clear passages as the sheet copies them ("Så hastigt som nogon sijn skee kan", "Felldtmarskalcken Arnheimb ähr
  här igåår ankommen") - not rechecked on images 259/260.

## Escalation
- [x] siblings: 260 is the duplicate of 259 and was used; 261 (end of the letter) used for the fresh test; 254, 256,
  258 and 264 are other letters (21, 22, 28 and 31 Oct), printed in Arkiv II.
- [x] clear-pages: the clear text between the cipher passages is used for context.
- [x] known-keys: five repository keys failed (13 Nov); the Salvius 1633 key gives a strong signal, not validated alone.
- [x] print: Arkiv II (not there), AOSB and HSH on archive.org (not there); the letter is deciphered in the archive.
- [x] key-rebuild: key from the contemporary glosses, measured once on 260.
- [x] retry: fresh test of the whole key on 261 against the decipherment sheet, pre-registered: PASS (indicative).
