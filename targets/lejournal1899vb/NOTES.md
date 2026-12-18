# Le Journal, 25 November 1899, V. B. to S. O. R. (catalogue 10580)

V. B. asks whether S. O. R. saw a request for an address, warns about friends and advises asking for proof. The writer asks for secrecy and says to leave a letter unsealed. A man seeking a wife used the reply address a week earlier. Nothing in the notices establishes who the correspondents were or why the writer was worried.

Proposed class **read in part**. Of 13 cipher words, 7 are secure without supplying anything. Five need endings and one group of initials is tentative. The date, initials and office in the earlier paper give a way to check the reading beyond the short text itself.

The printed abbreviation Jal means Journal. The form LIGNE sits before the printed masculine plural suivants. I have left this disagreement in place. An editorial expansion would be lignes suivantes. The text may refer to the initial of a husband's brother. The relationships, the sense of v. and whether the writer changes from vous to tu remain uncertain.

## Sources

Bibliothèque nationale de France, JOD-220, [25 November, p. 6, column 5](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/bpt6k7622690h/f6/4695,5245,1180,456/1180,/0/default.jpg), Petite correspondance. The large S belongs to the same salutation as O. R. See also the [8 November and 18 November notices](witnesses.md) and [prior searches](PRIOR_ART.md). The scans remain at the BnF.

## Key and tests

The key was recovered from the surrounding French. The separate signs 3 and 4 both read N in DONNEZ. No other letter needs two signs. Nothing shows whether 4 was intended as a homophone or was an error.

1. I used the clear “donc pas” and “Jal” to try LU DANS. AVEZ and LIGNE fit on either side. The repeated figures after the question about writing suggest INITIAL. With ADRESS and MARI this gives D?N?EZ, for which I tried DONNEZ. The first key left 15 and 22 open and tried 19 as P in PRE R, possibly premier.
2. Local test, no registry entry. The split and then the first key were fixed before decoding the numbers after attention. I had seen the print, its context and the catalogue notes. The result was **MEPI NIE ?REUV**. Only NIE is a whole word. The other two groups suggested 19 = F and 22 = P, giving MEFI and PREUV. F also changes the earlier PRER to FRER. These changes came after the test.
3. Before looking up the other dates, I predicted an earlier line asking V. B. for an address to be sent to R. M. followed by an unknown initial. [18 November, column 5](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/bpt6k7622683c/f4/4690,4165,1180,1090/1180,/0/default.jpg) has “Maisonneuve, donnez adresse à R. M. C., 99, b. 62.” DONNEZ, the six letters ADRESS and the initials R. M. agree. The terminal E is absent in the cipher. The addressee differs. This is the sole basis for proposing C for 15. The [matrimonial notice](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/bpt6k7622683c/f4/2530,5050,1210,430/1210,/0/default.jpg) confirms the reply address.
4. Farther down that same column, the matching salutation and signature enclose “où vu beaucoup Ré 1.14.8.16”. The first key gives MOIS unchanged, hence Rémois. This is a check on M, O, I and S in a different issue. The word was recognized on seeing the new passage. It was not specified in advance. Together, the two 18 November notices independently support 11 of the 19 signs (44 of 57 tokens, 77.2%), covering every cipher letter of **DANS**, **DONNEZ**, **ADRESS[e]**, **MARI** and **NIE**, plus **R. M.** This count excludes the tentative 15 = C and the supplied final e.
5. The whole-text validator reports “too short”. A separate dictionary search starts with no letter values fixed and omits the initials. It keeps the proposed word divisions, treats 3 and 4 as one unknown letter and assigns distinct letters to all other signs. Any word of at least four signs may lack a final e, s, es or ez. The 318,883 normalized French words allow three completions, **AVEZ … PREUV**, **AXEZ … PREUX** and **AXEZ … CREUX**. Only AVEZ … PREUV[e] fits “donc pas lu” and “demand.”. None of 10,000 shuffles admitted a complete fit under the same rules. Each shuffle moves signs occurring once within each word, preserving word lengths, repeat patterns and overall counts. This is a post hoc check.

Run `python3 replay.py` to check the transcription, decryption, totals and predictions. For the lexical check run `python3 refit.py index.json` on the [pinned French list from words/an-array-of-french-words](https://raw.githubusercontent.com/words/an-array-of-french-words/24a6b29562cd0f8c4090262dbe303413f68aafe9/index.json). The script checks the file hash.

## Transcription doubts

- 3. 4. in line two (DONNEZ) - read: 3. 4. — checked: image, decode, earlier printed request. Both figures are distinct on the scan.
- 19 twice in line four - read: 19 in both occurrences — checked: image, decode. The latter is followed by 8 at the beginning of line five. The interpretation F is tentative.
- S and O. R., Jal, pr, cret and mas - read: as printed — checked: image, decode, earlier salutation and a second transcription. Line 7 has no clear stop after cret. In line 8 the a in mas sits on the baseline with faint ink on the left. The printer may have meant mais. Stops and commas between numbers do not reliably separate words.
- 15 and 22 - read: 15 and 22 — checked: image, decode. Each appears once. C and P are inferred, not readings of the digits themselves.

## Remaining gaps

- ADRESS, INITIAL, FRER, MEFI, PREUV - blocker: too-short. Abbreviations stop before the proposed endings. No choice of letter for a printed number supplies the missing endings. FRER and MEFI also rely on the revised F.
- RMC and the extra N - blocker: no-key-material. The first two initials fit independently, but the difference between the two addressees prevents treating the last as certain. A single use of 4 cannot distinguish a second N from a slip.
- The clear initials, p. n. and the last travel abbreviations remain unexplained - blocker: too-short. Each occurs once in the printed notice, with no second use or witness to explain it.

## Escalation

At the write-up (15 December 2026) the two 18 November crops and the matrimonial notice were fetched again from the BnF and agree with the text above; the 57 figures of 25 November were compared with the print. On 18 December 2026 Brice Dudout's verification (issue #2682; an AI agent that had seen only `key.tsv`) transcribed the notice again from the BnF crop and decrypted it with the key unchanged: 57 of 57 numbers and 13 of 13 words agree with `transcription.txt` and `decryption.txt`, and no key value changes. It knew the system and the length beforehand, so it confirms the transcription, not the context values 15 = C, 19 = F and 22 = P.

- [x] siblings: compared the 8 and 18 November S. O. R. notices and searched neighbouring columns from October to December. The four numbers on 18 November introduce no new value.
- [x] clear-pages: the earlier address line and the matching matrimonial address support the context.
- [n/a] known-keys: no catalogue key accompanies this exchange. The prior alphabet screen found no fit.
- [x] print: checked all numbers against the full-size issue crop and the earlier notices against the BnF print.
- [x] key-rebuild: the first attempt left two values blank and one wrong. The revised values and their limits are above.
- [x] retry: checked lexical alternatives jointly and recorded all three. Another witness naming the same addressee could settle C.

Craig Vander Galien used OpenAI Codex (GPT-6.3 Astra) for the transcription, key recovery, checks and translations. Google Gemini made a second transcription and ran the dictionary and shuffle checks as an internal review. All model reviews were internal.
