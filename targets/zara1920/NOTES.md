# Zara · A protest by liaison delegates, December 1920

**Read in part.** A telegram dated 19 December in Minsk answers a protest by liaison delegates. It says a purely military body has no right to make what appear to be political representations without special authority from ПРУВСК. The commission’s name is exact. Several words describing the protest, the body and its authority need repair. The delegation chair’s name and the full message number remain open.

The Polish Sixth Army forwarded the intercept on 24 December [1920] and asked for a reading. The outer address names Krauklis and the Soviet Twelfth Army liaison delegation. The quoted message addresses the chief of staff of Army “one two”. The date inside is spelled out as минск один девять декабря два ноль года. The Polish relay number is 3176. The closing nr 04291 is outside the cipher.

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.655/5, catalogue 9589. The strips run from top to bottom on [PDF 58](https://web.archive.org/web/20200704035623id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_5.pdf#page=58) (S01–11), [59](https://web.archive.org/web/20200704035623id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_5.pdf#page=59) (S12–25) and [60](https://web.archive.org/web/20200704035623id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_5.pdf#page=60) (S26–27). The year follows the adjacent traffic.

[Transcription](transcription.txt) · [Key](key.tsv) · [Unedited output](decryption.tsv) · [Russian](reading.md) · [English](translation.md) · [Word divisions](words.tsv) · [Prior readings and sources](PRIOR_ART.md)

## What identifies the commission

The end of S18 reads 828655 323307 586867 686197. Starting halfway through the first group, 655 323 307 586 867 686 gives **п р у в с к** under both tables, including the unedited computer solution. This is in the fitting portion. Separate intercepts on [p. 62](https://web.archive.org/web/20200704035623id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_5.pdf#page=62) and [p. 65](https://web.archive.org/web/20200704035623id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_5.pdf#page=65) use pruwsk in clear. [Рижский мир в судьбе белорусского народа, book 1, Minsk, 2014, pp. 179–180](https://imwerden.de/pdf/rizhsky_mir_v_sudbe_belorusskogo_naroda_1921-1953_kn1_2014__ocr.pdf#page=180) expands it as Польско-российско-украинская военная согласовательная комиссия. The Polish–Russian–Ukrainian military conciliation commission supervised the armistice. It moved to Minsk in November.

The automatic output includes делегатов связи при and чисто военным не имеет права делать. Retain the singular имеет. The revised output still gives подомных, политимеских, ппедставлении and полнамочия. The reading marks all four repairs. The break before “restrict” is editorial.

The end reads нр моземь пять три предзедатель роззиизкоукраинзкои военнои делегации. Only пять три gives secure digits. Read **[8?]53**. The title suggests the chair of the Russian–Ukrainian military delegation. [Part 1 p. 65](https://web.archive.org/web/20200705024834id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_1.pdf#page=65) addresses Jordanski as chair, and [p. 90](https://web.archive.org/web/20200705024834id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_1.pdf#page=90) connects him with the liaison delegates. **[Iordansky?]** is a historical inference. No personal signature appears in the decoded quotation.

## Key recovered from ciphertext-only

This is the first ciphertext-only recovery I found for the Zara system of relay 3176. The Polish Cipher Bureau worked on the numbers and deciphered related traffic. Priority beyond the sources searched is unknown.

Split each intact group into two triplets. For each triplet use the first two digits as a homophonic substitution and treat the third as a null. This working rule predicts Russian on the reserved strips. The original function of the third digit is uncertain. The same 597 occurs in связи and in the proposed свои. Both 566 in минск and 566 in моземь give м. Switching letters by context would disguise these conflicts. There is no extra spelling rule or second value in the table.

The 240 numeric fields become 239 after joining S03–04. Count 157 fields through S18 and 82 thereafter. Four in each portion are damaged. Each damaged field, clear interruption and 000 half breaks the scoring run. That leaves 304 and 155 usable triplets. The original split description estimated 156 and 81 fields. The strip boundary has never changed.

[fit.py](fit.py) stops at S18. The [annealer](anneal.c) searches the 48 prefixes for a high Russian four-letter likelihood with penalties for letter-frequency divergence and more than three codes for one letter. It uses 300 starts of 250,000 steps and seed 20261213. No crib, clear copy, worksheet or previous key supplied a letter. The revised table has 27 output letters, with eight single, seventeen double and two triple assignments.

The twelve editorial changes are fixed inputs to the reproduction. Their grounds on S01–18 were as follows.

| Prefix → letter | Context used in the first eighteen strips |
|---|---|
| 24 → р, 25 → п | протест, прошу and the two forms of наштарм for р |
| 49 → ш, 41 → ш | наштарма, наштарму and the apparent вашых, шест, прошу |
| 27 → х, 23 → ы | endings of вашых, подомных, политимеских and the apparent quote marker |
| 20 → щ, 17 → ю | сообщаю |
| 28 → ю, 07 → г | conjectured copy and телегра[…]ы |
| 56 → м, 69 → ь | Минск and ноль. Both also give questionable letters later. |

## Reserved strips and controls

The contributor’s local record places the strip division at 20:28:43, the [two sealed keys](key.json) at 20:59:44 and the first recorded decode of S19–27 at 21:01:08 on 13 December 2026, Chicago time. Internal review reproduced the complete seal byte for byte with S19–27 physically absent. This checks the automatic search and the application of the recorded edits. It cannot date private experiments or prove how the edits were chosen. The whole ciphertext was available. No public freeze preceded measurement, so this is a contributor-reported split, outside the repository’s registered held-out results.

On S19–27, 152 of 155 triplets have values. Prefixes 81, 18 and 35 occur once each and stay open. **тем, кои, в, им, пять, делегации** are exact under both tables. **моих, телеграммах, три** are exact only after the training edits. The first two depend on the same 27 → х. No other words in the reserved passage count. In particular военнои needs й, and the boundary of и is uncertain.

[validate_ru.py](validate_ru.py) runs docs/_validate.py with the Kwadrat Russian adapter, 200 random keys and six shuffled refits, seed 1. All rows use the original tape. Scores are log likelihoods per letter. The best possible rank against six refits is 1/7.

| Key and input | Score | Best shuffled refit | Verdict | Artificial control |
|---|---:|---:|---|---|
| Automatic, S19–27 | −2.780 | −2.817 | underdetermined | underdetermined |
| Automatic, whole tape | −2.606 | −3.582 | pass | **pass** |
| Revised, S19–27 | −2.682 | −3.091 | pass | underdetermined |
| Revised, whole tape | −2.594 | −3.898 | pass | underdetermined |
| Revised, S19–27 without training singletons | −2.516 | −2.972 | pass | underdetermined |

The automatic whole-tape control also passes. The validator removes gaps in its artificial input. A whole-tape pass alone would be weak evidence. On the 123 uninterrupted four-letter windows of S19–27, the automatic and revised keys give 85 and 89 hits in the scoring text. Across 2,000 permutations of each key the maxima are 41 and 27. Across 2,000 letter-order shuffles preserving gaps and letter counts the maxima are 56 and 48. The two Wikipedia corpora overlap substantially. Internal review also checked the text before the closing against [DVP SSSR III](https://djvu.online/file/fJQFbdonIJglH). Both keys again beat all the order shuffles. None of these tests validates every conjecture.

## How to check the count

Run from the repository root with Python, NumPy and a C compiler.

```
python targets/zara1920/fit.py
python targets/zara1920/replay.py
python docs/_replay.py zara1920 --check
python targets/zara1920/validate_ru.py
```

The seal SHA-256 is `b78171d2967ba4734e1c067214dfb20bdf3246a24f1e674a0277802786a5f1ca`. The annealing trajectory can depend on floating-point libraries. The supplied tables suffice for all other checks. [counts.u32.gz](counts.u32.gz) holds aggregate Russian Wikipedia counts for lengths one through four, little-endian unsigned 32-bit integers in alphabet order. The source had 932,143 letters after folding ё, й, ъ to е, и, ь and removing nonletters. The validation corpus is the one in stomoniakov1921.

The [word ledger](words.tsv) consumes every output position, including breaks. A slash excludes punctuation and padding. A dash supplies a word with no position. Count **33/52** through S18, charging the straddling огранич[…] there, and **9/25** beginning in S19–27. The total is **42/77**, 35 holes. The word divisions are estimates. Each spelled digit counts separately. Count the supplied army and missing verb once each. Every doubtful boundary, supplied word or repair costs a hole. One interruption after прошу is of unknown extent. The generic character alignment gives 43/75 because it accepts the identical but uncertain и and omits the supplied army and the entirely unresolved verb. The stricter word ledger governs the profile.

## Transcription doubts

- S03 opening - read: ?55355 in the sealed tape. Checked: image, decode, transcription. The enlarged strip suggests ?55335. The [worksheet on p. 56](https://web.archive.org/web/20200704035623id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_5.pdf#page=56) supports 255335, giving пи. The conjectured копию still needs another repair. Keep the original gap for all scoring.
- S03 ending and S04 start - read: 56157, 237000, 73734 then 4. Checked: image, decode, transcription. The five-digit field is short. The zeros are preferable to the first comparison’s 237030. Join 737344 across the paper cut. The clear dwe toeki is labelled [dwe_tocki] on the original transcription.
- S10–11 - read: blank after 300588, then the later 65155 and 799?97. Checked: image, decode, transcription. The space and overprint interrupt the request. No matching copy supplies the verb.
- S14–15 - read: 155515 and 878151. Checked: image, decode, transcription. Heavy type still favours 155 over 135. The resulting м in both подомных and политимеских is retained.
- S18 - read: 828655 323307 586867 686197. Checked: image, decode, transcription. The enlarged strip and second transcription agree on the six triplets spanning ПРУВСК.
- S19, S21, S23 - read: ?77166, ?74904, 90711 and ?88244. Checked: image, decode, transcription. The first two clipped initials resemble 3 on a second pass. None is supplied. 90711 is short.
- S27 - read: 875875 [1?] toek and outer nr 04291. Checked: image, decode, transcription. The isolated stroke and service number are outside the scored groups.
- Clear heading - read: zara, krauklisu and delegacji swiezi 12. Checked: image, decode, transcription. The red circle covers part of the following word. Brackets retain uncertain service lettering.

## Remaining gaps

- S01–11, copy and request - blocker: illegible. Clipped and short fields, overprinting and an interruption of unknown extent. The worksheets restore only part of the opening.
- S12–18, precise wording of the prohibition - blocker: no-key-material. Conflicting values in repeated triplets lack a contemporary table or clear parallel.
- S19–23, liaison instructions - blocker: too-short. Three prefixes occur once each and clipped fields break the sentence.
- S24–27, number, office and attribution - blocker: no-key-material. No copy supplies the first digit, corrects the title or gives the chair’s name.

## Escalation

- [x] siblings — Compared the worked Zaria or Zarja traffic on pp. 62–65. Direct application to the opening groups fails. Their arithmetic work suggests a different treatment.
- [x] clear-pages — Searched all five parts of 655. Compared the number sheets on pp. 56–57 and other Krauklis and Iordansky correspondence in part 1. No clear copy identified.
- [x] known-keys — Checked catalogue references, key notices, DECODE metadata, project targets and the same-volume worksheets. No matching table found.
- [x] print — Checked the editions and indexes in [PRIOR_ART](PRIOR_ART.md). No matching text found. Some books offer only snippets. Other translation binders and original military correspondence remain incompletely accessible.
- [x] key-rebuild — Reproduced the automatic and edited tables from the fitting strips alone. The three new prefixes have no training evidence.
- [x] retry — Tested both keys and suppressed training singletons. The closing number and proposed changes of letter still lack confirmation.

## Credit

Craig Vander Galien. Daniel Bourdeau catalogued this relay. Credit to the Polish intercept staff and Cipher Bureau for the surviving copies and workings, CAW-WBH for the images, Wikipedia contributors for the Russian texts, tttzqw / Gemini 4 Carbon for the stomoniakov1921 corpus, and the trud1920 and kwadrat1921 contributors for the Cyrillic replay and scoring conventions.

AI disclosure. Google Gemini found the system and proposed the first reading. OpenAI Codex reviewed the work internally, checked the scans, reproduced the solver and prepared the edition. All model reviews were internal.
