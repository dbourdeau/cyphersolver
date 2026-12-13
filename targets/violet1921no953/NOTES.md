# Berlin radiogram 953 to Chicherin, 8 January 1921

Status: read in part.

The writer reports a transfer of five hundred dollars, says he insisted on delaying the dispatch of material and asks for instructions by cipher telegram to Kopp. The body ends with Ansky. Kopp signs the separate clear request for repeats.

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv)

## Cipher and key

The sender wrote Russian in Latin letters across rows and transmitted columns in a [permuted order](key.json). Indicator 82640 ends in the grid length, 640. The 24-column key was recovered from ciphertext alone by simulated annealing. An earlier alignment yielded isolated passages. After rechecking the three sheets, a search of widths 23–25 with one or three changes of alignment gave the order with a single restart.

Toruń recorded this transmission on 9 January. The three sheets belong to one reception. Read them in the order indicated by the form numbers, across the break between PDF parts. The middle sheet has ngiri han.. ngiri. Both groups before the second ngiri remain visible in the transcription and are omitted from the grid as a probable restart. The final group of four letters vnlp is aligned with a missing fifth cell. Two further readers transcribed the same image without seeing the key. Where both give the same known letter it enters the grid. Otherwise the page transcription stands. Agreement cannot establish what was sent.

Against the majority transcription the count is 46 exact, 42 corrected and 11 doubtful or unread out of 99 cipher words (46.46% exact). Measure used for "read in part": the profile's own count (replay.py), in which every corrected, conjectured or doubtful word is a hole, so 46.46% of 99 cipher words are read as transcribed. This is below the 80% open-avenues tier. By sense (counting single-letter corrections as read) about 88 of 99 words are read, but that count is not the one recorded. Each corrected or doubtful word counts as a hole. Stop counts as a word. The 15 name markers and clear service text are excluded. Offsets and groups start at zero. In the letters column, brackets mark individual changes or supplies and braces enclose a surplus sign. Question marks in the mechanical text are unknown cells. The replay treats doubtful words as unread even where the edition offers a conjecture.

Run `python targets/violet1921no953/replay.py` to reconstruct and re-encipher every cell and check the alignment, count and checksums. Run `python targets/violet1921no953/check_order.py` with NumPy to compare the fixed order with 2,000 random orders and every pair swap, using the Stomoniakov Russian corpus via the ROSSIA replay. This comparison assumes the chosen width and alignment. It does not account for the initial search.

## Reading

The clearest amount is in `piatqsot dollarov peredany`, the payment, rather than in the proposed monthly rate. Both additional image readings preserve this sequence as well as `ia nastoial na`, `posylki materiala` and `jdu`.

The agency might be United Telegraph. The two sequences are `wnaited tetgaaf` and `wnaited teoeglaf`. Even the first repaired form lacks an e. The name Оскара Кона could refer to Oskar Cohn. The heading and the clear close identify the routing. Neither establishes who signed Анский.

The three unresolved runs are rtt, zttnnow and wngvaf. Each counts as one doubtful word, the minimum inferred from its position. The first two could include the punctuation abbreviation зпт. Neither image reader supplies both changes for the proposed зпт мною. Neon has wngraf for the third. The subject of the next sentence remains unidentified. The statement about German law is the writer’s reported view, conditional on the repairs to `soglaphemil ostnpmlo`.

## Transcription doubts

- iaeia (first sheet, group 1) - read: iaeia. Checked: image, decode, transcription. The five-letter group fits the line and both additional readings. The catalogue has IACEIA.
- ..mis and .ooet (groups 52 and 60) - read: ??mis and ?ooet. Checked: image, decode, transcription. The small strokes mark unrecorded letters. The alignment retains these positions.
- ngiri han.. ngiri (middle sheet, line 3) - read: one ngiri in the grid. Checked: image, decode, transcription. The interrupted group lies between two identical groups. The shorter sequence gives the indicated length.
- vnlp (group 86) - read: vnlp? on the page alignment. Checked: image, decode, transcription. Four visible letters leave one cell short.
- ntcin and pjcqi (groups 98 and 110) - read: c in each. Checked: image, decode, transcription. Both have open curves on enlargement. The initial choices were checked with the words for months and thirtieth.

[Second transcription against the earlier copy](second_look.tsv). A marks an ambiguous sign, B a revised reading on enlargement, S a structural change and U an unresolved sign. The two aligned image transcriptions are in [neon.txt](neon.txt) and [sol.txt](sol.txt).

## Remaining gaps

- The agency, the three unread runs and the identity of Ansky - blocker: needs-physical-access. The other forms preserve different telegrams. An original or parallel copy is needed to resolve the conflicting letters and the unidentified subject.
- The legal effect, rate, term and remaining marked words - blocker: needs-physical-access. The sheets belong to one reception. Only a second witness could test the extensive textual repairs.

## Escalation

- [x] siblings – Searched all fourteen parts of I.301.8.653 and I.301.8.660 by page survey and OCR. The January Nauen sheets contain nos. 882–884, 946 and 947. Other forms signed Anskij in 653/1 and 653/6 give no parallel for no. 953.
- [x] clear-pages – Checked the heading, close and nearby material for a gloss or key. No matching clear copy or key sheet surfaced.
- [x] known-keys – The December VIOLET key for no. 812 has width 18. The 24-column Voikov order and the 24-column order in the proposed ROSSIA additions differ from this one.
- [x] print – Checked the editions and indexes in [PRIOR_ART.md](PRIOR_ART.md). The Moscow files and full Polish volumes remain unavailable for comparison.
- [x] key-rebuild – Reversed the full permutation and checked every word against its grid positions.
- [x] retry – Compared enlarged images, alternate transcriptions and the decryption at disputed signs. The alignment preserves the differences.

## Sources and credit

Central Military Archive, Military Historical Bureau (CAW-WBH), Warsaw, Division II of the Polish Supreme Command, I.301.8.660, fols. 840–842, part 7 p. 2, part 6 p. 140, part 7 p. 1. [Archive scan](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=2) · [Catalogue 6706](https://cyphersolver.com/solve/6706.html). [Middle sheet](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=140) · [Final sheet](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=1).

Daniel Bourdeau and contributors catalogued the Polish intercepts. The columnar search and controls build on the [Stomoniakov solver](../stomoniakov1921/NOTES.md) by tttzqw with Gemini 4 Carbon.

## AI disclosure

Claude Fable 5.2 joined the three sheets, recovered the order and proposed the reading. Gemini 4 Neon and GPT-6.2 Sol transcribed the images without the key. OpenAI GPT-6.3 Astra checked the restart and the transfer wording, kept the agency and legal clause uncertain, and prepared the edition and replay. Craig Vander Galien directed the work and takes responsibility for this submission.
