# Sample plan for checks 3 and 4 (cold check of sartine1775), written 9 Dec 2026 before the checker opened the
# builder's alignment files (work/*alignment*, work/*table*) or any key file beyond its first five lines,
# and before reading the builder's decode of any line.

## Check 3: alignment of cipher groups to the period French (both pairs)
Sample (by position, fixed now):
- 24 Oct 1774 pair: every group of the cipher lines f100r.1 to f100r.14 (settled file S_1774-10-24_cipher.txt),
  aligned against the period decipherment f103r (settled with the helper's second transcription).
- 14 Aug 1775 pair: every group of the cipher lines at positions 61 to 70 (1-based, counting only cipher lines of
  settled/S_1775-08-14_cipher.txt, i.e. f155r.2 to f155r.11), aligned against ff. 158r-159v.
Method: the checker aligns these groups by hand, word by word, to the French, using only the cipher, the French and
internal consistency of repeated groups (any group of either pair may be consulted for consistency), WITHOUT the
builder's key or alignment. Each sample group gets a value, "null", or "unsure". Then, and only then, the values are
compared with key/key_full_v1.tsv (both pairs) and key/key_train_frozen.tsv. Reported: agreement over groups the
checker valued, list of every disagreement, settled by looking again at the French and the image.

## Check 4: target reading with witnessed values only
Sample A (random, fixed by seed): 25 cipher lines of settled/S_1775-06-26_all.txt drawn by
python random.Random(20261209).sample(labels, 25), labels = all cipher line labels in file order (CLEAR lines excluded).
Sample B (targeted, by rule): every cipher line whose builder decode (reading_decode_by_line.txt) contains any of
quatre, cent, mille, quarante, vingt, oreil, castej, ossun, plus the line before and after each.
For every line in A and B the checker transcribes the groups from the image itself (not from the builder's files),
then compares with the settled transcription, decodes with key/key_full_v1.tsv only (no context layer), and judges
the French: continuous sense, or fluent nonsense. For B, it says which letters of the numbers and names are spelled
by witnessed values, which by context values, and which are unknown.
