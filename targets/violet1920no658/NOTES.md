# Berlin radiogram 658 of 6 December 1920, repeated on 7 January 1921

Status: read in part.

The writer asks that Vladimir Degot be denied permission to leave Russia and alleges serious wrongdoing. The text names Trotsky and Dzerzhinsky as copy recipients. The opening has Vanini and the signature Vanina.

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv)

## Cipher and key

The sender wrote Russian in Latin letters across rows and transmitted columns in a [permuted order](key.json). Indicator 96215 ends in the grid length, 215. The 17-column key was recovered from ciphertext alone by simulated annealing. An early fit yielded fragments. A new transcription and a search over widths 15–19 allowing one lost group gave this order. A repeat search at widths 12–30 returned the same order.

The Toruń form carries two dispatches. The upper message ends with 96215 and Kopp’s service close. Its 42 visible groups leave room for one lost group. Its placement after the first group is inferred from the decryption. There is no visible space there. The missing cells fall at offsets 91, 108, 125, 142 and 159. Two further readers transcribed the same image without seeing the key. Where both give the same known letter it enters the grid. Otherwise the page transcription stands. Agreement cannot establish what was sent.

Against the majority transcription the count is 18 exact, 11 corrected and 0 doubtful or unread out of 29 cipher words (62.07% exact). Each corrected or doubtful word counts as a hole. Stop counts as a word. The 13 name markers and clear service text are excluded. For the profile's read share, we use the strict count of words exact as transcribed, give the count by sense (29 of 29) for reference only, and leave the class to the maintainers. The strict share is below the 80% open-avenues tier. Offsets and groups start at zero. In the letters column, brackets mark individual changes or supplies and braces enclose a surplus sign. Question marks in the mechanical text are unknown cells. The replay treats doubtful words as unread even where the edition offers a conjecture. The repository comparison skips the single missing sign at 159 because it drops punctuation, including the question mark. The strict count includes the supplied [в] as a corrected word, giving 29 words rather than 28.

Run `python targets/violet1920no658/replay.py` to reconstruct and re-encipher every cell and check the alignment, count and checksums. Run `python targets/violet1920no658/check_order.py` with NumPy to compare the fixed order with 2,000 random orders and every pair swap, using the Stomoniakov Russian corpus via the ROSSIA replay. This comparison assumes the chosen width and alignment. It does not account for the initial search.

## Reading

All three transcriptions give `ne` at offsets 62–63 and preserve `vyezd`, `rossii` and `degotu`. The request is clear even though `zazreshatq` needs a correction. The forename requires a supplied l. The preposition в is supplied from a missing cell, and преступления lacks the final х expected after в. The writer’s accusation is distinct from a finding of guilt.

Vanini at the opening and Vanina at the end both stand in the grid. The difference remains unresolved. The catalogue gives 653, while the last digit in the heading looks like 8.

## Transcription doubts

- 658 or 653 (heading) - read: 658. Checked: image, decode, transcription. The lower loop of the last digit is closed. Both additional readings support 658. The catalogue variant is retained in the notes.
- Struck letters at the start of line 2 - read: omitted. Checked: image, decode, transcription. The three dotted signs are cancelled before ivirn. They cannot supply a five-letter group.
- io.ei (group 28) - read: iooei in the combined transcription. Checked: image, decode, transcription. The two image readings give o under the blot. The page file preserves the dot.
- idazr, xtezr and pekxv (groups 31, 35 and 39) - read: as transcribed. Checked: image, decode, transcription. The shoulder of r, the loop in z and the small x favor these forms. The grid also influenced these choices.

[Second transcription against the earlier copy](second_look.tsv). A marks an ambiguous sign, B a revised reading on enlargement, S a structural change and U an unresolved sign. The two aligned image transcriptions are in [neon.txt](neon.txt) and [sol.txt](sol.txt).

## Remaining gaps

- Lost group, inflection and other marked words - blocker: needs-physical-access. The repeat leaves five positions missing. The original sending or a further reception could test the reconstructed syntax.
- Vanini and Vanina - blocker: needs-physical-access. An original or parallel copy is needed to resolve the two forms. The signature alone cannot identify the writer.

## Escalation

- [x] siblings – Searched all fourteen parts of I.301.8.653 and I.301.8.660 by page survey and OCR. Searched the early December Toruń forms in 660/5 and typed Nauen sheets for the original. Found no original of 658. The lower message on p. 7 is no. 812.
- [x] clear-pages – Checked the heading, close and nearby material for a gloss or key. No matching clear copy or key sheet surfaced.
- [x] known-keys – The 18-column order of the lower telegram, VIOLET 70679, differs from this 17-column order.
- [x] print – Checked the editions and indexes in [PRIOR_ART.md](PRIOR_ART.md). The Moscow files and full Polish volumes remain unavailable for comparison.
- [x] key-rebuild – Reversed the full permutation and checked every word against its grid positions.
- [x] retry – Compared enlarged images, alternate transcriptions and the decryption at disputed signs. The alignment preserves the differences.

## Sources and credit

Central Military Archive, Military Historical Bureau (CAW-WBH), Warsaw, Division II of the Polish Supreme Command, I.301.8.660/7, fol. 847, PDF p. 7, upper message. [Archive scan](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=7) · [Catalogue 6713](https://cyphersolver.com/solve/6713.html).

Daniel Bourdeau and contributors catalogued the Polish intercepts. The columnar search and controls build on the [Stomoniakov solver](../stomoniakov1921/NOTES.md) by tttzqw with Gemini 4 Carbon.

## AI disclosure

Claude Fable 5.2 transcribed the upper telegram, recovered the order and proposed the reading. Gemini 4 Neon and GPT-6.2 Sol transcribed the image without the key. OpenAI GPT-6.3 Astra checked 658 against the catalogue’s 653, the lost group and the two name forms, and prepared the edition and replay. Craig Vander Galien directed the work and takes responsibility for this submission.
