# Reserved held-out pages for the ciphertext-only extension (option c). NOT transcribed. Do not open at full size before the method is frozen.
# Chosen from thumbnails only (later-1789 code, 1790 volume), spread across the year, none used before.
- ZbPop 14 scan 30 (right page; Jan 1790)
- ZbPop 14 scan 86 (right page; spring 1790)
- ZbPop 14 scan 140 (right page; autumn 1790)
- ZbPop 14 scan 188 (right page; Jan 1791)
Reserve (if one proves to be clear text or another code): ZbPop 14 scan 63.
Hashes: raw/hashes_13_14_19_21.txt (unit 14).

# Method (draft, not frozen)
Input: key = adjudicated corrected key (v5, after the 3/5 adjudication), using ONLY values with >= 2 agreeing contexts (S/P) as fixed.
Training text: bare later-code pages of ZbPop 13 (379-428) and 14 (1-214), excluding the reserved pages and their neighbours (+-1 scan).
Step 1 transcribe the training pages under the tick rule (5 = 3-body + detached tick top right) with subscripts and underlines.
Step 2 for each unknown or single-context code c with >= 3 occurrences, score every candidate value v from a closed list
  (French function words, punctuation, common syllables from the aligned plaintext of ZbPop 423) by summed log-probability of the
  French bigram/trigram windows around each occurrence, using a word/syllable n-gram model trained on: (a) the aligned 1789 plaintext
  (decipherments of the time) and (b) cs/lang 'fr' 18th-century letters model if available, else Gutenberg French prose; state the model.
Step 3 accept v only if it wins in >= 2 different occurrences with margin >= 2 nats over the runner-up; homophony allowed.
Step 4 iterate twice; then FREEZE key + method + scoring rules (FREEZE_v6.txt).
Step 5 transcribe the reserved pages, decode once, score by scorer C (order-sensitive, objective) and by sense (R4), report
  own-recovery (adjacent plaintext) vs ciphertext-only-extension share per S group; controls: 5,000 key shuffles and ciphertext shuffles,
  seeds 20261112 and 7. 65% line binds.
