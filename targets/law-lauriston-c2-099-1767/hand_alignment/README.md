Hand alignment of portion A and its test. Replay from this folder:
- `python3 -I derive_key.py aligned_A.txt ../T_086-087-089_glossed.txt K_hand_A.tsv`
- `python3 -I test_F5A.py K_hand_A.tsv ../verification/consolidation/inputs/F5A_A_train.txt ../verification/consolidation/inputs/F5A_B1_train.txt` (output: `test_F5A_A-B1.txt`)
- `python3 -I build_table.py` (writes `K_inde1766_hand.tsv`)

`FREEZE.sha256` was written before the test; its paths `hand/` and `ref/` are the working folders (`ref/` = `../T_086-087-089_glossed.txt`).
