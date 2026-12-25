# Chicherin to Litvinov, dispatch 1576 of 15 December 1919

Status: read in part.

Chicherin advises Litvinov to wait for a reply before making further concessions. He reports that sailors are still in Reval and that Moscow refused entry to a Daily Chronicle correspondent. The Estonian frontier negotiations turn on guarantees against Yudenich.

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv)

## Cipher and key

The sender wrote Russian in Latin letters across rows and transmitted columns in a [permuted order](key.json). Indicator 37650 ends in the grid length, 650. The 26-column key was recovered from ciphertext alone by simulated annealing. A search over widths 25–27 recovered the order using the station 11 relay and the partial station 16 copy. The later collation uses the station 11 manuscript as its main text.

The two stations received the dispatch separately. Their typed relays are derivative. Station 11 wrote 129 groups on p. 105. Its relay repeats ten groups. Only the manuscript supplies the main text here. The opening nxec is aligned as ?nxec by sense. At slots 69–70 the manuscript has scvey where station 16 has scvne nyvey. The first collation used just those two complete groups from station 16. The revision also takes one letter from each of slots 124 and 127 on that sheet under one rule applied across dispatches 1576 and 1577: an unambiguous letter from an independent second reception may replace an erroneous letter inside a multi-letter word whose remaining letters already stand intact, excluding lone single-letter words beside a doubtful passage (so offset 176 `[?с]` stays doubtful); conversely, re-reading a tight stroke on the main sheet never overrides a clear conflicting letter in an independent reception (so offset 21 `[незачем]` stays bracketed because station 16 clearly writes `e`). The manuscripts agree in 169 of 194 comparable positions.

The first collation gave 64 exact words. The revised [letter choices](sheet_readings.tsv) give 74 exact, 23 corrected and 5 doubtful or unread out of 102 cipher words (72.55% exact). Stop counts as a word. The 32 name markers and the clear service passages are excluded. Each corrected or doubtful word counts as a hole. Offsets, groups and indices start at zero. Square brackets in the letters column mark individual changes or supplies and braces enclose a surplus sign. The replay withholds each corrected or doubtful word in full. This avoids counting ustvpki by conflating u and v or zaprositte by removing t. Offset 345 (`cstoni`, [Эстони(и)]) stays corrected and offset 588 (`garanti`, [?гаранти(й)].) is bracketed as doubtful because both lack the required Russian final letter (compare `garantii` at offset 477). The remaining bracketed words are editorial proposals.

Run `python targets/chicherin1919no1576/replay.py` to reconstruct and re-encipher every cell and check the alignment, count and checksums. Run `python targets/chicherin1919no1576/check_order.py` with NumPy to compare the fixed order with 2,000 random orders and every pair swap, using the Stomoniakov Russian corpus via the ROSSIA replay. This comparison assumes the chosen width and alignment. It does not account for the initial search.

## Reading

The reporting name remains unidentified. Station 11 gives `eentrabalt`, station 16 `ce????ba?t`. The latter supports the initial c in [Ц]ентр[о]балт?. The o is editorial. [Fleet order 108](https://docs.historyrussia.org/ru/nodes/174061-prikaz-po-flotu-baltiyskogo-morya-o-vstuplenii-soveta-komissarov-v-upravlenie-flotom-i-rospuske-tsentrobalta-locale-nil-108-4-marta-1918-g) dissolved the Baltic Fleet committee on 4 March 1918. The name might have survived in informal use.

The predicate `sidiat esche v x revele` is intact. For [вз]ятые [?с], the manuscript has oxiatye h. Two other transcriptions begin vu and neither supplies z. Station 16 gives s at offset 176, but because this lone single-letter word stands directly beside conjectural [?взятые], it stays bracketed under the cross-station rule. Station 16's ipain at 127 gives the i in Кроникл, and lioxx at 124 supplies the o in the last стоп. These two choices combine the two receptions; without them, 72 words stand. Capture with Raskolnikov is conjectural.

Only station 11 and its relay give `gronioeb`. Station 16 has `or???oe?`. It differs at the beginning and gives o at 562, the only proposed repair it covers. The preceding granicy, the phrase покончить с and the following ее favor гр[а]ни[ц]е[й]?. The five doubtful words are the reporting name, взятые, с, границей and гаранти(й).

Анпра probably means the British government. The neuter verb and [earlier usage](https://istmat.org/node/44717) support the expansion. The first r is supplied from the second occurrence. Neither occurrence is preserved at station 16. The following укажите favors the imperative запросите нас. The transcription has запросит{т}е, with an extra т. The text gives востоке without a preposition, so the precise location of the strip is uncertain.

### Comparing the hands

The readings of station 11 in the original alignment, including the two independent readings of the same image, remain beside the revised column. The extra copy was made knowing the two disputed phrases. Upper case in that copy indicates higher confidence. The typed relay copies its source and is not another vote. The original page files are unchanged. The letter choices were made with the proposed words in view.

I compared every group beginning with c or e in the station 11 transcription. The small dark heads of 44, 71 and 120 resemble the c of 94. Treating 44 and 71 as c gives Эстонцы and the opening of the still uncertain name; station 16 agrees at 71 and clearly writes open-loop e at 120, so offset 21 ([незачем]) stays bracketed under the cross-station rule.

[Measurements](initials.tsv) give the coordinates of each head in the 2480 by 3990 image on p. 105. For each red intensity threshold from 96 to 200 in steps of 8, I measured enclosed light areas within a 76-pixel square about the center. I took the largest area with a centroid within 13 pixels in mean absolute coordinate distance. I repeated the test with one, two and three iterations of binary closing using the four edge neighbors. Each letter was compared to the nearer median area, excluding that letter and the three disputed initials. All three look like c under all four settings. Of the other twelve initials only 94 changes class, with the largest closing. This describes the hand on this sheet. It does not establish what was transmitted.

Inside groups, ligatures make this test unreliable. In 23 (ueecc) the middle sign is ambiguous between c and e and stays bracketed as [частично]. Without the disputed initial at 44 (Эстонцы) the count falls to 73. The lower-case e of the additional copy at 32.2 is insecure under a descending stroke. I keep покушаемся in brackets.

The [Feilding Star, 27 February 1920](https://paperspast.natlib.govt.nz/newspapers/FS19200227.2.37) associates Copping with the Daily Chronicle. That later report supplies neither the final vowel of the name nor the circumstances of this earlier refusal.

## Transcription doubts

- nxec and ptan-p (p. 105, groups 0 and 5) - read: ?nxec and ptanp. Checked: image, decode, transcription. One reading gives five signs in the first group. The position of the gap and the terminal a of the second Anpra are uncertain.
- ctmki, brtee and ctihe (p. 105, slots 1, 3 and 94) - read: as shown. Checked: image, decode, transcription. The barred t follows c. The r lacks a dot. These were corrected on reinspection.
- sxcao and tdsio (slots 43 and 48) - read: five letters each. Checked: image, decode, transcription. The possible extra strokes do not establish the b in Изборск.
- scvey (p. 105, group 69) - read: scvne nyvey from p. 76. Checked: image, decode, transcription. The neighboring groups align on both sides of the short run.
- uihrd, ayhke and leaxt (slots 73, 106 and 119) - read: as shown. Checked: image, decode, transcription. Station 16 supports i in uihrd and x in leaxt. The overwritten x on p. 105 alone remains unresolved. The h in ayhke is clear on enlargement.
- sheet_readings.tsv (12 cell revisions on p. 105 and p. 76, including initials 44.0 and 71.0) - read: as listed in [sheet_readings.tsv](sheet_readings.tsv). Checked: image, decode, transcription. Two selections come from station 16 (p. 76: slots 124, 127) under the cross-station rule; ten re-read Folkman's hand on p. 105 with crop comparisons against clear c/e controls (initials.tsv). Offsets 21 (120.0, station 16 clearly writes e), 176 (111.1, lone single-letter word beside conjectural [?взятые]), 345 (`cstoni`, [Эстони(и)]), 446 (23.2, ambiguous internal c/e), and 588 (`garanti`, [?гаранти(й)].) stay bracketed.

[Disputed manuscript signs](second_look.tsv) lists all 25 disagreements where Neon and Sol agree against the original main transcription. The additional transcription is from the same image. Lower case marks less certain signs. M11 and M16 denote the manuscripts and T11 the station 11 relay.

## Remaining gaps

- The reporting name and the circumstances of the sailors’ capture - blocker: needs-physical-access. Station 16 covers only fragments. A further reception or the sending copy is needed to distinguish the readings.
- The frontier wording, the abbreviated government name and other bracketed repairs - blocker: needs-physical-access. The relays copy the same two receptions. No third reception turned up to settle the missing or conflicting signs.

## Escalation

- [x] siblings – Searched all fourteen parts of I.301.8.653 and I.301.8.660 by page survey and OCR. Collated the two manuscripts and compared the typed relays. The nearby dispatches 1499 and 1586 use other orders. Series 77 is a different telegram.
- [x] clear-pages – Checked the heading, close and nearby material for a gloss or key. No matching clear copy or key sheet surfaced.
- [x] known-keys – The orders for dispatches 1499 and 1586 have widths 22 and 20. The width-26 order in the proposed ROSSIA extension differs from this one.
- [x] print – Checked the editions and indexes in [PRIOR_ART.md](PRIOR_ART.md). The Moscow files and full Polish volumes remain unavailable for comparison.
- [x] key-rebuild – Reversed the full permutation and checked every word against its grid positions.
- [x] retry – Compared enlarged images, alternate transcriptions and the decryption at disputed signs. The alignment preserves the differences.

## Sources and credit

Central Military Archive, Military Historical Bureau (CAW-WBH), Warsaw, Division II of the Polish Supreme Command, I.301.8.653/2, pp. 105 and 76, typed relays on pp. 71–73. [Archive scan](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=105) · [Catalogue 6239](https://cyphersolver.com/solve/6239.html). The same PDF has the other manuscript on p. 76 and the relays on pp. 71–73.

Daniel Bourdeau and contributors catalogued the Polish intercepts. The columnar search and controls build on the [Stomoniakov solver](../stomoniakov1921/NOTES.md) by tttzqw with Gemini 4 Carbon.

## AI disclosure

Claude Fable 5.2 recovered the order and collated the manuscripts and relays. Gemini 4 Neon and GPT-6.2 Sol separately transcribed the station 11 image without the key. OpenAI GPT-6.3 Astra checked the manuscript, the second station’s coverage and the four doubtful words, and prepared the edition and replay. Craig Vander Galien directed the work and takes responsibility for this submission. OpenAI Codex rechecked the two manuscripts, measured group initials and revised the collation and replay. Google Gemini 4 Neon verified the p. 105 initial crops against controls, withdrew offset 345 (`Эстони`), and updated the notes and profile.
