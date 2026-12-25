# The clear letters of N° 43, 45 and 65, found on 23 December 2026

Files in French, as written during the work.

- `ECART-0.md`: held-out pieces chosen on their numbers, before any neighbouring view was opened (20:40 CET). It also covers the other folders checked the same evening.
- `PREREG-BONNAC-3.md` (20:50 CET), `test_v2.py`: rule and script, hashed before the clear letters were copied. The hashes are local only; nothing was registered or timestamped by a third party.
- `copy-A/`, `copy-B/`: two independent copies of the three clear letters, by agents that saw neither the cipher nor the table and returned only hashes.
- `RESULTAT-BONNAC-3.txt`: the single run (20:52:55 CET).
- `HASHES.txt`: SHA-256 of all these files. `key.tsv` and the three `transcription_*.txt` used are those of the folder above, as they stood on 23 December 2026.

One group was corrected in each of `../transcription_n65.txt` and `../transcription_n45.txt` on 24 December 2026 (see `NOTES.md`). To replay the published figures, use the frozen copies, which have the old groups: `../validation/src/sans-clair/CHIFFRE-5178-P6-v0332-v0333.txt` (N° 65) and `../validation/src/sans-clair-hd/CHIFFRE-5178-P2-HD.txt` (N° 45).

From this folder: `python3 -I -B test_v2.py ../key.tsv ../validation/src/sans-clair/CHIFFRE-5178-P6-v0332-v0333.txt copy-A/L25DEC.txt copy-A/L4SEPT.txt copy-A/L28AOUT.txt`
