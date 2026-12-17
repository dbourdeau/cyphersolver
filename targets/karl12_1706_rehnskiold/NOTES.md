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

- 126 (0325 cipher line 2) - read: 126; checked: image, decode, transcription; the figures are clear; 126 is Weichsel in the 1703-1704 key and the sentence needs the army (116), so it is counted as a hole
- [1??] (end of the left page of 0326) - read: unread; checked: image, decode; heavy blot; the first figure looks like a 1, so the group may be a null (1-28) rather than the s (39) of "förfrisknings"; counted as a hole either way
- 59 (0326 right page, "honom") - read: 59; checked: image, decode, transcription; the clerk wrote t where o (58) is needed
- 31 (0326 right page, "underrättelse") - read: 31; checked: image, decode; the second figure is blotted; both blind readers wrote 30
- 1705 (0327 dateline) - read: 1705; checked: image, decode; written so in the clear dateline; 1706 is an inference from the decoded content

Limits: the cipher figures of 0325-0327 were read by two AI readers (522 of 523 tokens agree); no palaeographer or person
compared them with the scan. A reviewer opened image 0325, and on 15 December 2026 the write-up pass (Claude) viewed
0325-0327 and the places listed above; neither is a full figure-by-figure check.

## Remaining gaps

- the blot at the end of the left page of 0326 - blocker: illegible; one group under ink, no other image
- the word with 126 where the army is meant - blocker: needs-physical-access; the Riksregistraturet minute for January 1706 (not digitised) may show whether the draft read "arméen"

A digit-by-digit check of 0325-0327 by a person has not been made.

## Escalation

- [x] siblings: the key comes from the 1703-1704 letters in the same volume.
- [x] clear-pages: those autograph letters carry transcript sheets; they are the key's source.
- [x] known-keys: the 1703-1706 Karl XII system key from the same volume used; no other key known.
- [x] print: SOURCES.md argues that Carlson 1893 prints autographs only (not checked here); a web search found no edition
  or reading of this letter.
- [n/a] key-rebuild: every token with a legible figure already has a value; completing the null bands was done after the holdout and no second letter is at hand to test it on.
- [n/a] retry: nothing to retry; the two open places are a blot and a clerk's slip.

## Credits

Viktor Kvant (Precatio), with Gemini 4 agents: discovery in an unswept Riksarkivet volume, the two blind readings, the
key, the holdout, the reading and the translation. Riksarkivet images carry a Public Domain Mark.
