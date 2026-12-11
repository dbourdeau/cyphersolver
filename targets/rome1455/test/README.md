# Frozen tests and their inputs (record of work)

Everything here is text; no image or crop is included (DECODE records R5520, R5523, R5535, R5537, R5541; the images were
read at DECODE's resolution and stay there).

Order of work, 9 Dec 2026 (GMT stamps from DigiCert's RFC 3161 service; FreeTSA was returning HTTP 500 that day):
1. Blind transcription of R5523 (`R5523_blind.txt`, sign list `SIGNS.md`); `map_labels.py` carried Prabal Gupta's
   page-local labels to shapes (`shape_key_R5523.tsv`, `label_to_shape_R5523.tsv`, `alignment_R5523.txt`).
2. R5535, R5537: first transcription (`R5535_mine_v0.txt`, `R5537_mine_v0.txt`) and blind second transcription
   (`R5535_blind.txt`, `R5537_blind.txt`); differences settled on the image (`settle.py`, `SETTLEMENT_*.tsv`);
   settled files `R5535_settled.txt`, `R5537_settled.txt`.
3. `PROTOCOL.md` and the files above hashed in `MANIFEST.sha256`, stamped (`MANIFEST.tsq`, `MANIFEST.tsr`,
   11:13:27 GMT); then `transfer_test.py` run once: `RESULT_v1.json`, `decode_frozen_*.txt`.
4. R5520, R5541: two blind transcriptions (`*_blindA.txt`, `*_blindB.txt`; added signs `SIGNS_ADDED_A.md`,
   `SIGNS_ADDED_B.md`), differences decided on the image by a third blind reader (`settleAB_*_decisions.tsv`),
   `build_settled_AB.py` gives `R5520_settled.txt`, `R5541_settled.txt`. `PROTOCOL_ADDENDUM_R5520_R5541.md` and
   these files hashed in `MANIFEST_add1.sha256`, stamped (12:52:45 GMT); then `transfer_test_addendum.py` run once:
   `RESULT_add1.json`.
5. Reading (after both tests): `READING_first_reader.md`, then the readings `../reading_*.md`; `read_share.py` gives
   the letter shares by layer (`READ_SHARE.json`).

`python targets/rome1455/test/verify_freeze.py` (from the repository root) checks every frozen file against the two
manifests (the manifests name the files by their paths in the work folder; the script finds them here, and Prabal
Gupta's two files at `targets/sforza1598/outside_prabal-rje_2026-11-19/`), checks that `../transcription_*.txt` hold
the frozen settled lines, and prints the two stamps.

The test scripts are kept as they were run, with their work-folder paths, with one exception. The frozen
`transfer_test.py` (SHA-256 60193f14dd932f25186e065aa5519df78301cccb82fe94d8290e2b0fcbbb8288 in `MANIFEST.sha256` and
`MANIFEST_add1.sha256`) named its two corpus files by absolute paths on the machine where it ran. In the shipped copy
lines 7-8 (the `CORPUS` list) read them from `corpus/` next to the script instead; no other line differs.
`verify_freeze.py` checks the rest of the file against the SHA-256 of the frozen file with lines 7-8 removed
(c6ed6103e6739e8d1aefa6a5542de065f70539e0b2be877620622131b2579057).

The language model was built from two texts, with u/v and i/j merged: the Morosini 1588 plaintext already in this
repository (`targets/morosini1588/plaintext_by_record.txt`, SHA-256 19a3787d1e634a4f4d468242b85fb28ab176cdf9de47b36c0b1a945122b1c6c1)
and Manzoni's I promessi sposi, Project Gutenberg eBook 45334, plain text `pg45334.txt` (public domain; SHA-256
4cdd962f1910a49091b945eff4233798b8c13f74b011cee75a8cccc7467d3612), which is not shipped.

`python targets/rome1455/test/replay.py [--manzoni PATH]` (from the repository root) replays every step: it rebuilds the
work-folder layout in a temporary folder from the files here (with `reading2/`, the second reader's line-by-line
readings that `read_share.py` reads), copies in the Morosini text and Prabal Gupta's two files, takes the Manzoni text
from PATH or downloads it from Project Gutenberg, checks both SHA-256 values, runs `map_labels.py`, `settle.py`,
`build_settled_AB.py`, `transfer_test.py`, `transfer_test_addendum.py` and `read_share.py`, and compares the shape key,
the four settled transcriptions, `RESULT_v1.json`, `RESULT_add1.json`, `READ_SHARE.json` and the `decode_frozen_*.txt`
with the shipped files.

The repository's own check,
`python docs/_validate.py rome1455` on `../validation.tsv` (model it-cinquecento), gives a pass as well
(`outcome.validation` in `../profile.json`).
