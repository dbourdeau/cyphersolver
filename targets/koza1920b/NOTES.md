# Koza B · an order to travel and exchange carts

**Read in part.** “I order you to leave from [?Fastov]” and “there will be an exchange of two-wheeled carts” are the clearest clauses in a Red Army radiogram headed 29 September 1920. The destination appears to be Belaya Tserkov. Only Белой is secure in that name. October crosses the boundary between the fitted opening and the withheld ending. The day is unknown.

[Transcription](texts/K7/tape.txt) · [Literal decryption](texts/K7/decode.tsv) · [Russian](texts/K7/reading.txt) · [English](texts/K7/translation.txt) · [Word ledger](words.tsv)

Centralne Archiwum Wojskowe, Warsaw, NDWP Division II, I.301.8.664/5, Polish Cipher Bureau intercepts. K7 is the editorial label for no.9, 2chp a 3fb. [Page 27](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=27) is the station 5 typescript, no.980. [Page 33](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=33) is the interrupted station 2 manuscript, 60/N.

There are **12 literal words (69 letters) in 27 estimated cipher words**, 15 holes, 44.4%. The primary copy has 67 numeric groups, 134 pairs, 117 assigned letters, three provisional dividers and 14 open pairs. Nine words are in the opening. Three are wholly within groups 48–67. The second receipt contributes no extra words.

## How the key was obtained

**Key recovered from ciphertext-only.** A homophonic fit to three earlier Koza messages using Russian four-letter frequencies, followed by manual reconstruction, supplied a partly alphabetical matrix. Its column order can be displayed as 6308147925. The physical layout remains uncertain. Applying the earlier substitution unchanged fails here. The same sign can change meaning, for example 66 is a divider in A and м here.

Both copies were cut after group 47 for the fit. Trying permutations of the four main first digits on the opening gave 6→8, 4→0, 7→1 and 3→9 in the earlier matrix. The [key](key.json) uses these and three further correspondences, 1→6, 2→3 and 8→4. Pair shifts and digit shifts did not give a comparable reading. The collated opening informed the reconstruction, including the position of ф. This key gives 35 letter values and tentative dividers 16, 25 and 86. The remaining rows 0, 5 and 9 admit six completions. We leave all three open. Neither the ending nor an absent row can establish them.

The opening gives дополнение, приказываю, вам, выехать, из, таким, чтобы, быть and белой on p.27. The withheld continuation gives **будет, обмен, двуколок** using only rows 4, 6 and 7. Earlier work included pooled digit statistics. The order of the fit and test rests on the contributor's record. There was no public freeze or registered holdout. This is a continuation test within one wire. The later division into words was editorial.

## Strength of the evidence

The whole-text Russian validator rates the key **weak**. Its score on all 117 assigned pairs is −2.568 against a best shuffled refit of −2.659, 1.9 standard deviations above the refit mean. The synthetic control is underdetermined.

On the ending, 18 of 24 four-letter windows occur in the comparison corpus. None of 10,000 label shuffles or 10,000 letter-position shuffles reaches 18. With DVP II, refitting every row assignment gives 23 hits against 21 with the fixed key. One of 999 group shuffles and one of 999 shuffles within rows tie the fixed score. None reaches 23. The refit's two extra hits give the implausible бряядки. We retain the fixed key and the gap. The comparison tests row assignments conditional on the recovered matrix. It cannot authenticate the restored words.

## Context

The [27 September Polish summary, item 19](https://web.archive.org/web/20200705024834id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_1.pdf#page=19) places First Cavalry field headquarters at Rohaczew at 21:55 on 26 September. Compare the 3fb and 7üa calls in the margins of the summaries on pp.25 and 31. A [different translation](https://web.archive.org/web/20200703135707id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_632_2.pdf#page=2) links 5 rb to station 464 on the First Cavalry / XII Army circuit. These concern the wider network. Neither establishes the departure point or confirms the cart exchange.

The Bureau's Koza file contains no translation, gloss or worked key. Whether the Bureau succeeded elsewhere remains unknown. See the [archive and publication search](PRIOR_ART.md). The A messages have different pair values. No other message contributes to the B count or its validation.

## Transcription doubts

- Page 27, heading and receipt - read: 8000 2909, checked: image, decode, transcription. Both copies have 2909. Keep 8000 uninterpreted. The typescript has 68 gr and 67 numeric groups after Koza. The 30 September receipt looks like 0935 under enlargement, with the second digit like the 9 in 99 above it. An alternative reading is 0335. Page 33 records 29 September at 18:46.
- Group 24 - read: 4334 on p.27 and 4364 on p.33, checked: image, decode, transcription. The first transcription had 4364 twice. The third digit on the typescript resembles the 3 of 4234 on the same line and differs from the 6 of 4367. The primary has фаытова. The manuscript gives фастова. The correction costs one word in the opening.
- Page 33, group 20 and damaged figures - read: 7136, 307?, 3?67 and 39??, checked: image, decode, transcription. A raised 7 replaces 6 in 6136. The manuscript records atmospheric interference. It diverges after 6072 6739 4061, then stops. Its last three groups do not verify the cart exchange.
- Page 27, group 58 - read: 476?, checked: image, decode, transcription. The overstrike leaves the last figure open. Neither a proposed 5 nor 6 supplies the н needed in произведен. No surviving parallel reaches this word.

## Remaining gaps

- Opening, reference after дополнение, date and closing fields - blocker: no-key-material. The number and service codes lack a surviving key. The unused row and two rarely seen rows do not identify the remaining permutation.
- Departure point, timing and destination - blocker: too-short. The receipts disagree at 4334/4364, at the first letter of газсчетом and around the second place name. The copies give 22 and 23 where the expected ц would require 33.
- Transition into the cart exchange and end of произведе[6?] - blocker: illegible. The typescript has an overstrike and the manuscript breaks off early. No intact parallel resolves [17]дки or the last letter.

## Escalation

- [x] siblings — collated every digit up to the divergence and retained the two endings separately.
- [x] clear-pages — inspected the file and the late September summaries and translations. No matching clear copy appeared.
- [x] known-keys — checked the Bureau's solved-key books 631/1–5 and tried the earlier setting unchanged.
- [x] print — checked the Polish index, Nowik, Pepłoński, operational sources and Russian collections. The 2014 operational volume and CAW 645 remain inaccessible.
- [x] key-rebuild — compared row permutations with shifts and left the unproved rows open.
- [x] retry — repeated the row search on the corrected opening. All best fits preserve the four principal correspondences.

## Conventions and checks

The first copy in each tape is primary. All surviving cipher groups follow in order, with one unedited decryption row per group. Names of the Polish receiving staff and forwarding instructions are outside the message. Clear fields between ⟨ ⟩ retain their positions, with normalized spacing and punctuation. A question mark in the digits marks a doubtful sign. The [collation](variants.tsv) lists differences from the primary by group, with suffixes for extra groups and dashes for absence. Positions start at one. No claim depends on treating copies as separate tests.

Words in the body are cipher words. Case, punctuation and word breaks are editorial. In the decryption [nn] is an unassigned pair and / a possible divider. In the reading […] is one open field of unknown extent, counted as one word at minimum. [?word] is a conjecture. Plain brackets enclose exact but excluded material, one-letter words and any word spanning the fitting boundary. All three forms cost a hole. Count no clear text or dividers. The denominator estimates word divisions across the entire unspaced body. In division.txt a tilde marks exclusions, an equals sign separates the mechanical span from a proposal and an underscore stands for an insertion with no source letters.

Run the following from the repository root.

```
python3 targets/koza1920b/replay.py
python3 docs/_replay.py koza1920b --check
python3 targets/koza1920b/compare.py
python3 targets/koza1920b/ru_validate.py
python3 targets/koza1920b/ru_validate.py --control
```

The target replay checks Cyrillic spans, gap positions, counts and hashes. The shared replay uses two Latin letters per Cyrillic character and masks excluded spans. Use words.tsv to include insertions and gaps. The validator uses docs/_validate.py with a Russian scorer. The fixed-key comparison uses the same Stomoniakov corpus, with gaps breaking four-letter windows. For the optional row refits pass the plain text of *Документы внешней политики СССР*, vol. II, as the sole argument to compare.py (SHA-256 6cf8c50b02e56717d23b4ae05a0aa9eff6b409c80ae0c8383419adff06cf8247). The six rows carrying letters give 151,200 assignments, each representing 24 equivalent completions.

## Credit and AI disclosure

Craig Vander Galien reviewed this reading. Google Gemini transcribed the intercepts, fitted the key and proposed readings. OpenAI Codex checked the scans, tested the key and prepared the edition, replay and submission. All model reviews were internal.

Credit the Polish intercept staff and Cipher Bureau, CAW-WBH, the Internet Archive, the [WBH survey contributors](../../research/sweep_2026-12-08_scans1000_wbh664_4_5/README.md), Grzegorz Nowik, Wikipedia contributors, tttzqw with Gemini 4 Carbon for the Stomoniakov corpus, and the Zara, Rewolucja, NATISK, Karmen, Krasnyj and Konsul contributors for the solver, Russian validation and replay methods. The WBH scans were publicly accessible. No individual reproduction order or agreement applied. Redistribution rights are unverified. No scans are included.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Station 2chp to Station 3fb, 29 September 1920](https://www.ww1ciphers.com/m/2948) (his count: 66 of 77 (deciphered)). 76% of his words stand without brackets; our key on our transcription gives 33% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (read in part).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station 2chp to Station 3fb, 29 September 1920](https://www.ww1ciphers.com/m/2948). 76% of the words of his text stand without brackets. Our own key on our own transcription gives 33% letter for letter. State kept.
