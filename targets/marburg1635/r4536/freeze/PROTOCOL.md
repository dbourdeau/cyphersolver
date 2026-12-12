# Frozen comparison: is HStAM 4 d Nr. 1218, image 0248 (DECODE R4536) a copy of the cipher of R4500 (targets/marburg1635), with a period decipherment?

Written 12 Dec 2026 by an AI agent (Claude Opus 5.5) before the blind transcriptions of image 0248 were compared with the repository's transcription of R4500 (`targets/marburg1635/cipher_tokens.txt`).

## Material and exposure
- Image 0248 of HStAM 4 d Nr. 1218 (Arcinsys hstam_4_d_nr_1218_0248.jpg; DECODE R4536, "Decrypted", cleartext French, plaintext German): 17 cipher lines with a German letter-by-letter decipherment written above each, an alphabet with cipher signs at the foot, and a French marginal note.
- Two blind AI readers (R1, R2; Claude Opus 5.5) transcribed the page one after the other (`inputs/`), each seeing only the strips.
- Exposure: the building agent looked at the top lines of 0248 and saw that its first cipher line resembles R4500's line 1 ("1 7 6 A 5 0 1 W F ..."), and saw the end of the gloss ("... ermangelen mochte") which is also the end of R4500's reading. No token-level comparison had been run.

## Test (`compare.py`, run once: `python3 -I compare.py inputs/cipher_R1.txt inputs/cipher_R2.txt inputs/R4500_cipher_tokens_upstream.txt 1000`)
- Each reader's cipher signs, normalised (d-shaped variants = F; joined two-digit groups split into digits; marks dropped), are aligned globally with R4500's signs (upstream "12" split into 1 2). Identity = matched signs / R4500's signs.
- Null: the same reader's signs shuffled, 1,000 times.
- **Pass mark, fixed now: identity at least 0.70 for both readers AND above every shuffled sequence.** A pass says image 0248 carries the same cipher text as R4500.
- Afterwards, reported but not part of the pass mark: the period alphabet against the upstream key (value by value), and what the period decipherment gives for R4500 lines 1-7, which the upstream target leaves "decoded, not read".
