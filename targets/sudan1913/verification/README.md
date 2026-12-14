# Replay the December 6 comparison

Run `python3 -I -B key_test.py` from this directory in a copy of the target. It writes `results.json` and prints the transcript recorded in `run.txt`. This reproduces the May training and held-apart scores as well as the later failed transfer. Run `shasum -a 256 -c SHA256SUMS` to verify the original archived files.

The archived [notes](FINDINGS.md) also describe a February 1914 word search. The original search script expects the Cobham corpus at a path from its original working folder. Run `python3 -I -B replay_legacy_word_search.py` in the repository to supply the existing `targets/cobham1588/wordfreq.tsv` and rebuild the preserved 3,000-state result in a temporary folder. Use `--wordfreq` to pass that file explicitly in a detached copy. The 8,000-state padding output is retained as an archival result. The May key recovery and reading counts depend on neither search.
