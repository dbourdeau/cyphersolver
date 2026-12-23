# Checks

`frozen/` holds the files as they were hashed (in French): the plan (`PROTOCOLE.md`), the glosses paired with the numbers (`gloses.tsv`), the key (`key_frozen.tsv`) and the two scripts. `GEL-SHA256.txt` gives their hashes and the time, 22 Dec 2026, 23:23 UTC. The time is ours only.

**Order.** The key was made from the glosses of DCXXI.4.419.1, 4.353.1 and 4.373.1. The plan was hashed. Two agents then copied the numbers of the held-out letters from the scans, each without the key, the glosses or the other's copy. The key was applied once. The slips of names filed with the letters were compared after that.

**Test.** Mean score of Spanish letter triples (Archivo Santander XIV, 1918), against 1,000 keys with the same letters shuffled among the same cells. Pass: above all 1,000, and at least 95% of the groups in the key.

| Held-out letters | Groups | In the key | Score | Best of 1,000 | Median | Result |
|---|---|---|---|---|---|---|
| 5.475.2 and 7.649.1 (main) | 244 | 239 (98.0%) | -2.920 | -3.859 | -4.709 | pass |
| 4.341.2 and 4.358.2 (second) | 106 | 106 | -2.724 | -3.769 | -4.482 | pass |

To run it again: `python3 mesure.py key_frozen.tsv <santander14.txt> runs_mesure.tsv 5.475 7.649`. The book is not in this folder: https://archive.org/details/archivosantander14bogo, file `_djvu.txt`, SHA-256 in `GEL-SHA256.txt`.

**4.362.1 was left out of the test.** The plan took its page 1 for the letter; it is the slip. The letter (page 2) was read afterwards.

**Copies of the numbers.** Held-out letters: 351 groups, one difference (5.475.2, third group of *Zaragoza*, cut off on the right; left open). Glossed letters: 268 groups, a blind copy agrees with ours. 4.362.1: 52 groups, a blind copy agrees with ours. One blind copyist saw the faint pencil letters on 4.341.2 and the lists of names while copying, and says so.

All copyists are the same model. No person has checked anything.
