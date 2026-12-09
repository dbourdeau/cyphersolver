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

## Next steps

- Transcribe the clear copy 00007-00010 and align his decode of 00011-00013 against it: share of groups that agree,
  and the values of the 7.2% unvalued groups, which the clear copy then gives.
- Check the remaining sections of his decode (Tetuan, *Magdalena*, the Sultan's craftsmen) against 00008-00010.
- Wenström's letters: his gloss-based test on 00019 is the key's test; the readings themselves are the glosses.

## Remaining gaps

- Wulf's decode not compared with the clear copy on 00007-00010 - blocker: not-attempted
- the clear copy 00007-00010 not transcribed - blocker: not-attempted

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
