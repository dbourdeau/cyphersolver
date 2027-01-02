# Stamps and tests

Times are of 2 January 2027, GMT, by the free time server FreeTSA. Each folder has a `MANIFEST.sha256` with the hashes of its files; `m.tsr` is the signed answer of the server for the hash of that manifest. To see it: `openssl ts -reply -in m.tsr -text`.

| Folder | Stamped | What it fixes |
|---|---|---|
| `key_stamp_0700/` | 07:00:13 | the two tables and the civil ring before any held-back telegram had been opened, with the prediction. `T2b.txt` is the same file as `T2c.txt` below |
| `heldback_list/` | 11:15:48 | the lot: which telegrams are held back from every later change of the key |
| `key_stamp/` | 13:04:25 | the two tables as used here (`T1c.txt`, `T2c.txt` = `../key.tsv`) and the numbers of the held-back telegrams |
| `readings_stamp/` | 13:11:06 | the readings of all telegrams known then, before clear copies and books were opened for comparison (which clear copies had been on the screen earlier is said in the civil folder) |

Between 07:00:13 and 13:04:25 seven values were added to table 1 and none to table 2. `key_stamp/README.md` names them.

Left out: `FOR_SECOND_COPY.tsv`, named in the manifest of the lot, because it holds only paths on our own machine. Of the manifest of 07:00, `SET.tsv` (our list of search results, most of them not worked) and three trial scripts (`joint.py`, `loo.py`, `run2.py`).

**Changed after the last stamp.** One word in f0170_im114 (*Cara* to *para*) and three numbers in f0170_im437. After the last check of the copies more numbers were marked doubtful, and a few clear words were corrected or marked (f8662_im924, f8662_im926, f8662_im940, f9354_im295). The ends of f0170_im485 and f0170_im492 were added from pages opened later; so were some clear words at the ends of telegrams. The key was not changed.

- `count.py`, `count.txt`: the one count of the folder and its parts.
- `heading_test.py`, `heading_test.txt`: the heading against all other positions and against shuffled numbers.

In the files of the stamped folders C stands for ch, L for ll and ~ for ñ.
