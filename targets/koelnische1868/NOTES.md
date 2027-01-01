# Niagara and Viktor (M. V. 17.): eleven shifted 25-letter numeric personal notices in Kölnische Zeitung, 1868 to 1871

**Status:** read in part (57 of 63 cipher words, 90.5%, in eleven notices: 38 of 39 in the first five, 19 of 24 in the six "Niagara" notices added on 31 December 2026). The class is set by the notice of 17 February 1868, whose one cipher word is a cut name (decoded, not read); the other ten notices meet the read bar, some by the floor for short texts.

The five notices of 20 and 28 February 1868, 1869 and 1871: Andrew Beling (ajbeling), PR #5499. The six notices of 17 February to 16 March 1868: Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, [issue #5752](https://github.com/dbourdeau/cyphersolver/issues/5752), CC BY 4.0.

## What this is

Five personal notices (plus two verbatim next-day standing-type repeats) using the same linear shifted 25-letter (`i = j`) numeric cipher (`a = 3` through `z = 27`) published on page 8 of *Kölnische Zeitung* (Cologne) between February 1868 and May 1871:
1. **20 February 1868, p. 8 (`ALTO9547098`):** Mixed Fraktur-and-cipher notice signed `*Niagara!*` (5 enciphered words / 24 cipher numbers).
2. **28 February 1868, p. 8 (`ALTO9547154`):** Mixed Fraktur-and-cipher notice signed `*Niagara!*` announcing a change of motto (`14³`) and key shift (`a = fuenf`) (8 enciphered words/abbreviations / 32 cipher numbers).
3. **27 February 1869, p. 8 (`ALTO9590117`):** Pure-ciphertext notice under display motto `M. V. 17.` signed *Viktor* (16 enciphered words / 78 cipher numbers; reprinted verbatim from standing type on **28 February 1869, p. 8**, `ALTO9590127`, verified token-for-token on the native scan).
4. **25 February 1871, p. 8 (`ALTO11165124`):** Mixed Fraktur-and-cipher return notice under display motto `M. V. 17.`, again signed *Viktor* (6 enciphered words / 33 cipher numbers).
5. **10 May 1871, p. 8 (`ALTO9667007`):** Mixed Fraktur-and-cipher plea under display motto `M. V. 17.` (4 enciphered words / 16 cipher numbers; reprinted verbatim from standing type on **11 May 1871, p. 8**, `ALTO9667017`, verified token-for-token on the native scan).

All five notices share the identical key table (`a = 3 .. z = 27`) in *Kölnische Zeitung* and are packaged together in one folder (`koelnische1868`).

## The six notices added on 31 December 2026

| Date | Page | Key | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|---|
| 17 February 1868 | 6 | `key.tsv` | 1 | 0 | 1 | decoded, not read | - |
| 19 February 1868 | 8 | `key.tsv` | 8 | 6 | 2 | read (floor) | B |
| 21 February 1868 | 8 | `key.tsv` | 2 | 2 | 0 | read | B |
| 25 February 1868 | 6 | `key.tsv` | 3 | 3 | 0 | read | B |
| 8 March 1868 | 8 | `key_b.tsv` | 6 | 5 | 1 | read (floor) | B |
| 16 March 1868 | 6 | `key_b.tsv` | 4 | 3 | 1 | read (floor) | B |

The two notices of March are headed "M(a)" and are in the key a = 5 to z = 29 (`key_b.tsv`). So the key that the notice of 28 February announces ("von jetzt a = fuenf") was really used. It is the same table as `koelnische1865` ("Ludwig"); no link is shown.

Count: the contributor counts all 24 cipher words as read, because the key output agrees with the print. Here five are holes: "unbesorge" and "mort" are misprints, and "man" and "cl" (twice) are cut words that nobody has explained, the rule used in `koelnische1866`. So it is 19 of 24.

The contributor's account (issue #5752, quoted; the review did not repeat the solver runs):

> 17 February to 16 March 1868. German, with the telling words in numbers. Somebody is pressing a couple: he wants "a thousand by Sunday", the writer can raise two or three hundred, there are anonymous letters and news from Elten, and the other one is to keep calm and careful. On 28 February the writer gives up the heading "Niagara" and says that from now on a is five (in the folder). The two notices of March have the heading "M(a)" and are in that new key: "Danger over; do not worry at all".
>
> The old key is ajbeling's; the new one is announced in the notice of 28 February, which ajbeling read. What is new here are the six notices and the proof that the new key was used.
>
> 1. **Found** by trying number alphabets in order on the machine text of the paper, and by reading its private notices of February and March 1868 by eye.
> 2. **The new key without the announcement.** On the numbers of the two March notices alone, of all 10,822 regular number alphabets I could think of (in order from any start, backwards, in steps, odd and even halves, neighbours exchanged, alphabets of 23 to 26 letters), a = 5 is first at -0.81 a letter with a German model of five letters; the next different text has -2.00.
> 3. **The same couple.** On 19 February the writer thinks it wrong to come "n. 5. 13 etc.", on 16 March there is no good reason to go "n. 7. 15 etc.": both are "nach Cl. etc.", the same shortened name in the two keys. The folder also notes that on 28 February a new sign for the notices is named, "14³"; 14 is m in the old key, which fits the heading "M(a)".
> 4. **Control.** 40 passages of 56 letters from the same paper of 1868, each put into a random one of those alphabets: the true text is first every time.
> 5. **Two copies.** Both were made from the page pictures, not from the machine text; the second by helpers of the same model who saw only cut-out pictures in mixed order, without key or text. They agree on all 128 signs.
> 6. After 16 March 1868 I found no more of them.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the paper's own machine text of those years, nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices (its one Cologne item is "H. D. 4.", 1887), and nothing by web search. Who they were I don't know, and I have not tried to find out.


## How the cipher works

A fixed linear shifted monoalphabetic numeric substitution over the 25-letter German alphabet with `i = j`, starting at `a = 3` and running through `z = 27` (non-cyclic: `z = 27` in `27. 7. 11. 5. 10. 7. 15` = *Zeichen* on 28 February 1868 and 10 May 1871, and `27. 7. 11. 21. 22. 15. 9` = *Zeitung* on 27 February 1869):

| Plain | a | b | c | d | e | f | g | h | i/j | k | l | m | n | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |

Worked example from 27 February 1869 (`M. V. 17.`): `12. 16. 7. 13. 15. 7. 19 — 27. 7. 11. 21. 22. 15. 9` decodes code-by-code (`12=k, 16=o, 7=e, 13=l, 15=n, 7=e, 19=r` and `27=z, 7=e, 11=i, 21=t, 22=u, 15=n, 9=g`) to *Koelner Zeitung*. Of the 25 codes, 20 occur across the five notices (`14 = m`, `18 = q`, `24 = w`, `25 = x`, and `26 = y` do not occur). German umlauts are written as digraphs (`fuenf`, `Koelner`).

## How the key was recovered

Exhaustive ciphertext-only search (`derive_key.py --check`) over forward and reversed 25-letter (`i = j`) and 26-letter arithmetic number-to-letter alphabets across all valid offsets (`-5..29`), scored with the repository's `de-modern` order-4 character language model without any key sheet or crib, recovers `de25_noj_fwd_lin_a3` (`a = 3 .. z = 27`, `i = j`) uniquely first (see `control.py` and `docs/_validate.py`).

## What was happening

Two distinct Cologne personal-column correspondences in *Kölnische Zeitung* used this standard `+2` numeric shift:
1. **February 1868 (*Niagara!*):** Following cleartext *Niagara!* notices on 14 and 18 February 1868, the sender switched to `a = 3 .. z = 27` on **20 February 1868** for sensitive nouns (*danger*, *hundred*, `[?skion]`, *letter*, *post*), then on **28 February 1868** warned that *Niag[ara]* was no longer safe (*sich[er]*), designated `14³` as the new sign (*Zeichen*), reported no reply by Thursday evening (*Donner[stag] Ab[ends]*), and explicitly instructed a key shift from `a = 3` to `a = 5` (*"von jetzt a = fuenf"*).
2. **February 1869 – May 1871 (*M. V. 17.*, Viktor):** On **27–28 February 1869**, Viktor published a pure-ciphertext promise (*"I remain faithful to you — hold out — send news directly or via the Koelner Zeitung — your faithful Viktor"*). Two years later, on **25 February 1871**—during the armistice ending the Franco-Prussian War (28 January – 26 February 1871)—he announced his return under the same motto (*"I am returning with the same love to you — write or give some other sign — I doubt — your faithful Viktor"*), followed on **10–11 May 1871** (the days of the Treaty of Frankfurt) by a final appeal (*"Hope that your faithful, proud heart is steeled against every slander; you know me and my faithful love. Give just one sign of your unchanged love."*).

## Transcription doubts

- none: two readers transcribed all five notices (plus both next-day standing-type repeats, 28 February 1869 and 11 May 1871) from the native-resolution ULB Bonn (`zeitpunkt.nrw`) IIIF crops (`sources.tsv`), the second reader completely blind (no key, no plaintext, no first copy; `work/readers.tsv`), and agreed on **183 of 183** cipher numbers (100.0%, plus 78 of 78 on 28 February 1869 and 16 of 16 on 11 May 1871) with zero ambiguous cipher digits.

## Verification

- `decode_b.py --check`: 19 of 24 words of the six added notices. The review opened the scans of 19 February, 8 March and 16 March 1868: the numbers agree, also the last 9 of "unbesorge" and the 14 of "mort".
- `derive_key.py --check`: recovers `key.tsv` (`de25_noj_fwd_lin_a3`) directly from the five transcriptions alone.
- `decode.py --check`: reproduces all five `decryption_<date>.txt` files and `validation.tsv` and confirms **38 of 39 cipher words (97.44%)** and **183 of 183 printed cipher numbers (100.0%)** match `key.tsv`, with 1 unresolved 5-letter word (`[?skion]` on 20 February 1868).
- `docs/_replay.py koelnische1868 --check`: reproduces all five `reading_<date>.md` files with **0 unmarked differences** (`replay.json`, `replay.tsv`).
- `control.py` (5,000 random permutations of the 25-letter key, `de-modern` order-4 LM) and `docs/_validate.py koelnische1868 --no-write`: see `profile.json` (`verdict: pass`).
- Sibling and prior-reading check (30 December 2026): searched *Kölnische Zeitung* (ZDB `2719361-5`) across 1865–1880 for `a = 3 .. z = 27` words, `M. V. 17.`, *Viktor*, and *Niagara*, and checked this repository's targets, issues, pull requests, external cipher repositories, and the web. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Remaining gaps

- `[?skion]` (20 February 1868, line 4, cipher word 3; printed `20. 12. 11. 16. 15` -> `skion`): blocker: needs-physical-access; printed clearly as `20. 12. 11. 16. 15` on the native `zeitpunkt.nrw` scan; possibly a single-digit slip for *Spion* (`17 = p` for `12 = k`) or *Aktion*, or an unidentified proper name or codeword. Only the original handwritten advertisement slip submitted to *Kölnische Zeitung* (not known to survive) or further *Niagara* correspondence could settle it. The notice of 17 February 1868 has "organisirte Spionage" in clear, which speaks for *Spion* (17 for 12); it is a proposal and stays a hole.
- [Man] (17 February 1868), [Cl] (19 February and 16 March 1868): 3 words - blocker: too-short; names or words cut short by the writer; "Cleve" for Cl is a guess.
- [w]ort (19 February 1868), unbesorg[t] (8 March 1868): 2 words - blocker: needs-physical-access; the key gives mort and unbesorge; 24 for 14 would give Wort (after "Ehrenw.") and 23 for 9 unbesorgt; both are proposals.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: every key of this folder was found from the cipher text; where another folder has the same table, this file says so, and no link is shown.
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
