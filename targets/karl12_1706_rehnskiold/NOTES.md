# Karl XII and C. Piper to Gen. C. G. Rehnskiöld, Holovaza, 24 January 1705 [1706] (Riksarkivet A0069169, images 0325-0327)

Status: read (522 of 523 tokens decoded mechanically; 80 of 82 cipher words read, 97.6%, measured on words by the
contributor; the key recovered from adjacent plaintext; the frozen holdout missed its own bar)

Stockholm, Riksarkivet, volume `SE/RA/710002/-/7`, image series A0069169, images 0325-0327: a bare chancery dispatch of
Karl XII, countersigned C. Piper, to General Carl Gustaf Rehnskiöld, in the Swedish 1703-1706 royal two-digit letter
system. Contributed by Viktor Kvant (GitHub Precatio, with Gemini 4 agents), PR #2193, 13 Dec 2026. No images are
published here. Files: `README.md` (the contributor's account), `SOURCES.md`, `reading.md`, `translation.md`.

## Date

The page says 1705. The letter says the army has marched past Grodno and shut a large part of the Russian infantry in
the town; the contributor reads this as 24 January 1706 with a January new-year slip, ten days before Fraustadt
(3 February 1706). The Swedish army crossed the Neman on 13 January 1706 and blockaded Grodno in January-March 1706, which
fits; in January 1705 it was far away. This is an inference from content. The profile and pages keep "1705 [1706]". A
pencil note in the top margin of the page reads "1705 / Jan. 24".

## Key and its test

- Cipher: 1-to-1 numeric letters (29-60, 24 Swedish letters, with marks for ä, å, ö), a few 3-digit nomenclator codes
  (113 Warschau, 116 armé, 118 Thorn, 122 fältherren, 124 Saxer, 126 Weichsel) and nulls drawn from 1-28 and 61-99.
- Key: taken from the deciphered autograph letters of 1703-1704 earlier in the same volume (images 0257-0299; 740+
  aligned tokens, 0 mismatches): key recovered based on adjacent plaintext. `key_karl12_rehnskiold_1703_1706.tsv`.
- Replay: `verify_replay.py` reproduces 522 of 523 tokens (424 letters, 22 diacritics, 76 null-band tokens, 1 blotted).
- Frozen holdout (RFC 3161 stamp 16:22:53 GMT, measured 16:22:58): coverage 0.8451, lex 0.2288, best of 200 shuffled
  controls 0.0517, z 23.24, 0 of 200; verdict NOT VALIDATED against its own bar of 0.45. The key is far from random but
  the bar was missed. The contributor's reason (the frozen key holds only the 11 witnessed nulls, and 15.5% of the tokens
  are unwitnessed nulls in 1-28 and 61-99 that split words; the 76 null-band tokens, 14.5%, are exactly that assumption)
  is plausible and was given after the result. The stamp shows the key and the holdout transcription did not change
  after it; it does not show that the two readers were isolated or that the key was built without sight of 0325-0326.
  Both readers and the key builders were AI sessions; there are no logs.
- Statistical validation (`docs/_validate.py`, sv-modern): pass (522 tokens, reading -2.974, random keys -7.102,
  z 6.6; shuffled refit z 14.5).
- Counts used: words (80 of 82 cipher words read, 97.6%, the contributor's count); the 522 of 523 is tokens.

## Transcription doubts

- P1 line 2, `126` (Weichsel) in "wi med [126] äre komne": almost certainly a slip for 116 (armé); counted as a hole.
- P2 line 14, a dark blot between förfriskning and qwarter hides the s; counted as a hole (`[1??]`).
- P3 line 9, `59` for `58` in "honom": a slip of the clerk, read as written.
- P3 line 13, the heavily blotted 7th group of "underrättelse" (30 or 31).
- The year 1705 on image 0327 (see Date).
- Limits: the transcription is two AI readers (522 of 523 tokens agree); no palaeographer or person compared the digits
  with the scan. A reviewer opened image 0325 and found the royal title, the salutation and the first cipher line as
  transcribed.

## Remaining gaps

- the blot and the slip 126 for 116 - blocker: needs-physical-access; the Riksregistraturet minute for January 1706
  (not digitised) may show whether the draft read "arméen"
- an independent digit check of 0325-0327 by a person - blocker: needs-physical-access; none made

## Escalation

- [x] siblings: the key comes from the 1703-1704 letters in the same volume.
- [x] clear-pages: those autograph letters carry transcript sheets; they are the key's source.
- [x] known-keys: the 1703-1706 Karl XII system key from the same volume used; no other key known.
- [x] print: SOURCES.md argues that Carlson 1893 prints autographs only (not checked here); a web search found no edition
  or reading of this letter.
- [ ] key-rebuild: a key with the unwitnessed nulls completed has not been tested on a second frozen page.
- [ ] retry: not done after a rebuild.

## Credits

Viktor Kvant (Precatio), with Gemini 4 agents: discovery in an unswept Riksarkivet volume, the two blind readings, the
key, the holdout, the reading and the translation. Riksarkivet images carry a Public Domain Mark.
