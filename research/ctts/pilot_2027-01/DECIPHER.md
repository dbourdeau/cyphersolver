# Decipher a transcription (arms B, C, D)

`transcription.txt` is a transcription of twelve consecutive lines of a historical cipher: one manuscript line per row, signs
separated by spaces. Each code names the shape of a sign, never its meaning. `_` is a line without cipher. The transcription
may hold errors: wrong, missing or extra signs, one sign under two codes, two signs under one code. You have no image.

Do not open `targets/`, `docs/`, `research/`, the web, or any file outside your project folder, and do not try to identify the
document. You are not told the language or the system. You may write and run scripts. Stop after about 40 minutes of work.
Do not change `transcription.txt`. Save `decipherment.json`:

{"language": "...", "system": "...", "key": {"code": "value", ...}, "plaintext": ["line 1", ... 12 lines], "confidence": "..."}

Write `""` for a sign whose value you do not know. Do not present a guess as a reading.
