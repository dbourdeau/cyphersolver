# marinus1641 / dudout: the letter of 20 April 1637

Frozen files of one measure, kept byte for byte (hashes in `GEL_SHA256.txt`; the protocol is in French).

- `PROTOCOLE.md`: the rule. The key had to beat 200 random letter orders on the same mod-23 grid, with z >= 4.
- `transcription_aveugle.tsv`: first choices of a blind reader (an AI sub-agent that saw neither key nor clear text). This is what was measured, uncorrected.
- `transcription_retenue.tsv`, named in the hashes, is not included (its trailing tabs fail `git diff --check`): it is the transcription kept, not measured, and its groups are those of `../transcription_1637.txt`. Without it `mesure.py` prints the measure, then stops on its last line.
- `mesure.py`, `mesure_sortie.txt`: script and output. Key -3.043 per letter; controls -5.563 +- 0.599, best -4.246; z = 4.21.
- The key copy named in the hashes is `../key.tsv`, the same bytes (sha256 `29ecff37...`). To rerun, copy it here as `key_marinus1641_origin-main.tsv` and give the script a folder with DBNL pages 0119, 0130 and 0139 of Grotius, Briefwisseling vol. 8 (the Latin model text, not included).

Limits. Words had been recognised by eye with this key before the protocol was frozen. The freeze is local: the hashes were not posted anywhere before the run. No person has checked the reading.
