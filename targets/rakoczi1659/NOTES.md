# George II Rákóczi to Charles X Gustav, 30 December 1659

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Read in part, 84.9% of words (62 of 73 cipher words). The transcription covers all 418 groups in the cipher paragraph on frame 62. Frame 61 contains the opening and address. The lines written entirely in clear fall outside this submission.

[Frame 61](https://sok.riksarkivet.se/bildvisning/R0003533_00061) · [Frame 62](https://sok.riksarkivet.se/bildvisning/R0003533_00062) · [1891 edition](https://archive.org/details/erdlysazsz02sziluoft) · [Word count](contributor_vandergalien/words.tsv)

Rákóczi reports a change of Cossack leadership and a defeat of Potocki’s Polish army. He has chosen an envoy, whose departure the unsafe road has delayed. Besieging his rival at Sibiu, he asks Charles Gustav for assistance by the previously discussed route or through Silesia. The reported defeat has no secure identification.

## How the key was obtained

The 1644 clavis covered 332 of 418 groups and yielded no Latin. Simulated annealing on 299 training groups, scored against Latin five-grams, recovered the alphabet without a crib. An initial fit collapsed onto common letters. Adding a letter-frequency penalty produced readable Latin in one of 16 restarts. An internal held-out test applied the frozen training key to six stretches (119 groups, 114 scored letters). The score was −2.644 per letter. None of 1,999 draws in each of four controls reached it. This test had no entry in freeze registry #1023. Subsequent fitting on the whole paragraph, contextual edits and three changes to printed digits all postdate the test.

A separate Codex recovery used the transcription and a PROIEL Latin model, with the clear passages excluded from scoring. Fifteen of 256 restarts converged on the same best machine key. It agreed with the submitted key on 65 of 75 shared two-digit symbols and independently yielded Potocki’s army, negotiations, an envoy and Silesia. These comparisons leave the proposed names and code words open.

## Earlier publication

Sándor Szilágyi printed the groups as numbers in 1891, Erdély és az északkeleti háború, II, pp. 565–568. Searches of the catalogue, Cryptiana and the digitized Okmánytár found no earlier reading. Izsépy (1992), Wibling’s full text and the Swedish and Transylvanian chancery registers remain unchecked.

## Credit and tools

Claude Fable 5.2 recovered the key and reading. Codex reviewed the Latin, collated the transcription and independently recovered a key. Claude orchestrated the work. Craig Vander Galien takes responsibility for the submission.

## Outcome method and integration review (8 Dec 2026)

`outcome.method` is **key recovered from ciphertext-only**, extent partial. No existing key was matched: the 1644 clavis (the Swedish-Transylvanian codebook facsimile on Wikimedia Commons, which read the sibling letter rakoczi1644) covered 332 of 418 groups here and gave no Latin, its homophone table is not this one (here a = 13 22 31 ..., there a = 12 20 28), and the catalogue vetting of 6 Dec 2026 found that the facsimile's p. 14 alphabet does not cover groups 91 and 98 and the p. 11 alphabet gives nothing. The key (key_final.json has 83 codes: 75 two-digit homophones 10-98, the double letters 504 ff, 508 ll, 520 tt, 572 ss, 526 ch (doubtful), and three open codes 106, 109, 111; 80 are valued) was recovered by annealing against Latin five-grams. Inputs included the clear Latin of the letter as context, which was not used to score the key in the second (Codex) recovery; names proposed for 106, 109, 111, 92/20/50, 526 and 49 come from that context and are marked as holes.

What backs the key, and what does not:
- The held-out test (6 stretches, 119 groups, -2.644 per letter, none of 1,999 draws in each of four controls reached it) was not registered before it was measured (no entry in freeze registry #1023, no RFC 3161 token); it rests on the contributor's record. `tools/holdout/check.py` has nothing to check.
- The key was afterwards fitted to the whole paragraph, so no text is held out from the final key. The statistical validation (`docs/_validate.py`, -2.086 per letter against at most -2.748 for keys annealed onto shuffled ciphertext) shows the reading is far better Latin than a fit to noise; it does not remove the fit to this text.
- The reading is also checked by sense: Vyhovsky deposed, Khmelnytsky's son as hetman, the Cossack confederation with Muscovy, a Polish defeat, a request for aid by the old route or through Silesia, all fit the clear Latin around the cipher. The identity of the defeated army and the three party names are not confirmed.
- Key replay (`replay.py`, `docs/_replay.py`): 413 of 415 units exact, 2 marked emendations, no unmarked difference.

Counting. words.tsv has 73 cipher words: 62 read, 11 holes (5 clerk's slips, 3 open code words, 3 doubtful single-use names). 62/73 = 84.9%. With the five slips counted as read under the one-digit rule (README Conventions, 14 Nov 2026) the share would be 67/73 = 91.8%: read in part either way. Every hole is blocked from outside the session (single-use codes, errors in the original), so it is a stopping point.

Szilagyi's volume: Erdely es az eszakkeleti haboru II (1891), pp. 565-568 (transcription pp. 567-568), as Craig Vander Galien confirmed on 8 Dec 2026 (from issue #1465); the catalogue vetting's pp. 595-598 (cipher pp. 597-598) was wrong. Not re-checked against the volume here (archive.org not reachable from the review environment).

## Transcription doubts

Cyphersolver catalogue 4023, Riksarkivet R0003533_00062. Line numbers are those of `transcription.txt` (L01-L05 left page,
L06-L29 right page). "Image" means the sign enlarged three to four times from the 4758 x 3752 px scan, with no overlay.
"Transcription" means the independent printed transcription of 1891 (Szilagyi II, pp. 567-568), made without a key.
The hand writes 1 as an upright stroke with a small flag at the top, and 7 as a z-shaped stroke; the pair `87 81` in L17
(sub-s-i-s-tentem) shows the two forms side by side and was used as the reference for every 81/87 call below.

- `87` (L04, 16th group, in 18 87 90) - read: 87; checked: image, decode, transcription; the print has 57; the first digit is a closed 8, not the open 5 of this hand; gives Chmiln-i-cii.
- `81` (L24, 6th group, after 572 26) - read: 81; checked: image, decode, transcription; the print has 87; the second digit is the flagged upright stroke of 81 in L17, not the z-shaped 7; gives a-ss-i-s-tentia.
- `81` (L25, 12th group, after 97) - read: 81; checked: image, decode, transcription; the print has 87; flagged upright stroke, next to the z-shaped 7 of the 97 before it; gives S-ilesiam.
- `87` (L03, 1st group) - read: 87; checked: image, decode, transcription; clear z-shaped 7 with its cross-stroke, the print agrees; the decode gives concorde-i where the sense wants s (81). The clerk wrote 87. Kept as written; the word is a hole (`concorde[s]`).
- `71` (L06, 19th group, in 55 71 80 70) - read: 71; checked: image, decode, transcription; clear, no group lost at the line end (L07 begins 67 56); the decode gives iniurint, one e short of iniverint. Kept; hole (`iniv[e]rint`).
- `64 36` (L17, 3rd and 4th groups) - read: 64 36; checked: image, decode, transcription; both groups clear, both are e everywhere else (64 five times, 36 ten times); the decode gives iteer. Kept; hole (`ite<e>r`).
- `67` (L18, 8th cipher group, after 95) - read: 67; checked: image, decode, transcription; z-shaped 7, not the 1 of 61 (m); the decode gives sublimen. Kept; hole (`sublime[m]`).
- `13 74 31` (L29, 4th to 6th groups) - read: 13 74 31; checked: image, decode, transcription; no group between 74 and 31; the decode gives ala before the clear word obsequia. Kept; hole (`al[i]a`).
- `49` (L25, 1st group) - read: 49; checked: image, decode, transcription; the first digit is the crossed 4 of 42 and 44, not the z-shaped 7 of 79 (m); the second is 9, not the 8 of 48 (m). The code occurs only here. Its value stays doubtful (`dicta[?m]`).
- `526` (L04, 11th group) - read: 526; checked: image, decode, transcription; the mark after the 5 is the detached flag this hand gives every 5 (as in 56, 57, 52), there is no dot on the line between 5 and 26, so it is one group, not 5 and 26. Its value stays doubtful (`[?Ch]`).
- `92 20 50` (L03, 10th to 12th groups) - read: 92 20 50; checked: image, decode, transcription; all three clear. Each occurs only here. Values stay doubtful (`[?Vih]`).
- `70` (L24, 2nd group) - read: 70; checked: image, decode, transcription; a long stroke runs through the 7 towards the left; it starts at the top of the 7 and is its entry stroke, not a cancellation (a struck group would leave auxiliar, no word); gives auxiliar-i.
- `80` (L10, 13th group) and `79` (L15, 13th group) - read: 80, 79; checked: image, decode, transcription; both are written heavily or gone over, but the digits are plain; give t-r-actatus and meu-m.
- `83` (L11, 5th group) - read: 83; checked: image, decode, transcription; a pen-drag joins the 3 to the next group 52; gives tr-a-ctatibus.
- `24` (L13, 12th group) - read: 24; checked: image, decode, transcription; the cross-stroke of the 4 is long; gives a-u-dient.
- `111`, `109`, `106` (L01, L05, L10) - read: as given; checked: image, decode, transcription; the key emits [111], [109] and [106] at these positions. Syntax suggests parties but cannot settle their identities.
- `504`, `508` (twice), `520`, `572` (three times) - read: as given; checked: image, decode, transcription; give a-ff-ecerunt, a-ll-oquium, i-ll-os, mi-tt-ere, a-ss-istentia, ade-ss-e, po-ss-e.

The final collation adopts 81 in L24 and L25. A separate reviewer retained 87 as possible in both places and slightly preferred 87 in L25. The submitted tally follows the final collation for assistentia and Silesiam.

## Remaining gaps

- 106, 109 and 111 - blocker: no-key-material; three code words used once each. The Poles, Muscovites and Cossacks respectively fit the context. The print cannot close them (Szilagyi agrees with the scan here); a second text in the same cipher could.
- 92/20/50, 526 and 49 - blocker: too-short; three letter codes used once each, supplying the beginning of Vyhovsky, the beginning of Khmelnytsky and the ending of dictam. Not a print problem; a second text in the cipher would test them.
- concordei, iniurint, iteer, sublimen and ala - blocker: no-key-material; five clerk's slips, plain on the scan and printed the same by Szilagyi. Every corrected word counts as a hole under a reconstructed key.

## Escalation

- [x] siblings — The related 1644 letter uses another alphabet. A second text in the 1659 system would test the single-use values. Lead (Craig Vander Galien, from issue #1465, 8 Dec 2026): Izsépy 1992, no. 64, Mednyánszky to Rákóczi, 6 November 1659, said to be in cipher; not online, not seen.
- [x] clear-pages — The surrounding clear Latin establishes the occasion and the earlier route. Neither frame carries a decipherment.
- [x] known-keys — The 1644 clavis failed on this paragraph.
- [x] print — Szilágyi II (1891), pp. 565–568, supplies figures and clear Latin. All 418 groups were collated with the print and with frame 62 (R0003533_00062): 415 agree; at the other three the print has 57, 87, 87 where the scan shows 87, 81, 81 (L04, L24, L25; Transcription doubts). None of the 11 open words is a print problem, so the print cannot close them (Craig Vander Galien, from issue #1465, 8 Dec 2026).
- [x] key-rebuild — Latin five-grams recovered the homophones. Changes that repair the five slips damage readings elsewhere or lack a second use.
- [x] retry — An independent five-gram recovery reproduced the substance of the reading.
