# Blind second copy of 1/30, page upright (27 Dec 2026)

A check on the transcription and reading of the 15 main lines and the signature line. It is a local check, not a registered
held-out test: nothing was posted to the registry issue and there is no outside timestamp.

- `SIGN_GUIDE.md`: what the copyist was given: shapes only, under scrambled codes, no letters, no language, no key.
- `PROTOCOL.md`, `score.py`, `reading_FROZEN.txt`, `codes_SECRET.txt`: rule, script, first reading and code table, fixed before the
  copy was made (`FREEZE.sha256`).
- `BLIND_COPY.txt`, `BLIND_NOTES.md`: the copy and the copyist's notes, as made (`BLIND_COPY.sha256`). Its L01-L15 are L03-L17
  of `transcription_1.30.txt`; its L16 runs over L18 and L19.
- `RESULT.txt`: 1005 of 1041 letters agree (0.9654); the 15 main lines alone, 983 of 1008; bar fixed beforehand, 0.90; best of
  1000 shuffled keys on the first five lines, 0.4156. To re-run: `python3 score.py BLIND_COPY.txt` from this folder.

Limits: first reader and copyist are both sessions of the same AI model (Claude Opus 5.6), so a shared misreading is possible. The
copyist knew that another reading existed, not what it said; its statement that it opened only its two task files and the image
was not checked. The heading, the foot, the large writing and the verso were not in the copy.
