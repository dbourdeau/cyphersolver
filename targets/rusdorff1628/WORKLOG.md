# Work log: rusdorff1628 (DECODE R4333-R4335)

Contributor session of 5-6 Dec 2026: Brandon Murphy - zoomequipd, working with Claude (Anthropic). One line per step,
failures included. Earlier project work is in the "Work log" section of NOTES.md.

## 5 Dec 2026

- Checked the repository first for earlier work on these records (folders, NOTES, open pull requests): surveyed
  only, nothing transcribed. (A lesson from R4282, where I had missed an existing solution.)
- Fetched the ten photographs of R4333-R4335 from DECODE's public file route (no login). Not committed.
- R4334 image 2 and R4335 images 1-2 viewed: Latin letters with nonsense words in ordinary letters. Tried a shift of
  one on the salutation `Hkktrsqhr ds fdmdqnrd Cnlhmd`: *Illustris et generose Domine*. Dates read: London, 12 March
  1624 and 20 April 1624. So not 1628 and not The Hague.
- R4333 image 3 (the slip) turned upright, enhanced, and transcribed: 171 numbers, 62 distinct.
- Structure tests on the slip (index of coincidence modulo p; blocks): nothing.
- Key sweeps on the slip: every key table in the repository at all shifts; the pawel1624 table; the Palatine block
  family; the Oxenstierna-Camerarius block key. Nothing. One script failed first on range rows ("83-99") in the
  pawel key file and one because I had named a file `struct.py` (it shadowed the standard library); both fixed.
- Wrote a German, null-aware homophonic solver for number tokens (`r4333/hom_num.py`). 24 restarts: 24 different
  pseudo-German texts. No reading.

## 6 Dec 2026

- First transcription of the three Latin pages by three subagents (Claude Sonnet) from enhanced strips.
- Decoded with the shift: clean Latin except where the first reading had g for q.
- Second reading of the cipher words by three more subagents: **failed as a check.** Two could not tell g from q at
  their image size; the third chose by the sense. Not counted.
- Read every cipher word on the strips myself and corrected the transcription. This reading had the Latin in view;
  no context-free test was made. Recorded as such in the README.
- Found that the alphabet has 23 letters (cipher u = x in *Excellentiam*, *Rex*, *Lenoxiæ*; cipher i = k in
  *Kensington*, *Buckingamiæ*). First decoder used 26 letters and gave *Evcellentiam*; fixed.
- Decoder bug: cipher words broken over a line end were not decoded. Fixed; added a check that stops on any letter
  outside the cipher alphabet.
- Key box (R4259-R4329): record pages fetched; 21 undated or early number-key records picked. Their previews are
  placeholders; the full scans of 17 of the 21 return "Insufficient permissions to see the full image". Did not go
  round that. Only R4324, R4325, R4326 and R4328 are open.
- R4324, R4326, R4325 (one alphabet of several) and the table in R4328 read and tried on the slip: nothing.
- **R4328 holds a later archivist's note that already states the one-letter shift** for "letters from Rusdorff to
  A. Oxenstierna" and quotes `Hkktrsqhrrhld Cnlhmd`. Credited in the README; the method is not my discovery.
- The R4328 note says its Oxenstierna-Rutgersius table is built like Rusdorff's cipher. Wrote a search of that key
  family (`r4333/prog.py`). On the slip: no better than on scrambled numbers.
- Planted controls (German of the slip's size enciphered with the R4328 table): the family search recovered only
  part of the planted key, and the blind solver got 34-48 of 167 letters right at the same score as on the slip. So:
  the family is not excluded, and the slip is too short for the blind solver.
- Prior-art search for the two letters: four web searches, no printed text found. Rymer's *Foedera* vol. 17 (OCR
  text, Internet Archive) searched for the commission: it has a commission for the same men and marriage, dated May
  1624, in different words. The text in R4335 was not found there.
- Checked the pencil line in R4328: the giver's initial is S. (I had first read J.).
- Searched the project's pull requests and issues (all states) for R4333, R4334, R4335 and "Rusdorff": only PR 72
  (R4336/R4337, George Lasry) and unrelated lead lists. Nobody has claimed these three records.
- Found that my sweep of repository keys had not loaded the rusdorff1625 key (it sits one folder deeper). Gave it its
  own script: no fit at any shift.
- Gap line for R4333: first wrote `too-short`, then saw that this would take it off the "doable now" list although
  the key box is untried. `left-open` is not in the checker's list. Kept `not-attempted` with what was tried, as the
  riksarkivet1628 notes do.
- Checkers: write-up gate 0 new violations (one more page marked "changed since review", which is expected);
  terms 0 hits; profile unchanged and valid.
- The contributor registered a DECODE account. Logged in, the restricted key records still return the placeholder
  (five tested). An ordinary account is not enough; the key box stays untried from this side.
- Not done: profile.json not edited (it is the maintainers' record and has its own review rules); the folder not
  split (one-key rule); Cuhn 1789, Loen 1725 and the printed Oxenstierna correspondence not opened; the clear Latin
  not collated word for word; the slip's numbers not re-read.
