# Repeating the held-out test on R4946

`MANIFEST.sha256` gives the names the files had in our working folder. Here they are filed as:

| Name in the manifest | File in `heldout_R4946/` |
|---|---|
| `key.tsv` | `key_frozen.tsv` |
| `transcription_A.txt` | `transcription_frozen.txt` |
| `scripts/heldout.py` | `heldout.py` |
| `scripts/common.py` | `common_frozen.py` |
| `freeze/PLAN.md` | `PLAN.md` |
| `work/train.txt` | not filed; rebuilt by the script below |

`train.txt` is the running text of a modern edition with its editor's notes (*Régi magyar levelestár*, ed. Emil Hargittay, Hungarian Electronic Library 06208), so it is not copied here. `solver/buildlm.py` rebuilds it byte for byte from the public file. `common_frozen.py` is the stamped copy, unchanged, so one line keeps a folder path of our machine; the test does not use that line.

Unpack https://mek.oszk.hu/06200/06208/06208html.zip into a folder, then, from the repository root:

```
sh targets/ebeni1662/verification/heldout_R4946/repeat.sh FOLDER
```

It lays the files out under their manifest names in a temporary folder, runs `sha256sum -c` (six files OK), then runs the test, which should print the line in `RESULT.txt`. It needs Python 3 with numpy. Without FOLDER it checks the five filed files only.
