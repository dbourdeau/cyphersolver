# Files for the memorial of 6 April 1676

- `PREREG_fr.md`: rule, written before the transcription and the decode (02:51 UTC, 23 December 2026).
- `cipher_frozen.txt`: transcription hashed before the decode (sha256 8065e1e6...). Page lines are numbered one too high from "29" on; `../../1676-04-06/transcription.txt` keeps those labels.
- `blind_transcription.txt`: second transcription, by an agent who saw neither the key nor the first copy. 476 of 478 groups agree.
- `measure.py`, `measure_output_2.txt`: letter-trigram score of the decode, true key against 200 shuffled keys. Corpus: the 48 Spanish readings of this repository listed in `es_files.txt`, 136,310 letters. The first run used by mistake a 1,505-letter file that was not a Spanish corpus (true key -9.5047, best shuffled key -9.5388). The second run is the one that counts. The decode was already known at both runs; key and transcription were not changed.
- `clear_copy_*`: the clear copy found afterwards, transcribed twice.

To rerun the score, put the 48 files end to end and give that file to `measure.py`, with `key_v2_frozen.json` and `cipher_frozen.txt` (as `cipher_A.txt`) in the same folder.
