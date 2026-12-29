# Despatch No. 5 of 13 July 1797: the 23 holes beside the ministry's draft

Written 30 December 2026. Nothing outside this folder is changed: not the key, the reading, `profile.json` or `NOTES.md`.

**Question for the maintainers.** Does the draft count as "a clear copy of the same message" (Daniel Bourdeau, issue #4889)? If it does, the text stands at 442 of 444 cipher words. If it does not, it stays at 421.

| | words | holes | share |
|---|---|---|---|
| by the key alone (`strict_share.py`, unchanged; single-use values counted as before) | 421 of 444 | 23 | 0.948 |
| with the draft | 442 of 444 | 2 | 0.995 |
| sure words only (values used twice or more) | 298 of 444 | | 0.671 |

**For the draft.** It has the number, the date and the addressee of the despatch, and the note "à chiffrer" in the margin. The words before and after every hole are the same in the groups, in the same order (`holes.tsv`). Andrew Beling's test, planned before the draft was read, found 36 of 43 predictions right on the last 85 groups (shuffled keys: 18 at most).

**Against it.**
- It is the minute, not a copy of what was sent. One clause of it ("est arrivé à Paris, il y a quinze jours: Il") has no groups, and one word was changed (*facilité* in the draft, *utilité* in the groups).
- The key was built from this draft. The new figure therefore says that the draft covers the text; it is no evidence for the key. The figure of the key alone has to stay beside it.
- Three numbers behind some of the holes (526, 571, 1126) stand for different draft words at different places. There the draft gives the word, and the number does not confirm it. Number 571, for example, stands once in *serait* and once for *général*.

**The two that stay holes.** *facilité*: the draft is overwritten and the groups have another word. *consulaires*: the last letter is lost in the binding of the draft.

The list of holes comes from the script. The draft was used in its transcription in this repository (`../beling2026/transcriptions/`); we did not open the image, and the work was not blind.

`python3 -I count.py --check` repeats the table.

Credits: the draft was found and transcribed by Andrew Beling, who also built the key; the groups were transcribed by Michael Brackx. Count by AI agents for Brice Dudout; no person has checked it.
