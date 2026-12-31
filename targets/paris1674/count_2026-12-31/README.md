# Slip on scan 0076: count with its clear text (31 December 2026)

| 49 cipher words | | |
|---|---|---|
| key alone (as filed) | 37 | 75.5% |
| **with the leaf on scan 0067 (in `profile.json`)** | **48** | **97.9%** |
| bar (95%) | 47 | |

By the answer to #4889 a word counts as read when it stands in a clear copy of the same message. `RULE.md` was written before the script was run, but with the words known. `count_words.py` takes the words from `decryption.tsv`, looks for each clear word in both copies of the leaf, in order, and writes `words.tsv`.

- **Filled (11):** million, Suede, somme, resident, possible, secret, ose, rien, cette, voye, prince. Seven are spelt right and had an open figure or a rare value; in four one letter differs (*resilent, possibie, oie, price*).
- **Open (1):** *Comte*. The numbers give *conn* with a colon, perhaps another abbreviated word. One copy of the leaf also doubts the word.
- **Same message.** The leaf has the clear passages of the slip too, in the same order: 50 of 59 clear words (NOTES.md). The end differs a little: "On dit certaine chose de Mr. Le Prince d'Orange", where the slip has "on dit de certaines choses de sur le prince d'Orange".
- **Not the writer's draft, we think.** The leaf is in another hand, has 29 and 48 written over *b* and *g* of *Somberg*, and is addressed on the back to Fagel. We do not know who wrote it.
- **Margin: one word.** 48 for a bar of 47.
- **Blind third copy of the leaf.** Because the margin is so small, a new AI agent that had seen neither the numbers nor our text copied the whole leaf from the public scan 0067. The rule was written before: a filled word stays only if this reader gives the same word without a doubt mark. All eleven do, and so do the words that the numbers spell alone. It also reads *Comte* without doubt; the word stays open, because the numbers contradict it.
- **Limits.** The numbers were not copied again for this count. The numbers and the leaf were copied by AI readers. No person has checked this.
- The slip stays out of the count of new readings (178 of 207).
