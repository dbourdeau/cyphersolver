# Ludwig: five shifted 25-letter numeric personal notices in Kölnische Zeitung, November 1865 to March 1866

**Status:** read (32 of 33 cipher words, 97.0%, in five notices: 28 of 29 words and 160 numbers in the four of 1865 with `key.tsv`, 4 of 4 words and 25 numbers in the one of March 1866 with `key_b.tsv`; 1 single-letter omission `So[nn]tag` on 7 December 1865).

The four notices of 1865: Andrew Beling (ajbeling), PR #5499. The notice of 17 March 1866: Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, [issue #5751](https://github.com/dbourdeau/cyphersolver/issues/5751), CC BY 4.0.

## What this is

Four pure-ciphertext personal notices signed *Ludwig* (or *L.*) published in the classified-advertisement pages of *Kölnische Zeitung* (Cologne) between 12 November and 12 December 1865 (12 Nov p. 8, 13 Nov p. 6, 7 Dec p. 6, 12 Dec p. 8). Each notice carries a leading asterisk (`*`) and zero cleartext words: every word is written as dot-separated numbers from `5` to `29`, with em-dashes (`—`) marking word boundaries.

## The notice of 17 and 18 March 1866

| Date | Page | Key | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|---|
| 17 March 1866 | 8 | `key_b.tsv` | 4 | 4 | 0 | read | A |

"Herzlichen Gruss. Dein Ludwig." On 17 March in numbers only; on 18 March again, with "Kikeriki!!!" over it and a name in clear behind it ("G . . . . . . d."). The repeat is not counted. Same writer name and nearly the same words as on 12 November 1865, in another key: every number is five higher, a = 10 to z = 34 (`key_b.tsv`). The numbers 10 to 25 are those of `koelnische1868r`, whose alphabet wraps round after 25; no link is shown.

The contributor's account (issue #5751, quoted; the review did not repeat the solver runs):

> 17 and 18 March 1866. German. A greeting from Ludwig, on the first day in numbers only, on the second with "Kikeriki!!!" (cock-a-doodle-doo) over it and a name in clear behind the greeting, "G . . . . . . d." In November and December 1865 the same paper had four notices from a Ludwig, the first with nearly the same words (`targets/koelnische1865`, read by ajbeling). Three months later he is back, with every number five higher.
>
> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text for rows of numbers in a shifted alphabet.
> 2. **Is it the only text?** I scored all 10,822 regular number alphabets I could think of (in order from any start, backwards, in steps, odd and even halves, neighbours exchanged, alphabets of 23 to 26 letters) with a German model of five letters. This one is first at -0.75 a letter; the first text that differs from it in more than a letter or two has -1.91.
> 3. **Control.** 40 passages of 25 letters from the same paper of 1866, each put into a random one of those alphabets: the true text is first 38 times.
> 4. **Two copies.** Both were made from the page pictures, not from the machine text; the second by helpers of the same model who saw only cut-out pictures in mixed order, without key or text. They agree on all 25 signs. The notice of 18 March was copied once and has the same numbers.
> 5. **The rest of the paper.** The finished key was tried on the machine text of the paper from 1855 to 1892. No further notice in it came up.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the paper's own machine text of those years, nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices (its one Cologne item is "H. D. 4.", 1887), and nothing by web search. Who they were I don't know, and I have not tried to find out.


## How the cipher works

A fixed linear shifted monoalphabetic numeric substitution over the 25-letter German alphabet with `i = j`, starting at `a = 5` and running through `z = 29` (non-cyclic: `w = 26`, `z = 29`, distinguishing it from the cyclic `w = 1, z = 4` cipher in `koelnische1859`):

| Plain | a | b | c | d | e | f | g | h | i/j | k | l | m | n | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 |

Of the 25 codes, 21 occur across the four notices (`19 = p`, `20 = q`, `27 = x`, and `28 = y` do not occur). German umlauts are written as digraphs (`Fraeulein`).

## How the key was recovered

Exhaustive ciphertext-only search (`derive_key.py --check`) over forward and reversed 25-letter (`i = j`) and 26-letter arithmetic number-to-letter alphabets across all valid starting offsets (`0..25`), scored with the repository's `de-modern` order-4 character language model without any key sheet or crib, recovers `de25_noj_fwd_a5` (`a = 5 .. z = 29`, `i = j`) uniquely first (see `control.py` and `docs/_validate.py`).

## What was happening

A Cologne courtship correspondence signed by *Ludwig*, four notices across one month in late 1865 and one more in March 1866:
1. **12 November 1865:** Formal opening greeting — *"Warm greetings from your Ludwig."* (*von Ihrem Ludwig*).
2. **13 November 1865:** Anxious follow-up the next evening — *"Am I receiving no letter? L."*
3. **7 December 1865:** Three weeks later, now on familiar *Dein* terms — *"Everything arranged at Fräulein Schulz's. Sunday to the theater? Nod yes or shake no at the window. Your Ludwig."*
4. **12 December 1865:** Five days later, following up again — *"Letter received? Your Ludwig."*

## Transcription doubts

- none: two readers transcribed all four notices from the native-resolution ULB Bonn (`zeitpunkt.nrw`) IIIF crops (`sources.tsv`), the second completely blind (no key, no plaintext, no first copy; `work/readers.tsv`), and agreed on **160 of 160** cipher numbers (100.0%) across all 16 printed lines with zero ambiguous digits.

## Verification

- `decode_b.py --check`: 4 of 4 words of the notice of 1866. The review opened the scan of 18 March 1866: all numbers agree. The 17 March scan was not opened by the review.
- `derive_key.py --check`: recovers `key.tsv` (`de25_noj_fwd_a5`) directly from the four transcriptions alone.
- `decode.py --check`: reproduces all four `decryption_<date>.txt` files and `validation.tsv` and confirms **28 of 29 cipher words (96.55%)** and **160 of 160 printed cipher numbers (100.0%)** match `key.tsv`, with 1 single-letter omission (`So[nn]tag`).
- `docs/_replay.py koelnische1865 --check`: reproduces all four `reading_<date>.md` files with **0 unmarked differences** (`replay.json`, `replay.tsv`).
- `control.py` (5,000 random permutations of the 25-letter key, `de-modern` order-4 LM) and `docs/_validate.py koelnische1865 --no-write`: see `profile.json` (`verdict: pass`).
- Sibling and prior-reading check (30 December 2026): searched *Kölnische Zeitung* (ZDB `2719361-5`) across 1850–1875 for `A = 5 .. Z = 29` words and checked this repository's targets, issues, pull requests, external cipher repositories, and the web. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Remaining gaps

- `So[nn]tag` (7 December 1865, word 6; printed `22. 18. 17. 23. 5. 11` -> `Sontag`): blocker: needs-physical-access; printed cleanly with a single `17` (`n`) on the native `zeitpunkt.nrw` scan; only the original handwritten advertisement slip submitted to *Kölnische Zeitung* (not known to survive) could distinguish writer spelling from compositor omission.
