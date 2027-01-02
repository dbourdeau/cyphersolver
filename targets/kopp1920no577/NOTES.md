# Kopp to Chicherin, Berlin radiogram 577 of 25 November 1920

Status: read in part.

Kopp asks why his personal secretary has been invited to Moscow. He says the message passed through an intermediary was unclear. His decision about letting her go remains uncertain.

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv)

## Cipher and key

The sender wrote Russian in Latin letters across rows and transmitted columns in a [permuted order](key.json). Indicator 8203 ends in the grid length, 203. The 19-column key was recovered from ciphertext alone by simulated annealing. A search allowing a missing group at widths 12–30 recovered the order after a new transcription of the typed form. An earlier fit with several gaps yielded only fragments.

The Nauen transmission was intercepted on 3 December. The page has 40 groups. Insert a missing group before group 13, keep the blank before shex in group 22 and retain the three-letter ending uip. The gap position is inferred from the resulting Russian. The blank before shex is visible. Two further readers transcribed the same image without seeing the key. Where both give the same known letter it enters the grid. Otherwise the page transcription stands. Agreement cannot establish what was sent.

Against the majority transcription the count is 23 exact, 10 corrected and 2 doubtful or unread out of 35 cipher words (65.71% exact). Each corrected or doubtful word counts as a hole. Stop counts as a word. The 12 name markers and clear service text are excluded. For the profile's read share, we use the strict count of words exact as transcribed, give the count by sense (33 of 35) for reference only, and leave the class to the maintainers. The strict share is below the 80% open-avenues tier. Offsets and groups start at zero. In the letters column, brackets mark individual changes or supplies and braces enclose a surplus sign. Question marks in the mechanical text are unknown cells. The replay treats doubtful words as unread even where the edition offers a conjecture.

Run `python targets/kopp1920no577/replay.py` to reconstruct and re-encipher every cell and check the alignment, count and checksums. Run `python targets/kopp1920no577/check_order.py` with NumPy to compare the fixed order with 2,000 random orders and every pair swap, using the Stomoniakov Russian corpus via the ROSSIA replay. This comparison assumes the chosen width and alignment. It does not account for the initial search.

## Reading

The two spellings Жебейко and Жибейко both stand. The message asks about the invitation and calls the woman a personal secretary. The intermediary may be Скурко. The damaged initial and a preceding gap leave the name uncertain.

The last sentence has `mi mogn` at offsets 187–192. Neon gives `ni mogn` and Sol gives `mi mogn`. For [не] мог[у] the editor would have to replace three visible letters. No reader gives e at 188 or u at 192. “I [cannot?] let her go” is a conjecture. The negative alone would change the decision.

## Transcription doubts

- dalambo (heading) - read: dalambo. Checked: image, decode, transcription. The first sign resembles d. [S]ALAMBO is inferred from related traffic.
- vnvrk, cntes and oxk.m (groups 0, 21 and 26) - read: vnvrk and cntes (where an aligned blind pass agrees on cntes and mhoeo), oxk.m kept unresolved at group 26 because two letters are struck one over the other and neither blind pass reads e ([чем] bracketed). Checked: image, decode, transcription. The page decisions are listed in second_look.tsv.
- shex (group 22) - read: ?shex. Checked: image, decode, transcription. The letters occupy the last four spaces.
- i[d/s]jng (group 38) - read: isjng provisionally. Checked: image, decode, transcription. Sol has d and Neon s. The intermediary remains doubtful.
- mhoeo, iioxk and nspkg (groups 20, 24 and 35) - read: m, i and n at the disputed positions. Checked: image, decode, transcription. The first overstrike admits n. Neither i nor n in the other two groups supports the proposed refusal.

[Second transcription against the earlier copy](second_look.tsv). A marks an ambiguous sign, B a revised reading on enlargement, S a structural change and U an unresolved sign. The two aligned image transcriptions are in [neon.txt](neon.txt) and [sol.txt](sol.txt).

## Remaining gaps

- The intermediary and the missing positions - blocker: needs-physical-access. The overstrike and the preceding loss leave the name insecure. No second reception was found.
- The last clause and other marked repairs - blocker: needs-physical-access. Only a further reception or the sending copy can establish the negative and resolve the other differences.

## Escalation

- [x] siblings – Searched all fourteen parts of I.301.8.653 and I.301.8.660 by page survey and OCR. The Toruń sheets include Berlin 546, 575, 621, 628 and 645. No further 577 was located.
- [x] clear-pages – Checked the heading, close and nearby material for a gloss or key. No matching clear copy or key sheet surfaced.
- [x] known-keys – The Kopp SALAMBO orders have widths 27, 31 and 23. The separate no. 534 submission uses width 25.
- [x] print – Checked the editions and indexes in [PRIOR_ART.md](PRIOR_ART.md). The Moscow files and full Polish volumes remain unavailable for comparison.
- [x] key-rebuild – Reversed the full permutation and checked every word against its grid positions.
- [x] retry – Compared enlarged images, alternate transcriptions and the decryption at disputed signs. The alignment preserves the differences.

## Sources and credit

Central Military Archive, Military Historical Bureau (CAW-WBH), Warsaw, Division II of the Polish Supreme Command, I.301.8.660/1, fol. 22, PDF p. 23. [Archive scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=23) · [Catalogue 6207](https://cyphersolver.com/solve/6207.html).

Daniel Bourdeau and contributors catalogued the Polish intercepts. The columnar search and controls build on the [Stomoniakov solver](../stomoniakov1921/NOTES.md) by tttzqw with Gemini 4 Carbon.

## AI disclosure

Claude Fable 5.2 transcribed the typed form, recovered the order and proposed the Russian reading. Gemini 4 Neon and GPT-6.2 Sol read the image without the key. OpenAI GPT-6.3 Astra checked the overstrikes, the position of the lost group and the conjectural negative, and prepared the edition and replay. Craig Vander Galien directed the work and takes responsibility for this submission.
