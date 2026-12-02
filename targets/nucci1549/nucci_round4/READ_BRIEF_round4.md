# Reading brief, Nucci round 4 (29 Nov 2026): the clear decipherment 401 c. 178

You are reader R. Your only job: read and transcribe the clear Italian text (a decipherment of the 1550s written in a chancery hand) on two page images, as exactly as you can. Nothing goes on the web: no downloads, no helper agents of your own.

Images (2000 x 2829 px, Archivio di Stato di Firenze, Mediceo del Principato 401, read-only), in
`/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/asf_2026-11-28/`.
Open ONLY `ua989_c178R.jpg` and `ua989_c178V.jpg`. **Never open ua989_c177R.jpg or ua989_c177V.jpg** (the figure pages), any other image, or any file in the `output/florence_ciphers_2026-11-28/` folders except the two listed below. Do not open any transcription, table or decode.

Format: follow the conventions in the header and the first 12 lines of `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/nucci_round3/slip_395_131r_reading_full.txt` (open only the first 15 lines of that file):
- one output line per manuscript line, in order, 178r first and then 178v (mark the page change with a line `# --- 178v ---`). If 178v is blank or only a docket, say so in a `#` line and copy any docket in a `#` line;
- abbreviations expanded in square brackets, e.g. `V[ostra] Ecc[ellenti]a`, `Imb[asciato]re`, `S[ua] M[aes]ta`; keep the writer's spelling (do not modernise: keep z/c, single and double consonants as written);
- a doubtful word gets `(?)` right after it; an unreadable word is `[...]`; struck words are left out, with a `#` note;
- a heading, address, date or anything written in another hand or ink goes in a `#` line, not in the text lines.

Cropping: `zsh "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/scripts/crop.sh" SRC OUT x0 y0 x1 y1` (pixel box in the 2000 px image, uses macOS sips), then `sips --resampleWidth 1600 OUT --out OUT` to enlarge. Work in strips of two or three lines. Crops go in `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/nucci_round4/reader_crops/`.

Output: `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/nucci_round4/reading_401_178.txt`. Start it with `#` header lines: who read it (Claude Opus 5.5, reader R), date and time (Eastern), the images used, and that you never opened 177r or 177v or any decode. Report back (under 150 words) with the line counts per page, how sure you are, and any lines you found hard.
