# becker1865: contributor's files (Brice Dudout, with Claude Opus 5.5 agents)

- `PREREG.md` (French) and `PREREG.sha256`: pre-registration, hashed on 30 Nov 2026 10:27:59 CET before any blind
  transcription, frequency count or key.
- `TRANSCR-A2.txt`, `TRANSCR-B2.txt`: the two blind transcriptions (second pass, with the o-groups), before arbitration;
  `[x/y]` marks a sign the transcriber could not decide.
- `decode.py`: applies the frozen key to the frozen transcription; its output is `decryption_v1.txt` (unedited).
- `transcription_v2.txt`: the frozen transcription with one sign changed (R07, T -> t) after a blind re-reading on
  1 Dec 2026, outside the freeze (NOTES.md); `decryption_v2.txt`: its unedited decode (`decode.py transcription_v2.txt`).
- `reading.md`: the reading (German); `translation.md`: English translation, notation, context and the words that are not sure.

The frozen files of the held-out test are in `../verification/`, copied unchanged from the contributor's freeze
(`shasum -a 256 -c MANIFEST_v1.sha256` passes there). No image or derivative of the photographs is included.
