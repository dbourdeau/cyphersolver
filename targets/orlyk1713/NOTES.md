# orlyk1713: Pylyp Orlyk to State Secretary von Höpken, 1/12 July 1723 (Riksarkivet R0000481)

Status: written up (the text is the contemporary decipherment's; the key was rebuilt and tested)

## Scope and nature of the result

- Method: key recovered based on adjacent plaintext. The 1713-1714 training letters and the 1723 Thessaloniki letter
  carry contemporary Latin interlinear decipherments above the cipher numbers in Riksarkivet R0000481, so the text of the
  1723 letter is not new. What is added is the key (from the 1713-1714 glosses, by Viktor Kvant with AI agents), its test
  on the 1723 letter, and on 15 December 2026 a corrected transcription, the first page of the letter and the addressee.
- The RFC 3161 holdout (`verification/MANIFEST_v1.sha256.tsr`, 2026-12-13T18:30:29Z) shows that the frozen key and the
  1723 holdout files existed unchanged before `measure.py` ran. It does not show that the key was built without sight of
  the glosses on 0141-0143, which are on the page and quoted in the reader logs. Score (images 0141-0143, frozen
  transcription): coverage 0.9604 (437/455), char score 0.8676 against a best of 0.2547 in 200 shuffled controls
  (z = 19.87), bar 0.80, VALIDATED.
- The training transcriptions (16 pages, 3,561 tokens) are not in this folder, so the derivation of `key_v1.tsv` cannot be
  rerun from the repository.

## Added on 15 December 2026 (write-up pass, Claude)

- **The letter starts on image 0140**, which the earlier 394-image audit missed: salutation, 43 cipher codes, and a
  Swedish docket, "Fält-Herren Orliks bref till Hr. StatsSecret. v. Höpken af d. 1/12 Julii 1723, anhåller om något till
  sitt underhåll och om K. M:ts intercession till att han måtte ställas på fri fot igen". The addressee is State
  Secretary von Höpken, not the King. A line at the head of the page appears to record reading before the King in
  Council on 3 February 1724.
- The frozen 1713-1714 key, never applied to 0140 before, has a value for 42 of its 43 codes; the run 43 49 46 215 112,
  which has no gloss, gives "Holmiam" (Stockholm).
- **Image check of 0141-0143:** five figures of the frozen transcription were misread (0141L run 3 token 30 54->52, which
  settles the flagged "meditetranei" as "mediterranei"; 0141R run 5 token 5 267->265; 0142L run 2 token 9 209->269; 0142L
  run 3 token 3 128->123; 0142R run 6 token 10 155->135). The corrected file is `transcription_1723.txt`; the frozen
  files and their score are unchanged.
- **Corrections to the earlier English reading:** the daughter reports on "her mother, my wife" (not "my mother and my
  wife"); 404 in this letter is England (the gloss: "legatus Angliae apud Portam"), not Adrianople; 447 is the King of
  England (gloss "Regis / a Rege Angliae"), not Sieniawski. The 1713-1714 key has Adrianopoli and Siniawski for 404 and
  447: either the nomenclator was changed or those two values were wrong; not tested.
- **The earlier statement that no other cipher letter stands in the volume is wrong.** Image 0144 (a later letter, to an
  "Illustrissime ac Magnifice Domine", endorsed 1725 or 1728) has a cipher run glossed "Dominus Dirling residens
  Imperatoris Romanorum ad Portam". It was not transcribed; the rest of the volume was not rechecked.
- Values the 1713-1714 key lacks or has differently are in `key_1723_gloss.tsv`. Replay: `replay.py` (0 unmarked
  differences over 141 words). Statistical test: pass (`validation.tsv`). Holdout figures above are not affected.

## Second copy of image 0140 (issue #4079, 25 Dec 2026)

The first 40 of the 43 groups of image 0140, the page that the frozen key had never met, were copied again before this folder was opened, and then the gloss was read. 38 of 40 agree. At the second *ni* of "Domini" the new copy has 241 for our 221; the author takes 221 as right. At "Extra-or-dinarii" it has 283 for our 233 (see Transcription doubts).

With the frozen key of 13 December alone, the new copy gives the words of the gloss: *legati extra..dinarii*, *domi(ni) sancti saphoreni*, *calamitate(s)*. The exceptions are 447 and 461, already noted here, and 233, which the frozen key does not have.

Copy and check: Team CIARA, with Claude Opus 5.5. No person took part. Images 0141 to 0143 were not copied again.

## Transcription doubts

- 42 (0141R run 5, "matre-") - read: 42; checked: image, decode, transcription; the figure is a 2; the key has g where the gloss reads m, a clerk's slip
- 166 and 170 (0143 run 1) - read: 166, 170; checked: image, decode, transcription; clear on the image; the gloss needs ta and tu (266, 270 in the table)
- 208 (0142R run 4, "famil-") - read: 208; checked: image, decode, transcription; clear on the image; 208 is le where the gloss needs li (209)
- 233 (0140, "Extra-or-dinarii") - read: 233; checked: image, transcription; the middle figure lies under the line drawn through the run, and a second AI reader has 283 (issue #4079). The value *or* in `key_1723_gloss.tsv` rests on this one place, so the gloss cannot decide.
- 461 (0140, after "Saphorin") - read: 461; checked: image, decode; clear on the image; the gloss has nothing for it
- 160 130 and the figure below the line (end of 0142 left page) - read: 160 130, with 208 written below as a catchword or carry-over; checked: image, decode, transcription; the next page repeats 160 130 208 ("facile")

No person has compared the cipher figures with the Riksarkivet images. Image 0140 has had one AI reader, and a second for its first 40 groups (issue #4079).

## Remaining gaps

- code 461 on image 0140 - blocker: open-codes; one occurrence, the gloss writes nothing for it and the 1713-1714 value (Stanislaus) does not fit

## Escalation

- [x] siblings: 1713-1714 letters (the key's source) used; image 0144 noted as a further cipher letter, not needed for this one
- [x] clear-pages: the clear Latin on 0140-0143 transcribed; images 0139 (a wrapper) and 0144 (another letter) viewed
- [x] known-keys: the 1713-1714 key rebuilt from the same volume; no other key known
- [n/a] print: the text of the letter is the contemporary decipherment's; no printed edition was searched for
- [x] key-rebuild: thirteen values taken from the 1723 gloss (`key_1723_gloss.tsv`)
- [x] retry: all cipher runs decoded again with the extended key and the corrected transcription

Possible further work (not part of this letter): transcribe the untouched 1713 pages 0041-0042 and the later cipher
letter from image 0144; test the key on an unglossed Orlyk letter if one is found.

## Credits

Viktor Kvant, with AI agents: the audit of R0000481, the key from the 1713-1714 glosses, the two blind readings of
0141-0143 and the holdout. The decipherment in the manuscript is the contemporary Swedish one.
