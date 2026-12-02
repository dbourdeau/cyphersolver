# Lars Grubbe to Gustav II Adolf, (Torgau) 30 October 1632 (Riksarkivet R0000791, images 259 and 260)

Status: in progress (contributor's result: read in part, 141/158 words by sense = 89.2 %, 114/158 sure = 72.2 %;
nomenclator 1253 and 16 other words unresolved; the other cipher leaves of the same file can still supply values, so
no write-up yet). Catalogue lead 2569 stays as it is: its row is the maintainers' to change (see "Prior work").

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.
Lead 2569: Daniel Bourdeau, Riksarkivet paging sweep of 13 Nov 2026.

## Source and images
Riksarkivet, Skrivelser till konungen, SE/RA/1133/1133.07/11 (G), image series **R0000791**:
- image **259**: the letter, headed "30. Octob. 632", signed by Grubbe; clear Swedish with long cipher passages; faint
  contemporary letter-by-letter glosses over its first three cipher rows (about 50 letters);
- image **260**: the same letter again, marked "Doublett" in the margin, with no gloss. Its cipher runs on past the
  end of 259's page; the end of the letter (259 verso or the next leaf) was not opened.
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
`_check_reading` scores few sentences clean (8 % on `decryption.txt`): the decode is unspaced and its 1632 spelling
(hafwer, thetta, knechtar, tysende) is far from the Swedish word list; the review read it sentence by sentence.

## Prior work (checked 2 Dec 2026)
- **Correction of the catalogue note on lead 2569.** The vetting of 14 Nov 2026 (issue #540) closed 2569 as printed in
  clear in *Arkiv till upplysning om svenska krigens historia* II. That holds for other letters of the run, not for
  this one. The volume prints Grubbe's letters of 28 Oct (no. 850, "Huruledes Hertig Georg ..."),
  31 Oct (no. 854, "I aftons sent är Hertig Georgs lakej ...") and 4 Nov 1632 (no. 855); its list of nos. 846-855 has
  no letter of Grubbe of 30 Oct, and none of the printed letters opens like 259/260 ("Effter E. K. M:ts nådigste
  befallning skrifver jag nu med all flijt oppå ..."). Checked on the OCR of archive.org `arkivtillupplys01mankgoog`.
  Nos. 850 and 855 report the same situation and figures (Arnheim's 1,600 horse and over 2,000 foot, the Elector's
  2,000 horse), which supports the reading but is not this letter.
- Not checked: *Axel Oxenstiernas skrifter och brevväxling* (its second part holds letters to Oxenstierna, not to the
  King) and *Handlingar rörande Skandinaviens historia*; no copy was searched for this letter.
- This repository (main 8b048e9ed7): "Grubbe" and "R0000791" occur only in lead 2569 (`research/leads.json`); in
  `targets/` only as Lars Grubbe the correspondent or decipherer of other letters (camerarius1630, riksarkivet4284).
  Nothing in `catalogue.json` or `unsolved.htm`. Open pull requests (23): no file and no leads/catalogue diff naming
  Grubbe, R0000791 or 2569; no pull request or issue on Grubbe besides #540.
- DECODE: no record for "Grubbe" (13 Nov 2026).

## Key: what is validated and what is not
- 28 codes from the glosses of 259 (+ 75 = g and 17 = s after the plate): checked on the glossed passage.
- Salvius 1633 values: an earlier pre-registered test of that key on 259 (2 Dec, freetsa) gave 0.963 against 0.849
  for the best control, with 83 % coverage: FAIL on the +0.30 margin alone. On the 22 codes the glosses share with it,
  19 agree (the three differences are the badly formed 7s). Same family of table; identity not shown.
- Codes 17, 44, 66, 67, 83, 23, 61 are frequent in Grubbe and absent from Salvius.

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
- 1253 (three times, glossed "Gallits?" or "Cellits?": the troops of Celle, or Gallas?), 9987 - blocker: open-codes;
  look for them on the other cipher leaves of R0000791 (254, 256, 258, 261-264).
- uu, aa - blocker: open-codes; the Salvius word codes (uu. = af, aa. = medh) read well ("efter een deel af
  fotfolket", "sigh medh honom") but are not counted.
- hotta, hkoningz - blocker: open-codes; word split, probably "widh otta dagars" and "widh Koningz(gretz)" (margin 75 30 25 82 12 = gretz,
  to insert at the mark F of line 28); not counted; at most 143/158 = 90.5 %.
- iin, kousin, twiistour, mosteuht, sta, rsathmehren, two blotted groups, the final a... - blocker: not-attempted
  beyond this pass.
- End of the letter - blocker: not-attempted (not opened).

## Escalation
- [x] siblings: 260 is the duplicate of 259 and was used; the other cipher leaves of the run (254, 256, 258, 261-264,
  263 with an interlinear plaintext) are not yet transcribed.
- [x] clear-pages: the clear text between the cipher passages is used for context.
- [x] known-keys: five repository keys failed (13 Nov); the Salvius 1633 key gives a strong signal, not validated.
- [~] print: Arkiv II checked (not there); AOSB and HSH not checked.
- [x] key-rebuild: key from the contemporary glosses, measured once.
- [ ] retry: a fresh test of the whole key needs a new portion in the same table, e.g. leaf 263, pre-registered first.
