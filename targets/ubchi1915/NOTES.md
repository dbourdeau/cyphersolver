# Three German wireless messages from NA to SA, 11–12 March 1915

Status: no write-up

**Status: read in part.** A keyless 15-column route gives a greeting, a question about the night and a reference to supper. All three carry the heading *Uebchi*. The system is not the [Übchi double transposition](https://www.ww1ciphers.com/code/double-transposition). It needs no keyword, second pass or inserted nulls. All three are **read from existing decipherment**. On 16 December 2026 Daniel Bourdeau pointed us to [Vincent Johansson’s modern decryptions](PRIOR_ART.md), dated December 2026. They give the same single transposition. The counts and proposals below describe our 15 December replay. The dates do not establish priority.

French operators intercepted this German Army traffic at Belfort on the Western Front. George Lasry’s [WWI Cipher Repository](https://www.ww1ciphers.com/messages/double-transposition/x-western-front-1914-1915) supplies the transcriptions of [SHD, Vincennes, GR 1 K 686](https://www.servicehistorique.sga.defense.gouv.fr/ark/1482950). The [existing cases](../../research/ww1ciphers_full_cases/CASES.md#L43-L46) reproduce that edition. They are a single witness.

| Catalogue and existing case | Lasry record and send time | Strict words | Texts |
|---|---|---:|---|
| [3135](../../research/ww1ciphers_full_cases/cases.jsonl#L21) | [12 March, 05:50](https://www.ww1ciphers.com/message/shd-1k686-134-19150312-sa-v-na-0550-double-transposition) | 6/13 | [Literal](texts/3135_decryption.txt) · [German](texts/3135_reading.md) · [English](texts/3135_translation.md) |
| [3136](../../research/ww1ciphers_full_cases/cases.jsonl#L22) | [12 March, 06:03](https://www.ww1ciphers.com/message/shd-1k686-134-19150312-sa-v-na-0603-double-transposition) | 5/10 | [Literal](texts/3136_decryption.txt) · [German](texts/3136_reading.md) · [English](texts/3136_translation.md) |
| [3138](../../research/ww1ciphers_full_cases/cases.jsonl#L24) | [11 March, 18:50](https://www.ww1ciphers.com/message/shd-1k686-134-19150312-sa-v-na-1850-double-transposition), listed on 12 March | 10/16 | [Literal](texts/3138_decryption.txt) · [German](texts/3138_reading.md) · [English](texts/3138_translation.md) |

The send times played no part in selecting the route. *Guten Morgen* fits 05:50, asking how everyone spent the night fits 06:03, and *Abendbrot* fits 18:50. These are contextual checks. They cannot establish a missing letter. Informal conversation and practice traffic are both plausible.

## Reading order

Remove the clear preamble. Keep every body position, including each lost letter as a question mark. Write left to right in rows of 15, then read each column down from the leftmost column to the rightmost. Begin with positions 1, 16, 31, 46 for 3135 and 3136. The latter has just 14 letters in its fourth row. At these lengths a natural four-column inverse transposition or two natural two-column inversions give the same order. They differ on the longer text.

**The 75+2 layout for 3138 was chosen after seeing the text.** In the [original 77-slot layout](texts/3138_original_layout.txt), the sixth row puts two erasures at plaintext positions 6 and 12. That gives 8/16 intact words. Keeping a five-row rectangle and appending the last two unseen slots yields *sind hier*. The proposed 77-letter sentence then agrees at 66 of the 73 received letters. It still needs seven changes and four supplied letters. No original grid survives in the available evidence.

## Reading notes

The strict total is **21/39** on the adopted layout, **19/39** on the original one. The unspaced text makes the word divisions estimates. An unread slot `[…]` and a proposed word `[?word]` each cost one word. X separators do not count. The clear preambles fall outside the count. Spelling was checked against [davidak](https://github.com/davidak/wortliste) and [enz](https://github.com/enz/german-wordlist). Only intact words with a secure division and sense count.

- **3135.** *Wünsche* renders UE as ü. K and D are separate initials. LB could abbreviate *lieben*. Neither the division HUGO / PA nor the identification of Hugo is secure. Both slots count as holes. The two possible repairs give *zwei* and *auch*.
- **3136.** The exact words are *Haben Sie alle gut die*. The proposed *Nacht* and *verbracht* require changes. The trial also restored *Fragezeichen* from RRALEZEICHEN. This conjecture is distinct from the closing groups and should not be attributed to Johansson. KAST could be a signature and ABCDE could be filler. Each costs one word.
- **3138.** The place called *Post* is unidentified. The sequence from *aufgehoben* through *gut* is intact on both layouts. The X inside the damaged *schmecken* is retained. Only the two Xs around POST act as separators here.

## Transcription doubts

The [alignment](alignment.tsv) gives one-based plaintext positions, source positions and proposed changes. In the list below, the number in parentheses is the source position followed by group and offset in the published case. The seven-slot final group in 3138 is kept intact. Arrows mark conjectures. The available edition cannot distinguish reception, copying and transcription errors.

- 3135 (50, 10.5 and 56, 12.1) - read: ZWET and AUGH. Checked: decode and same-edition case, image unavailable. Proposals T→I and G→C.
- 3136 (36, 8.1 and 8, 2.3) - read: NAGHT and VENBRACHT. Checked: decode and same-edition case, image unavailable. Proposals G→C and N→R.
- 3136 (10, 2.5 and 55, 11.5) - read: RRALEZEICHEN. Checked: decode and same-edition case, image unavailable. Proposals R→F and L→G.
- 3138 (31, 7.1 and 33, 7.3 and 35, 7.5) - read: WIN, IH and OUT. Checked: decode and same-edition case, image unavailable. Proposals N→R, H→N and O→G in a single group.
- 3138 (4, 1.4) - read: DEE. Checked: decode and same-edition case, image unavailable. Proposal E→R.
- 3138 (14, 3.4 and 59, 12.4 and 30, 6.5) - read: SCHNECX?N and NAS???. Checked: decode and same-edition case, image unavailable. Proposals N→M, X→K and N→L.
- 3138 (74–77, 15.4–15.7) - read: four missing letters. Checked: decode and loss report, image unavailable. E, S, E, N would fill plaintext positions 70, 75, 76, 77 respectively. These are erasures, separate from the seven proposed substitutions.

## Controls

The exploratory search compared widths 2–82, axis directions and inverse routes and chose the best three of five messages. Under a German log likelihood ratio against independent letters the original layouts scored 102.36 nats together. The best of 10,000 shuffled refits scored −37.89. The width and three-message subset were recovered in 50/50 synthetic trials at each of 0%, 10% and 20% replacement noise in a natural-width search from 2 to 40.

An internal review repeated a separate search per message over widths 2–40, reading down or inverting natural columnar order once or twice. These scores precede the 75+2 adjustment. Each shuffle preserved erasure locations and repeated the search. The synthetic controls used passages from [Heine](https://www.gutenberg.org/ebooks/6079) and [Goethe](https://www.gutenberg.org/ebooks/21000) under random double transpositions of width 8–16 with three nulls.

| Case | Real best, nats | Best of 10,000 shuffles | Best of 2,000 synthetic double transpositions |
|---|---:|---:|---:|
| 3135 | 29.33 | −3.65 | 0.92 |
| 3136 | 35.97 | 0.85 | −1.30 |
| 3138 | 37.06 | 0.57 | −4.46 |

Seven March records with known keys from other stations all scored below zero. The revised 3138 layout scored 40.15 after inspection. None of these comparisons is a blind validation of that revision.

**Reproducible check with a different score.** [controls.py](controls.py) uses the repository’s [German lexicon](../../lang/lexicons/de.json.gz). It sums the rounded values of 100 × log(1 + frequency) of four-letter sequences within dictionary words, weighted by word frequency. Windows crossing an erasure contribute zero. It tests the full bodies before repairs, using the review route family plus every width on the 75-slot prefix for 3138. Of 10,000 freshly shuffled refits per case, [0, 1 and 0](controls.tsv) respectively match or exceed the chosen route. These are separate tests of letter order. They do not validate the editorial repairs.

**Limits.** The prediction that the route would also read 3137 failed. In the fixed-route test 3,481 of 10,000 shuffles equalled or exceeded its score. No public freeze is claimed. The subsequent search of single and double transpositions through width 9 found no convincing reading, though it recovered a planted width-8 key. Longer keys remain possible. 3133, 3134 and 3137 do not enter the word count. See [the separate 13-column test](https://github.com/dbourdeau/cyphersolver/pull/2476) for 3133 and 3134.

## Remaining gaps

- 3135 initials, LB and ending, 3136 punctuation and closing groups, identity of the Post in 3138 - blocker: too-short. The short forms and endings lack enough context to establish expansions, names or the functions of the final groups. The route already gives the sense of 3135 and 3136. The marked repairs lower the strict count but do not prevent reading either message.
- 3138 final four lost positions and layout - blocker: needs-physical-access. The transcription lacks these positions. Only the original sheet or another reception could check the ending and distinguish the layouts.

## Escalation

- [x] siblings: compared all six NA to SA cases and the March messages between other stations. No second reception located.
- [x] clear-pages: inspected the published headings and notes for decipherments. The SHD sheets and adjoining leaves could not be inspected.
- [x] known-keys: tested the March BF/ZB key, the transposition component of DO/BF and three 1914 key phrases. None gave a common reading.
- [x] print: searched the [sources and indexes](PRIOR_ART.md) for the text, stations and archive reference. Short phrase matches refer to other texts.
- [x] key-rebuild: tried conventional one- and two-pass keys and alternative routes. The simplest shared order was the 15-column read-down.
- [x] retry: checked the full route outputs against the case files, compared the two overflow choices and counted doubtful words as holes.

## Reproduction and credit

Run from the repository root. The first two commands print the contents of [alignment.tsv](alignment.tsv) and [controls.tsv](controls.tsv). Replay verifies the normalized source digests in [route.json](route.json), checks both layouts, masks every conjecture and gives each estimated word its own label. The cipher column of [replay.tsv](replay.tsv) contains source indices. The repository’s substitution validator does not model a transposition.

```sh
python targets/ubchi1915/replay.py
python targets/ubchi1915/controls.py
python docs/_replay.py ubchi1915 --check
(cd targets/ubchi1915 && shasum -a 256 -c SHA256SUMS.txt)
```

Craig Vander Galien’s review is pending. OpenAI Codex assisted with the search, readings, translations, tests and preparation. Claude Opus 5.5 performed an internal review and suggested the revised layout. No model review is a maintainer grade.
