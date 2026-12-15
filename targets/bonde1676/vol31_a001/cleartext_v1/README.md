# a001 clear text round the cipher (follow-up to #1779)

This is the clear (uncoded) Swedish text of Carl Bonde's letter to Bengt Oxenstierna, Paris 28 Jul/7 Aug 1676 (Riksarkivet, Allmänna Fredskongresser vol 31, PDF vol_31_01 pp.1-2), transcribed in full. It answers the question of what "therigenom" refers to. AI agents did the work for the contributor (Malcolm McBratney). **No person checked each character by hand.**

## Files
- `transcription_cleartext_a001.txt`: diplomatic transcription by the first reader (an AI agent). Original spelling is kept, expansions are in [ ], illegible text is [?], line breaks follow the manuscript, and cipher lines are `{CIPHER Rn}` (the cipher figures are in `../transcription/`). Doubts are listed at the end of the file.
- `translation_cleartext_a001.md`: English translation (AI-made), with a note on "therigenom".
- `blind_second_reading/input/`: the brief and image hashes given to an isolated blind reader (images only, no transcription).
- `blind_second_reading/reading/BLIND_READING_v1_0.txt`: the blind reading (Claude, model fable-5-2, 11 Dec 2026 00:09 UTC). `raw_output.txt` and `stderr.txt` in the same folder have no content of the reading. They come from an earlier failed attempt to launch the reader through the command-line client (authentication error). They are kept because the stamped manifest names them.
- `blind_second_reading/compare/`: the comparison and its script (`python3 -I compare_cleartext_v1_1.py FIRST SECOND`, standard library).
- `IMAGE_ACCESS.md`: where the images are and why they are not committed.
- `stamps_first_reader/` and `*/stamps/`: RFC 3161 Sectigo tokens (`MANIFEST.sectigo.tsr` on `MANIFEST.tsq`) and OpenTimestamps receipts (pending) for each manifest. FreeTSA returned HTTP 500 each time, so there are no FreeTSA tokens.

## Order of events (UTC, 11 Dec 2026, Sectigo token times)
1. 00:04:59: first reader's transcription, translation and image hashes (manifest 44972df9...).
2. 00:05:13: blind-reader input, made before the blind reading (manifest 593b97dd...).
3. 00:09:37: blind reading (manifest 4e1a3f66...).
4. 00:10:45: comparison (manifest b9c5d422...).

Neither transcription was changed after the comparison. The first reader's text stands as filed, and the differences are listed in the comparison.

## Agreement (characters, difflib alignment; see `blind_second_reading/compare/COMPARE_cleartext_v1_0.txt`)
- Sentences either side of the cipher (p.1 ll.5-11 and 15-17), as written: 636/657 (96.80%). Letters only: 517/535 (96.64%).
- Whole letter, as written: 2664/2761 (96.49%) of the first reader's characters and 2664/2769 (96.21%) of the second reader's.
- The largest single difference: the first reader has "Edert Excellentz" where the blind reader has "Eders" (15 times; count by grep). "Eders" is the usual period form, so the first reader is probably wrong there. Other differences of sense are p.1 l.8 "pru-/dence" against "per-/son", p.1 l.22 "ock" against "ey", and p.1 l.20 "tilgiordane" against "tilgedane". None of these touch the cipher sentence or its referent.

## What "therigenom" refers to
In the clear text, the King has trusted Oxenstierna's prudence with "ett sådant wichtigt wärck", the peace work at Nijmegen ("fredzwärck", l.4). There his experience "nu får åter ett fritt rum ... och hwadan hwar och een Hans May[estä]ts troyne undersåtare hafwer att" (cipher:) "esperera uti så swåre och farlige coniuncturer fäderneslandet kunna endast therigenom salueras". The next words are "Hwarföre som hela wälfärden ther på beroor" ("since the whole welfare rests on it").

So "therigenom" ("thereby") most likely means the Nijmegen peace work in Oxenstierna's hands. Both readers have "hwar och een" (l.11) and "Hwarföre som hela wälfärden ther på beroor" (ll.15-16). Our confidence is moderate to high. One word in l.4 before "fredzwärck" is not read with confidence by either reader.
