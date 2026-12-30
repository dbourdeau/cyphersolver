# Letter from Dresden, 13 May 1771: a second pigpen key

Archiwum Państwowe w Łodzi, 39/592/0/1.4/142, scans 35-37 (Teki Wessla). To "Monseigneur"; the signature is not read. Polish with French passages. Cipher: 15 lines on scan 35, 9 on scan 36, none on scan 37.

**The text was already readable.** Every cipher line has its clear text, of the time, written under it. This folder adds the key and the transcription of the signs, not a new reading. No image is included. The work was done by AI agents (Claude Opus) for Brice Dudout, 30 December 2026; no person has checked it. The full account is in `../NOTES.md`, "30 Dec 2026".

| File | Content |
|---|---|
| `key.tsv` | the key |
| `mesure/consensus.tsv` | transcription used: sign kept when copies A and B agree, else `?` (5 places) |
| `transcriptions/A`, `B` | the two copies of the signs, with their doubts (notes in French) |
| `transcriptions/G1`, `G2` | two copies of the clear line; `mesure/clair_final.tsv` is the one used |
| `decryption.txt` | the key applied to the consensus, nothing corrected |
| `words.tsv` | the 201 words: signs against clear line |
| `reading.md`, `translation.md` | the text as sentences, and in English |
| `CRITERE.md`, `CRITERE-COMPLEMENT.md`, `SPEC-SIGNES.md` | criterion and notation, written before the test (in French) |
| `*.hash.txt` | SHA-256 lists made at each step; the images they name are not here |
| `mesure/cle_apprise_s35.tsv`, `cle_publiee.tsv`, `*.log` | learned key as frozen, key of 24 March, results |

`python3 scripts/replay.py` runs the frozen scripts again and compares; `python3 scripts/count_words.py` gives the word counts.
