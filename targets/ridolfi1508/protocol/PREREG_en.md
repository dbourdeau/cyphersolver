# PREREG (English summary of the original French pre-registration)

The original is French, written and hashed on 19 Dec 2026 at 04:37 UTC before any key work:
SHA-256 40956e5c4da70dfbada12ecd5cc2b69dacbf055cc0997d84be0606f5cd64b6d4 (`PREREG.sha256`). It was hashed locally only and not published before the test.
The original is kept byte for byte as `PREREG.md`. This summary is faithful to it and adds nothing.

- Material: BNCF Ginori Conti 29.111. cc. 1r-2r = Ridolfi to Soderini, Blois, 25 Nov 1507, cipher with an interlinear decipherment in another hand (training pairs). cc. 3r-4v = Ridolfi to Soderini, Blois, 20 Jan 1508, cipher without gloss (target). Teca images 821-865 px wide.
- Split fixed in advance:
  A (training) = all glossed cipher lines of c. 1r and of c. 1v up to the clear passage "del venire il Re ad Lione".
  H (held out, with reference) = c. 1v, the final cipher block after "Circha lo scrivere sarò diligente", plus the cipher lines of c. 2r. Their gloss is transcribed only after the key is frozen; their cipher is transcribed before, and is not used to build the key.
  C (target, no reference) = cc. 3r-4v.
- Method: transcribe the cipher (sign labels) and the gloss of A; build the key by aligning signs with the gloss, on the model of the Florentine key VI/82, compared with `targets/machiavelli1510v134/key/KEY.tsv`; freeze the key by SHA-256 before opening the gloss of H.
- One measurement on H: mechanical decode, first value of each entry, unknown sign = '?'; normalisation: lower case, letters only, j>i, v>u, y>i, k>c, h dropped, double consonants reduced; character agreement = reference characters covered by difflib SequenceMatcher matching blocks / reference length. Controls: 200 keys made by permuting the clear values among the frozen key's entries (seed 11291), same decode, same metric. Pass: agreement >= 0.85 AND >= best control + 0.30. Word agreement reported, not decisive.
- C: decode with the frozen key, reading, list of sure / probable {x} / restored [x] / unread words. Secondary statistic (reported, not decisive): share of decoded words found in a lexicon drawn from the glosses, against the same 200 controls (not computed in the end).
- Departures declared in advance: the freeze does not leave the machine before the test (no push allowed); low resolution, sign confusions possible.

Freeze record: `GEL-1.sha256` (key, held-out cipher and legend hashed at 04:41 UTC; the held-out gloss, the result and the target transcription were added after the test).
