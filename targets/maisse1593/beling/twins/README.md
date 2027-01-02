# The second encipherments, ff. 404-405 and 412-413, and the word count of 1 January 2027

Andrew Beling, with AI agents. The leaves are on Gallica, BnF fr. 16093, canvases 455, 456 and 463 to 465 (`btv1b90074656`).

Both letters were enciphered twice, once for each road. ff. 404r-405r is the letter of 8 Feb 1593 (also f. 406), ff. 412r-413r the letter of 27/28 Apr 1593
(also ff. 410-411). The signs are chosen anew each time, so a slip or a blot on one leaf does not stand on the other.

| file | what |
|---|---|
| `404r_404v.tsv`, `405r_412r_412v.tsv`, `412v_413r.tsv` | the cipher lines read by three readers who had only the sign catalogue (`../catalogue/`), no key and no text. Unchanged since |
| `398r.tsv` | a third letter, f. 398r (Chartres, 29 Jan 1593), read the same way; first used as a test, and since 2 January 2027 one of the two blind copies of that page (`../january/`) |
| `legend_A.md` ... `legend_D.md` | what each reader wrote about doubtful shapes |
| `freeze/` | hashes, the two test plans (the one for f. 398r says no text of it was known; it is in print, *Lettres missives* III, pp. 719-722, which had not been opened) and the first lists of new values, each written before the step it guards. The times are our own record |
| `shape_splits.tsv` | places where a sign got a finer name after all eight leaves were laid side by side (86 looked at by a second agent: 83 kept, 3 withdrawn; some more were added on its remarks) |
| `key_added.tsv` | 25 sign names with their values, added to the key. They stand for 19 signs: six signs have two names, because two readers named them differently. T = printed by Tomokiyo for that shape (3 signs), C = taken from the copies (16) |
| `short_run.tsv` | the ten cipher words inside the clear part of the February letter |
| `judged.tsv`, `own_wording.tsv`, `leaf_words.tsv` | the clerk's spellings, and the places where the leaves have other words than the copy, in full or with letters missing |

Run from `beling/`: `python3 -I scripts/two_witness.py` (count), `python3 -I scripts/make_reading.py` (the running text), `python3 -B scripts/test_twins.py` (the two tests; it takes 40 shuffled keys for the first one, best 0.347; the run of 1 January with 200 keys gave 0.361).

**What rests on the copy.** The same rule without the 16 values taken from the copy gives 1,781 of 1,940 words (91.8%), so 87 of the 1,868 rest on values read off
the copy for these same lines. (The third agent, counting the words of the copy, made it 69 where we had 84; it took every word of another wording as read, we only those the signs still spell.) Without any value or finer
name of 1 January it is 1,770 (91.2%); first leaf alone 1,652 (85.2%), second alone 1,693 (87.3%).

**Sign `4`.** The key keeps Tomokiyo's *q*. No leaf confirms it: of the 12 places with that name, 8 want *a* (the cross `+`; the readers wrote `4|+` at four of them), and
the other four want *g* (the 4 of a `24`), *d*, *l* and *il*. No word of the count rests on it. Not settled.

**How a word is counted.** It is read when one of the two leaves gives every letter of it by the key. One letter missing on both leaves makes it a hole.
The words counted are those on the leaves, not those of the copy: in the places of `own_wording.tsv` and `leaf_words.tsv` the words of our text are counted. The last column of
`../results/two_witness_words.tsv` shows it word by word. The two January letters (`../january/`) are counted in the same way.

**How it was checked.** A second agent looked at the 86 renamed places, at 80 words drawn at random and at every row of the two tables. It rejected 24 rows of our
first table and disagreed on 3 of the 80 words; all of this was taken over, and the count went from 1,852 of 1,914 to 1,842 of 1,912. A second round (57 rows, 20 fresh words) found two more errors: 1,841.
A third agent, which had seen none of this, then read 24 lines blind (961 of 995 signs as filed) and counted with its own script: 1,842 of 1,912. It also found that the ten
cipher words inside the clear part were not counted. They are now: 1,851 of 1,922.
All these figures were counts over the words of the copy. Over the words of the leaves it is 1,868 of 1,940, with two words (*leur[s]*, twice) moved to the holes.
Independent AI check; no person has compared the readings with the scans.
