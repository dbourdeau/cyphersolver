# Swedish consuls at Salé, 1764 and 1775-1776: the 3-digit consular code of P. C. Wulf and J. M. Wenström (Riksarkivet R0003632, R0003633; leads 2314 and 2366)

Status: in progress

Stockholm, Riksarkivet, *Diplomatica Maroccana* (Public Domain Mark):

- SE/RA/2112/II/I (R0003632), consul Peter Christian Wulf at Salé: the cipher letter on images 00011-00013 (about 86 rows
  of run-together digits, received "ank. d. 8 augusti"), cipher lines in letters on 00014, 00018, 00022, 00024.
- SE/RA/2112/II/II (R0003633), consul Johan Magnus Wenström: letters of 6 Nov 1775 to May 1776 with the decipherment
  written above the digit rows (00013, 00015, 00016, 00018 = 00019, 00023, 00024, 00027).

Lead 2366 was closed by vetting on 6 Nov 2026 as read (glossed); lead 2314 as partly read: the digit lines on 14, 18 and
22 have their clear text beside them, and **images 00007-00010 are very probably the clear copy of the cipher letter on
00011-00013** (same opening, same receipt note, ending "Salee den 21 April 1764").

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1559, 9 Dec 2026**, Zenodo 10.5281/zenodo.25002870
(downloaded 9 Dec 2026, SHA256SUMS checked; PDF report not copied). Files in `contributor_kvant/` (D/ = his adjudicated
transcription, 18 crops).

## His result

- One unsegmented 3-digit Swedish code (100-799, no nulls) for both consuls; 320 values rebuilt by EM from Wenström's
  glossed pages 00015-00016 and Wulf's 00014; Wenström's 00019 held out (00018 is the same page photographed twice):
  SM 0.7798 against its gloss, z +13.58.
- Applied to Wulf's 00011-00013: 92.8% of 2,790 groups get a value; he reads it as five sections (peace and ransom,
  Benider, shortfall of funds through Hans Wittfoth, the ship *Magdalena* at Tetuan, the Sultan's request for Swedish
  craftsmen and seeds) and calls the letter "completely bare, 0 gloss", dated 1765.
- His note that Molinari's Tunis code (lead 2260) is a different system (French, nulls 0 and 9) is right: see
  `targets/molinari1765`. It corrects the guess in the lead 2314 row.

## Checked here (round 28, 9 Dec 2026)

- **Image 00007 of R0003632 opened: it is the clear text of the cipher letter.** Right page: "Till underdånigst
  efterlefnad af Eders Excellences ... nådigste skrifvelser, har jag ... Ambassadeuren baron Scheffer i Paris ...
  Maroccanske regeringen ... fredsunderhandlingen ... frigifna 6 svenska siömän för femtusen tvåhundra Pesos duros ...
  Jacob Beneders ... recommendation till Svensk Vice Consuls beställningen i Tanger ... allegater". It is docketed at the
  top "d. 13 aug 1764" and noted "ank. d. 8 Aug.", the receipt note of 00011. His decode of 11R-12L gives these words
  in this order. So the letter is not unread: its plaintext is in the volume, and its date is 1764 (the clear copy
  ends "Salee den 21 April 1764", per the vetting note; not re-read here), not 1765.
- This turns his test round: the 2,790 decoded groups can now be scored against a clear text that was not used to
  build the key, which is a stronger check than the language model.
- His 18 files were not compared with the images; the key was not replayed here (the decode needs his segmentation).

Outcome so far: **key recovered based on adjacent plaintext** (Wenström's glosses), class not read here.

## Round 30 (10 Dec 2026): his transcription of the clear copy and the alignment (PR #1610)

Files: `contributor_kvant/r29_2026-12-09/` (wulf_1764_clear_00007_00010.txt, wulf_1764_line_alignment.tsv,
wulf_1764_clear_alignment_stats.json, wulf_1764_unknown_codes_from_clear.tsv, README_r29.md, SHA256SUMS).

- **The clear copy transcribed.** 00007R-00010R in full, docketed "ank: d. 8. Aug." and "Upl: i RådCmr d: 13. Aug 1764",
  ending "Salée den 21 April 1764". The first nine lines of 00007R were compared with the image here and agree, including
  "underdånödmiuk", "nådgunstige" and "insända" written over the line.
- **His alignment (not re-run here).** 86 cipher rows, 2,790 groups, 0 differences from his decode file. His key, built from
  Wenström's glosses of 1775-1776 without the clear copy, against the clear copy: SequenceMatcher 0.7312 on the body
  (0.7767 after writing out the honorifics the clear copy abbreviates), and of 2,482 valued body tokens 1,748 exact
  (70.4%) and 302 partial (12.2%). The 205 groups without a value (94 distinct codes) are given candidate values from the
  clear copy (`wulf_1764_unknown_codes_from_clear.tsv`, e.g. 617 GU 7 of 7, 440 SVE 5 of 7, 443 MAN 4 of 7).
- **What this is and is not.** It is a test of the Wenström key against an independent clear text, and it confirms that
  the cipher letter is the letter of 21 April 1764 (not 1765). It is not yet a reading by the read bar: no file gives
  each cipher word with its groups and its source (key, or clear copy), and the alignment is by row, with the salutation
  and honorifics treated apart. With the clear copy beside it, every word the copy covers is read from that plain text
  (19 Nov rule); what is wanted is a word-level count of where the copy and the cipher differ.

The target stays **in progress**.


## Remaining gaps

- Word-level reading of Wulf's letter (00011-00013) against the clear copy: each cipher word with its groups, the key's output and the copy's word; count by the read bar - blocker: not-attempted
- The key extended with the values the clear copy gives for the 94 unvalued codes, and re-tested on Wenström's held-out 00019 - blocker: not-attempted
- Cipher lines on 00014, 00018, 00022 and 00024 of R0003632 (their clear text is beside them) - blocker: not-attempted
- Clear copy 00008-00010 not compared with the images here (00007R lines 1-9 agree) - blocker: not-attempted

## Escalation

- [x] siblings: Wenström's glossed letters (R0003633) give the key; von Stauden's reports (lead 2318) not opened.
- [x] clear-pages: 00007-00010 found to be the clear copy (00007 opened here).
- [ ] known-keys: none looked for.
- [ ] print: not searched.
- [ ] key-rebuild: fill the unvalued groups from the clear copy.
- [ ] retry: after the alignment.

## Transcription doubts

- the single row whose length is not divisible by 3 (3632_011_R row 1) - read: as transcribed, one digit left out by the writer (his note); checked: transcription (two readers); not checked on the image here
- the 7 digit disagreements between his two readers - read: adjudicated; checked: transcription; not checked here

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of 18 crops, the key rebuilt from Wenström's glosses, the decode of
Wulf's letter, the distinction from Molinari's code. Leads 2314 and 2366 come from the project's Riksarkivet sweeps of
Nov 2026; the clear copy on 00007-00010 was pointed out in the lead 2314 vetting of 6 Nov 2026.

## Sources

- Riksarkivet R0003632, images 00007-00014: `https://lbiiif.riksarkivet.se/arkis!R0003632_00007/full/max/0/default.jpg`
- Riksarkivet R0003633, images 00013-00027.
- Viktor Kvant, *Breaking the Swedish Consular 3-Digit Cipher in Morocco (1765-1775)*, Zenodo, 9 Dec 2026,
  doi:10.5281/zenodo.25002870.
- Issue #1559: https://github.com/dbourdeau/cyphersolver/issues/1559
