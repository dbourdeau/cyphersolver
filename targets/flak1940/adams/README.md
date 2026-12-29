# flak1940/adams: the keys of 3 May 1940 (issue #4904)

Sent by Bryce Adams on 29 Dec 2026 (https://github.com/dbourdeau/cyphersolver/issues/4904, CC BY 4.0, code MIT). The message, in
five parts on frames 1100-1105, had been tried without a key by Jacob Houtrouw (twice) and Harumi-Matsuba. Its text is on
the reel in clear (frame 1099), so what is new is the pair of keys.

| File | Content |
|---|---|
| `keys.txt` | the two keys, 25 and 29 columns |
| `1940-05-03_transcription.txt`, `_decryption.txt`, `_reading.md`, `_translation.md` | the texts |
| `check.py` | the project's check |

By the issue: known-plaintext search with frame 1099 as the crib, the second key first. Earlier searches stopped at a local best
where the long columns of the 29-column grid were right and the others stood in three separate runs; moving whole blocks of
columns joined the runs, in 4 of 4 random starts. Scan reading, code and checks with Antigravity (Gemini), directed and checked by
Bryce Adams.

## What the project checked (29 Dec 2026)

- `check.py` and a separate decoder give the contributor's five decryptions letter for letter (902 letters).
- Four letters do not make their words: AGT, STRIG and IDT in part 3, SEHWARZWALD in part 5. The first three stand on the sheet as
  transcribed (frame 1103 seen); the fourth (frame 1105) was not looked at.
- Frame 1103 (part 3) agrees with the transcription in 179 of 179 letters. Frame 1099, the clear copy, has the text of the reading
  and the strokes where the parts divide.
- 30 frequent German trigrams: 101 with the real keys, at most 21 for 300 shuffled pairs.

Not checked: frames 1100-1102, 1104 and 1105 against the transcription; the search itself was not repeated. No person has compared
the transcription for the project.
