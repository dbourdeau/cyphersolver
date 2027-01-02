# Abraham Malapert to the States General, Zurich, 5 June 1674

**Status: read in part (ciphertext-only first break).** 2 of 3 cipher words (66.7%) strict from the key alone (1 of 3 from the image alone), 26 of 27 cipher numbers exact (96.3%; 25 of 27 = 92.6% from the image alone); the third word has a single-digit copyist slip (`23` for `25`, *ieembarqueert* for *geembarqueert*). No contemporary decipherment, no gloss, and no clear copy accompany the letter; no earlier reading was found in the sources checked.

Contributed by **Andrew Beling (ajbeling)** with AI agents, 29 December 2026.

## Source

Nationaal Archief, The Hague, Staten-Generaal (**NL-HaNA 1.01.02**), **inv. 11148**, scans **0529–0530** (ff. 517v–519r; cipher on f. 518v): register copy of a dispatch from Resident Abraham Malapert in Zurich, dated 5 June 1674 (received 18 June 1674). The cipher consists of three comma-separated number groups (27 numbers in all) embedded in clear Dutch on scan 0530 (left, lines 14–17).

## How the cipher works

A reversed numbered monoalphabetic substitution over the 20-letter sequence `a`–`u` (without `j`), running downwards from **`31 = a`** to **`12 = u`**, with `36` before the first word without a value (Brasser's report of 1672, in the same table, opens with `39`, also without a value):

| cipher | 31 | 30 | 29 | 28 | 27 | 26 | 25 | 24 | 23 | 22 | 21 | 20 | 19 | 18 | 17 | 16 | 15 | 14 | 13 | 12 | 36 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | a | b | c | d | e | f | g | h | i | k | l | m | n | o | p | q | r | s | t | u | (null) |

Decoded groups (scan 0530 left, lines 14–17):

- `36, 20, 23, 21, 31, 19, 18, 23, 14` -> `[null] m-i-l-a-n-o-i-s` = **Milanois** (the Duchy of Milan)
- `26, 23, 19, 31, 21` -> `f-i-n-a-l` = **Final** (Finale Ligure, the Spanish port on the Ligurian coast)
- `23, 27, 27, 20, 30, 31, 15, 16, 12, 27, 27, 15, 13` -> `i-e-e-m-b-a-r-q-u-e-e-r-t` = **[g]eembarqueert** (embarked; `23` = `i` is a clear register-copyist slip for `25` = `g`)

## What was happening

In June 1674, during the Franco-Dutch War, French forces had just taken Besançon in Franche-Comté. Malapert, Dutch Resident in Zurich, forwards a cordial reply from the Three Leagues of the Grisons offering to raise troops for the Dutch Republic. He observes that moving the levies is feasible while Imperial forces hold the Rhine, and proposes sending a considerable body of men southward from the Grisons through the Spanish-held **Milanese** territory to the Spanish Ligurian port of **Finale** (reached in a few days) to be **embarked** there. All details come directly from scans 0529–0530.

The rest of the letter, in clear, speaks against an alliance with the Three Leagues alone, for a levy there on better terms than those made with Count von Dohna, and of the fears of Bern, Constance and the Forest Towns. That day Malapert was to entertain the Council of Zurich in memory of the peace with Great Britain.

## Correction of 2 January 2027

As first published, `reading_nl.md` and `translation_en.md` left out more than half of the clear text of the letter; the translation marked three such places with `[...]`, the reading marked none. An AI reader who had not seen our text copied the whole letter from scans 0529 and 0530. The nine missing paragraphs and the note in the margin are now given. Two words are doubtful and marked `(?)`: *veele* (or *vaele*) and *exclusie* (or *excusie*). In the part published before only a few spellings changed. The date (5 June 1674), the cipher numbers and the count are the same. No person has compared the text with the scans.

## Checks and reproduction

- `python3 targets/malapert1674/derive_key.py` tests every forward and reversed shift of the 20-letter alphabet (`start = 1..24`) from ciphertext alone using a generic Dutch/French 3-gram model built from `lang/lexicons/{nl,fr}.json.gz` and recovers `u = 12 .. a = 31` uniquely as the top solution (margin > 140 log-likelihood units over #2).
- `python3 targets/malapert1674/decode.py --check` decodes `transcription.txt` with `key.tsv` and verifies 2 of 3 words strict (26 of 27 numbers exact).
- `python3 docs/_replay.py malapert1674 --check` confirms mechanical replay with 0.0% unmarked.
- AI agents transcribed the 27 numbers from scan 0530 and re-checked the first number of the third word on a tight crop (`23` is clearly written in the register). No person has checked the images.

## Transcription doubts

- `18` at token #7 of line 530L.14 (`36, 20, 23, 21, 31, 19, 18, 23, 14`, *Milanois*) - read: `18` (image allows `{18, 16}` because of a closed upper-right loop); checked: image (tight crop of scan 0530L), decode; under the independently established reversed alphabet `31 = a .. 12 = u`, `18 = o` (*Milanois*) is uniquely sensible (`16 = q` yields *Milanqis*). Counted as read in the main count (2 of 3 words, 26 of 27 numbers); image-alone count is 1 of 3 words (25 of 27 numbers).
- `23` at the start of line 530L.17 (`23, 27, 27, 20...`, *geembarqueert*) - read: `23` as written; checked: image (tight crop of scan 0530L), decode; the second digit is clearly `3`, matching `23` in `26, 23, 19, 31, 21` (*Final*) two lines above. Counted as a hole (copyist slip for `25 = g`).

## Remaining gaps

- Line 530L.17, initial `23` (*ieembarqueert* for *geembarqueert*) - blocker: needs-physical-access; the register (`inv. 11148`) is a fair copy, and only Malapert's original letter could confirm `25` in the original.
- Letters `c, d, g, h, k, p` and `w..z` do not appear in the three-word passage - blocker: too-short; interpolated from the regular descending sequence `31 = a .. 12 = u` (only 27 cipher numbers appear in the letter). The register copy of Brasser's report of 1672 has the same values for them, and 11 = w, 10 = x, 9 = y.

## Escalation

- [x] siblings: searched the register volume (`inv. 11148`) and Malapert's correspondence in the archive index for further passages in this numbered cipher; none found.
- [x] clear-pages: checked adjacent scans (`0529`, `0530`) for any clear copy or gloss; none present.
- [x] known-keys: the same table is in `targets/brasser1672/parallel/key_register.tsv`: the number cipher of Theodore Brasser's report to the States General of 3 July 1672 (inv. 11670), 31 = a down to 9 = y, with a clerk's decipherment of the time beside it. All 20 letters agree. Found in the review of PR #4980, after this reading was made.
- [x] print: checked repository catalogue and indices; no prior edition or reading found.
- [x] key-rebuild: recovered directly from ciphertext via exhaustive shifted/reversed alphabet search (`derive_key.py`).
- [x] retry: re-examined every digit on a high-resolution crop of scan 0530L.
