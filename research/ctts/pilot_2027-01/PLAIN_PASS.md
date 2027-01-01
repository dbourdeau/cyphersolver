# Plain pass (arm A): transcribe and decipher from the page alone

`images/` holds twelve consecutive lines of a historical cipher, three to a picture, in order (b01 to b04). A picture may also
show the edge of the line above or below: ignore it. Do not open `targets/`, `docs/`, `research/`, the web, or any file outside
your project folder, and do not try to identify the document.

1. Transcribe the twelve lines in a notation of your own: one code per sign, no spaces inside a code, signs separated by
   spaces, one manuscript line per row. Crop and enlarge. Leave out words in ordinary handwriting; if a line has no cipher
   signs, write `_`. Dots and strokes can be letters: give them codes. Save as `transcription.txt` (exactly 12 rows), and save
   after each picture.
2. Then decipher it. You are not told the language or the system. You may write and run scripts. Stop after about 40 minutes
   of work on this step. Save `decipherment.json`:
   {"language": "...", "system": "...", "key": {"code": "value", ...}, "plaintext": ["line 1", ... 12 lines], "confidence": "..."}
   Write `""` for a sign whose value you do not know. Do not present a guess as a reading.
