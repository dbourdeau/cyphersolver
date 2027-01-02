# Koza A · the vertical key and the missing seven

**Read in part.** A Russian radio message of 28 September 1920 complains that a vertical key is wrong and the digit seven is missing. It does not identify the table securely. The same substitution reads an order to deploy at Rogachev and await army field headquarters, an inquiry about a radio station and a likely reply. These are Polish Cipher Bureau intercepts from the Polish–Soviet War, Centralne Archiwum Wojskowe, Warsaw, NDWP Division II, I.301.8.664/5. Dates below follow the headings. Times of interception can differ.

| Wire · date | Copies, primary first | Groups | Literal words / estimated total | Holes | Edition |
|---|---|---:|---:|---:|---|
| K11 · 25/26 Sept | [39](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=39), 37 | 79 | 17/29 | 12 | [Tape](texts/K11/tape.txt) · [Decode](texts/K11/decode.tsv) · [Russian](texts/K11/reading.txt) · [English](texts/K11/translation.txt) |
| K5 · 26 Sept | [35](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=35), 25, 29 | 51 | 8/18 | 10 | [Tape](texts/K5/tape.txt) · [Decode](texts/K5/decode.tsv) · [Russian](texts/K5/reading.txt) · [English](texts/K5/translation.txt) |
| K4 · 27 Sept | [24](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=24) | 57 | 9/23 | 14 | [Tape](texts/K4/tape.txt) · [Decode](texts/K4/decode.tsv) · [Russian](texts/K4/reading.txt) · [English](texts/K4/translation.txt) |
| K1 · 28 Sept | [21](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=21), 17, 31 | 46 | 10/15 | 5 | [Tape](texts/K1/tape.txt) · [Decode](texts/K1/decode.tsv) · [Russian](texts/K1/reading.txt) · [English](texts/K1/translation.txt) |

The [ledger](words.tsv) gives **35 literal words in 62 estimated cipher words** (56.5%) across the three counted wires (K11, K5, K1); K4 (9 of 23) is decoded, not read, and left out (44 literal words, 311 letters, in 85 estimated cipher words across all four). All 466 pairs appear in the primary decryptions, including 393 letters, 23 provisional dividers and 50 unknown pairs. K11 has an earlier receipt date than its heading. The two wires marked 67 have different times and bodies. K4 lacks the Koza indicator. The shared values in рация and Рогачев and the repeated field 82 05 19 connect it to K5. The surname Сырейщиков in K1 is literal. The person and rank are unknown.

## Historical evidence

A [Polish summary of 27 September, item 19](https://web.archive.org/web/20200705024834id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_1.pdf#page=19) places First Cavalry field headquarters at ROHACZEW at 21:55 on 26 September. A [translation of 23 August traffic](https://web.archive.org/web/20200703135707id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_632_2.pdf#page=2) equates 5 rb with station 464 on the First Cavalry / XII Army circuit. These support the setting. Neither supplies a reading of the station number in cipher. The summary may draw on related intercepts.

The dossier has no glosses or worked key. No Koza table or translation turned up in the [Bureau and print searches](PRIOR_ART.md). Whether the Bureau ever read these messages remains unknown. K6 on p.26 bears the label but fails this key even with rows refitted. K2, K9 and K10 are other traffic. K8 and K3 share a digit pattern only. The 29 September order uses different pair values and is excluded from this result.

## How the key was obtained

**Key recovered from ciphertext-only.** Divide each group into two pairs from the left. A homophonic substitution fit with Russian four-letter frequencies began with the K11 and K5 collations and K4. The solver joined the longer ending from p.37 to K11 and compared digits across the K5 copies. Simulated annealing gave a starting alphabet. Several letters were wrong. The partly alphabetical runs and Russian words led to a manual reconstruction. The opening of the later order helped refine the shared matrix. The order 6308147925 displays the columns. The physical arrangement of the sheet remains conjectural.

The [partial key](key.json) assigns 36 letter values with homophones, including 03 and 18 for а. Treat 35, 46 and 66 as possible breaks. No value was inferred from K1 for the reading. The words were divided and p.21 chosen as primary after decryption. K1 had been withheld from this fit. Earlier work included pooled digit statistics. The sequence of tests rests on the contributor's record, with no public freeze or registered holdout.

On p.21 the uncorrected solver alphabet already gives радиосвязи неверен, отсутствует and семь. The fixed curated key adds таблице, шифрования, вертикальный, ключ, цифра and сырейщиков. Of 73 continuous four-letter windows, 55 occur in the Russian comparison corpus. None of 10,000 label shuffles or 10,000 letter-position shuffles reach 55. In the DVP II sensitivity check the fixed score is 62 and the best row refit 63. Refitting every assignment on each of 999 shuffled group sequences and 999 shuffles of second digits within rows gives maxima of 50 and 44. This tests the row labels conditional on the matrix. It cannot validate every letter choice or the selection of copies.

The whole-text Russian validator passes on all 393 assigned pairs (−2.751, best shuffled refit −3.960). Its synthetic control is underdetermined. The validator tests the letter stream. It does not establish any proposed repair.

## Transcription doubts

- K1 groups 5, 6, 33, 36 and 39 - read: 9307, 7253, 0889, 8581, 9258 on p.21, checked: image, decode, transcription. Page 17 has 9308, 7263, 0809, 8481, 8258 with a raised 5 correcting 8481 to 8581. Seven words survive agreement with that correction, six without it. Page 31 lacks 0300 and has both 8258 and 9258. Its 9316 8581 0384 supports цифра. The heading on p.21 gives 47 groups, possibly counting the clear indicator.
- K4 groups 14, 26, 47 and 56 - read: 9681, 3845, 9887, 8707, checked: image, decode. Only one copy. The resulting х, по[45]ештармом, маршршт and лазатев stay literal in the decode. Лазарев is conjectural.
- K5 group 24 on p.35 - read: 0384(3), checked: image, decode, transcription. Use the baseline 4 in свернулась. Page 25 gives 0383 and p.29 gives 0385. Masking this digit costs one word. The page reads 5rb iz 7üa, with a different connective on pp.25 and 29.
- K5 pp.25 and 29 - read: leave faint figures open, checked: image, decode, transcription. Page 25 shows raised digits at 8915 and 0239, retained at baseline. Four explicitly missed groups before 5041 have four empty slots. The damaged 2 on p.29 is visible in the date as well. Page 29 skips 8000 and supports время. None of the copies resolves all of цаходится, ьогда, [39]жидшется, полкштарма and иг on p.35.
- K11 group 39 on p.39 - read: 07(8)98 as 0798, checked: image, decode, transcription. Page 37 has 0798. Masking the 7 loses полештарма. Page 37 lacks 0811, has six extra groups between 8880 and 1585, repeats 1585 and breaks off at 5???. Its получение suggests a lost word before the damaged полфение on p.39. The heading announces 86 groups. We retain both copies without splicing them in the reading.

## Remaining gaps

- All four wires, coded prefixes, references, numbers and endings - blocker: no-key-material. The numeral and service fields have no surviving table identified. Neither the table identifier in K1 nor the time and station fields of K4 and K5 can be assigned from the radio calls.
- K1 last field and K4 signature - blocker: too-short. No parallel identifies the signer's office in K1 or establishes Лазарев in K4.
- K4 arrival, headquarters and route - blocker: too-short. The single copy gives damaged or incomplete words. The related inquiry contains no duplicate of this answer.
- K5 station, time and departure questions - blocker: illegible. The readings differ at marked and faded figures. The missing groups and shared corrupt forms prevent a secure restoration.
- K11 distance and final instructions - blocker: too-short. Neither surviving copy gives an intact ending or an expansion of the distance field. The preposition before Рогачеве is supplied.

## Escalation

- [x] siblings — compared nine copies of four wires by group and digit. The labelled short message fails this key.
- [x] clear-pages — checked the cover, neighbouring messages, later pages and late September translations. The location report corroborates the setting only.
- [x] known-keys — checked 631/1–5 and the other systems in 664/5. No applicable key was located.
- [x] print — checked the Polish index, Nowik, Pepłoński, operational sources and Soviet documents. The 2014 operational collection and CAW 645 remain inaccessible.
- [x] key-rebuild — tested periodic alternatives and refitted the row labels on the real and shuffled texts.
- [x] retry — reapplied the fixed substitution to each receipt and compared K1 with and without the raised 5.

## Conventions and checks

The first copy in each tape is primary. All surviving cipher groups follow in order, with one unedited decryption row per group. Names of the Polish receiving staff and forwarding instructions are outside the message. Clear fields between ⟨ ⟩ retain their positions, with normalized spacing and punctuation. A question mark in the digits marks a doubtful sign. The [collation](variants.tsv) lists differences from the primary by group, with suffixes for extra groups and dashes for absence. Positions start at one. No claim depends on treating copies as separate tests.

Words in the body are cipher words. Case, punctuation and word breaks are editorial. In the decryption [nn] is an unassigned pair and / a possible divider. In the reading […] is one open field of unknown extent, counted as one word at minimum. [?word] is a conjecture. Plain brackets enclose exact but excluded material, one-letter words and any word spanning the fitting boundary. All three forms cost a hole. Count no clear text or dividers. The denominator estimates word divisions across the entire unspaced body. In division.txt a tilde marks exclusions, an equals sign separates the mechanical span from a proposal and an underscore stands for an insertion with no source letters.

Run the following from the repository root.

```
python3 targets/koza1920/replay.py
python3 docs/_replay.py koza1920 --check
python3 targets/koza1920/compare.py
python3 targets/koza1920/ru_validate.py
python3 targets/koza1920/ru_validate.py --control
```

The target replay checks Cyrillic spans, gap positions, counts and hashes. The shared replay uses two Latin letters per Cyrillic character and masks excluded spans. Use words.tsv to include insertions and gaps. The validator uses docs/_validate.py with a Russian scorer. The fixed-key comparison uses the same Stomoniakov corpus, with gaps breaking four-letter windows. For the optional row refits pass the plain text of *Документы внешней политики СССР*, vol. II, as the sole argument to compare.py (SHA-256 6cf8c50b02e56717d23b4ae05a0aa9eff6b409c80ae0c8383419adff06cf8247). The six rows carrying letters give 151,200 assignments, each representing 24 equivalent completions.

## Credit and AI disclosure

Craig Vander Galien reviewed this reading. Google Gemini transcribed the intercepts, fitted the key and proposed readings. OpenAI Codex checked the scans, tested the key and prepared the edition, replay and submission. All model reviews were internal.

Credit the Polish intercept staff and Cipher Bureau, CAW-WBH, the Internet Archive, the [WBH survey contributors](../../research/sweep_2026-12-08_scans1000_wbh664_4_5/README.md), Grzegorz Nowik, Wikipedia contributors, tttzqw with Gemini 4 Carbon for the Stomoniakov corpus, and the Zara, Rewolucja, NATISK, Karmen, Krasnyj and Konsul contributors for the solver, Russian validation and replay methods. The WBH scans were publicly accessible. No individual reproduction order or agreement applied. Redistribution rights are unverified. No scans are included.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Station 7üa to Station 5rb, 25 September 1920](https://www.ww1ciphers.com/m/2952) (his count: 83 of 90 (deciphered)). 79% of his words stand without brackets; our key on our transcription gives 66% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.
- [Station 7üa to Station 5rb, 26 September 1920](https://www.ww1ciphers.com/m/2946) (his count: 45 of 51 (deciphered)). 78% of his words stand without brackets; our key on our transcription gives 48% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (read in part).
- [Station 7üa to Station 5rb, 27 September 1920](https://www.ww1ciphers.com/m/2945) (his count: 55 of 68 (deciphered)). 80% of his words stand without brackets; our key on our transcription gives 40% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (read in part).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station 7üa to Station 5rb, 27 September 1920](https://www.ww1ciphers.com/m/2945). 80% of the words of his text stand without brackets. Our own key on our own transcription gives 40% letter for letter. State kept: the folder's own checks hold it to its own count.
- [Station 7üa to Station 5rb, 26 September 1920](https://www.ww1ciphers.com/m/2946). 82% of the words of his text stand without brackets. Our own key on our own transcription gives 50% letter for letter. State kept: no higher state by our count.
