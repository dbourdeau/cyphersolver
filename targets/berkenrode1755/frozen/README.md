# berkenrode1755: the written rules, hashes and results of the key tests (25 and 27 Dec 2026)

Copied unchanged, 27 Dec 2026, from the project's working folders, so that the held-out figure in `../NOTES.md` can be
checked. Every file named in a hash list here still has its recorded SHA-256. The folder holds our own text only: no
image. Paths inside the files are those of the working folder; the layout here keeps them (run from this folder).
This README is the only file written after the tests.

## The test on 8 Aug 1756 (75 of 87)
- Rules: `PROTOCOL_A2_test.md` and `PROTOCOL_A2_addendum.md`; `DISCLOSURE_11787_seen_before_A2.md` (what was seen first).
- Hashes: `HASHES_A2_test.txt`, in three steps: rules, script, keys and the settled cipher transcription; then the two
  decodes, before the clerk's copy was opened; then the copy (`transcripts/A2_clear_11787.txt` and `_closing.txt`),
  before the decodes were opened. Check: `grep -v '^#' HASHES_A2_test.txt | grep -v EST | grep -v '\.\./' | shasum -a 256 -c`.
  The last line of that file hashes the list of image checksums in the working folder; that list is here as
  `raw_images_11787_SHA256SUMS.txt` (same SHA-256, 607b635d...; the images themselves are not here).
- Script and keys: `code/a2_test.py` (the checked version; `code/a2_test_before_check.py` is the builder's version),
  `code/build_key_b2b3.py`, `keys/K_B2_v2.tsv`, `keys/K_B2B3.tsv`, `keys/B3_words_from_alignment.tsv`.
- Result: `check/A2_RESULT.md`, outputs `check/A2_compare_*.txt`, the rules check `check/A2_RULES_CHECK.md`.
- Rerun: `python3 code/a2_test.py compare keys/K_B2B3.tsv transcripts/A2_settled.txt transcripts/A2_clear_11787.txt`
  prints "tested 87, matched 75 = 86.2%; controls mean 30.9%, max 40.2%" on its first line (rerun 27 Dec 2026, same
  figures; `decode` gives `decodes/A2_K_B2B3.tsv` byte for byte).

## The frozen key and the check on 19 Oct 1755
- `PROTOCOL_A1_test.md`, `HASHES_A1.txt` (key `keys/K_A1.tsv` frozen before 19 Oct 1755 was decoded; its 380 values
  are those of `../key.tsv`), `code/a1_check.py`, `transcripts/A1_settled.txt`, `decodes/A1_K_A1.tsv`,
  `check/A1check_result.txt`, `check/A1_CHECK.md`.

## The code books
- `PROTOCOL_key_test.md` and `PROTOCOL_key_test_part2.md` with `PROTOCOL_key_test.sha256` and `PROTOCOL_part2.sha256`
  (their paths begin `output/berkenrode1755_2026-12-25/`, the working folder; from here check with
  `shasum -a 256 PROTOCOL_key_test.md PROTOCOL_key_test_part2.md keys/K_B2.tsv`). Part 2 holds the books 1240-1262 and
  1246, and the earlier test on 12 Feb 1756 that failed (58.1%) and stands.
- `PROTOCOL_books_1263_1266.md`, `PROTOCOL_books_1263_1266.sha256` and `BOOKS_1263_1266_RESULT.md`: the undated books
  1263-1266, 27 Dec 2026; none passes step 0.

The time stamps in the hash lists are local; no outside time stamp was taken.
