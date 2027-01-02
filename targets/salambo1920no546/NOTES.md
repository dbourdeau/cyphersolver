# SALAMBO 546 · Berlin to Chicherin

Status: in progress (decoded, not read as a whole; not written up, 15 December 2026)

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Read in part, positions 751–986 only.** The mission predicts that Piłsudski would lack a majority if the Sejm and Senate elected the president. The passage runs from `pri` to `kampanii` (zero-based positions). The dispatch goes on to allege that a deputy, possibly Kazimierz Lutosławski, made an appeal against Piłsudski. The wording is unusual and the allegation is uncorroborated. Outside this passage the fragments remain **decoded, not read**. All restorations count as holes.

[Russian](reading.md) · [English](translation.md) · [Word ledger](words.tsv) · [Original tape](original.txt) · [Collation](transcription.txt) · [Both decryptions](decryption.tsv) · [Order](key.json)

## Which sheets belong together

CAW-WBH, NDWP Division II, I.301.8.660/7, [PDF 68–70](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=68), reception 2891. The dispatch says 22 November 1920. I read the receipt as 24[?] XI at 13.05. The second digit has the open top of the 4 in `546` and `45937` on this sheet. The 7 at the end of `45937` has a separate crossbar. The alternative is 27 XI. The header says W 218 and spells 21997. The signature Kopp above the header closes the previous message.

The opening `prodno?erapiatsotso?vkpiat` agrees in 23 of 26 places with `prodnomerapiatsotsorokpiat`, “continuation of number 545”. [660/5 p. 127](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=127), sheet II of 2881, gives 545, the same dispatch date and the spelled indicator 45937. Compare the middle digit with 7 in 47889 above it. The closing 45937 immediately above 546 on p. 68 confirms the connection. The readings of the smaller Berlin service numbers are less certain.

[Page 71](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=71) begins different traffic, 2896. The top of [p. 72](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=72) bears III and 2881, matching 660/5 p. 127. This changes the catalogue's provisional extent. Appending those groups also worsened the training score under all 18 assignments of the tail columns and two blank positions.

## Recovery and controls

**Key recovered from ciphertext-only.** A direct tail loss, known outer orders and trials with permuted quintets failed to produce this passage. A flexible search over column starts indicated an internal loss. Simulated annealing on Russian four-letter probabilities allowed for confusions and marginalized missing letters. Training material included Russian Wikipedia, Soviet foreign policy documents II–VI and Moscow–Berlin. An early screen also used the five-letter model below.

From the 177 groups remove g23, mask g73 and g157 to five positions each, insert five unknowns between g152 and g153, then append 112 unknowns. This uses the final three digits of the indicator as the length. Of 997 positions, 870 carry letters. Each entry in `send_to_plain` gives the zero-based destination of the next transmitted block. Columns 0–8 have 39 entries, the rest 38. Columns 6 and 19 cannot be told apart here, because both blocks are lost; two other telegrams with the same order settle it (25 Dec 2026): column 6 is sent 25th and column 19 last (`kopp1920no750`, issue #3762; `salambo1920no513`, PR #3828). Column 8 retains only `rkiu`. Its reserve is blank too.

The 26-column order and layout were saved locally before scoring rows 26–38. Deleting g22 or g24 instead can tie the fit on rows 0–25. A gap at 760 instead of 755 ties there too. The fixed layout scored 0.3052 against a best −0.0265 in 23 shuffled training refits. Across 12 neighboring layouts the best real fit scored 0.3093 against −0.0305 in 19 shuffled refits. These figures are in the saved key record. The adopted fit keeps anomalous fields blank.

The original 271 visible letters of rows 26–37 give a five-letter score of +1.020618 against 10,000 random column orders (z = +11.27, none as high). Nine of 325 swaps tied or improved the score, all involving a blank column. Including the short row and permuting within equal lengths gave z = +10.41. Earlier width trials could expose all 278 reserve letters. Removing every position eligible for training across the final 12 layouts at width 26 left 130 of 271, z = +4.70. These are conditional comparisons. The order of events rests on the contributor's record. No public freeze or registered held-out result is claimed.

The sealed fit had zero input from the two masked groups. At column 25, rows 9–13, `sxwivg` fits `s x w w g` if the apparent `iv` is one cursive w. In column 9, rows 13–17, `tu?il` gives the t of `zavisimost` and i of `pilsudskogo`. Both checks depend on placement. Earlier raw and repaired layouts tried these letters, so this masking applies to the sealed fit only. Neither proposal enters the grid.

## Counts and reproduction

[passage.py](passage.py) compares equal-length proposals against reserve spellings, setting aside framing signs. “Close” allows at most one wrong visible letter with at least 75% of all letters matching, or no visible error and at least 70% matching. An erased letter never matches.

| Span | Exact | No visible error, original → scan | Close, original → scan |
|---|---:|---:|---:|
| All 44 reserve slots | 10 | 22 → 25 | 30 → 33 |
| 31 from pri to kampanii | 8 | 18 → 21 | 23 → 26 |

The exact reserve words are `v protiv pri i ne stop na deputat k i`. The internal review counted 27 clear training words, hence 57 clear words overall on the original and 60 after collation. Those counts allow partial spellings. The stricter read bar gives **22/140** on the original (12 + 10), **23/140** after collation (117 holes). The added literal word is `vopros`. The ledger estimates word boundaries in broken stretches, counts spelled stops, splits the two parts of national-democrats and treats the final trace as one unresolved slot of unknown extent. Recognizable strings in uncertain divisions still cost a hole. No exact word count for the lost material is possible. The generic replay omits eleven slots without a usable value and counts the abbreviation prod as a match. The ledger charges its expansion as a hole.

Run `python replay.py`, `python passage.py` and `python validate_columns.py` here. Replay checks both tapes in both directions. The stock substitution test in `docs/_validate.py` does not apply to positions. The column adapter uses its annealer and effort on all equal-length blocks, with the Stomoniakov five-letter tables rebuilt from the frozen Wikipedia sample. Six refits shuffle visible letters with masks fixed, using two starts each. The complete original scores +0.358804 (best refit −0.18595), the collation +0.409347 (best −0.20976). A fresh search from random starts on the actual collation reached only +0.26469. The limited refitter does not repeat the entire search.

## Transcription doubts

PDF page, cipher line and group within line start at one. Coordinates are approximate centres in percent from the left and top of the full page. Grid rows and columns start at zero. These are post-fit comparisons with enlarged scans. The original scores retain the earlier letters.

- g39 (68, 7.4, 65%, 88%) - read: pfcim for ppcim - checked: image, decode, transcription. Looped f gives r32 c16, `fra?cii`.
- g61 (69, 4.1, 16%, 42%) - read: eipic for eipie - checked: image, decode, transcription. Last c is open beside the initial e. It gives r30 c23.
- g62 (69, 4.2, 34%, 42%) - read: oniyh for oniyk - checked: image, decode, transcription. Compare h in tgswh. At r35 c23 it gives `p?kusheniw`.
- g121 (70, 3.2, 35%, 37%) - read: xesra for xesxa - checked: image, decode, transcription. Compare final r of kanmr. At r22 c24 it gives `vopros`.
- g123 (70, 3.4, 71%, 37%) - read: shmad for skmod - checked: image, decode, transcription. The arch differs from k in kanmr and a exits low. At r30 and r32 c24 these give `?okuchit` with g61 and `nasional`.
- g168 (70, 12.1, 17%, 88%) - read: saota for saoto - checked: image, decode, transcription. The last letter exits like the second. At r34 c12 it gives `?w?oslavskii`.
- g23, g73, g157 - read: axxxx, sxwivg, tuil - checked: image, decode, transcription. A possible cancelled a precedes aexpg. Both irregular groups stay masked. The gap after exiin is inferred.
- g31, g46, g55, g77, g100, g108 - read: okiin, kniga, vmuni, eisse, moacp, snaxu - checked: image, decode, transcription. The manuscript supports the retained letters despite difficulties in the resulting Russian.
- Receipt and service header (68) - read: 24[?] XI, Berlin [194?] - checked: image, decode, transcription. The day and the relay serial are less distinct than the dispatch date, number and indicator. The catalogue reads 291.

## Remaining gaps

- Lost tail - blocker: no-key-material. The order of columns 6 and 19 is known from two other telegrams, but both blocks are lost here.
- Damaged groups and the five missing cells - blocker: illegible. The manuscript cannot fix the lost letters or exact gap location.
- Positions 0–209, continuation of 545 and opening - blocker: needs-physical-access. The number and indicator link the wires. The missing letters and the nine-word gap after kak need a second reception or the Berlin file copy.
- Positions 210–359, Poland and France - blocker: illegible. Four masked positions from sxwivg and the first from tuil fall here. Their letter divisions and the lost column letters leave the intervening words uncertain.
- Positions 360–532, report about officers - blocker: illegible. The last masked position of sxwivg and three from tuil fall in the ten-word gap. Missing letters also affect the names and the words before oficer?v.
- Positions 533–668, break before vopros - blocker: needs-physical-access. The correction at g121 gives vopros. A parallel copy is needed for the preceding ten slots and the damaged political clause.
- Positions 669–750, Sejm and lead-in to pri - blocker: needs-physical-access. The fragments after protiv, including ?vebeniio and ?cna?o, do not identify the subject. No matching text was found in the available editions.
- Positions 751–822, election sentence - blocker: illegible. Three of the five lost cells in column 2 interrupt the words for election, Senate and majority. Supplied letters remain bracketed.
- Positions 823–986, meeting and appeal - blocker: needs-physical-access. The cited October report concerns a different meeting. A parallel text is needed to settle the deputy’s name and the wording of the alleged appeal.
- Positions 987–996, final trace - blocker: too-short. Only xpradsl?d? remains before the break. There is no following context to settle the word or its extent.

## Escalation

- [x] siblings. Compared 545 and 546, neighboring receptions and SALAMBO 501, 502 and 551. The 45937 tie identifies the continuation.
- [x] clear-pages. Inspected the adjacent sheets and reception numbers. The translation search found no corresponding passage.
- [x] known-keys. No attached key is catalogued. The 26-column order from 6758 gave −0.3001 on the same layout with different physical boundaries.
- [x] print. Checked the diplomatic collections and the October meeting report. [Searches and limits](PRIOR_ART.md).
- [x] key-rebuild. Compared shifts, disrupted groups, losses, neighboring cuts and fixed-width refits.
- [x] retry. Collated all three sheets and retested the same order with six group changes, five affecting reserve rows.

## Credit and AI disclosure

Daniel Bourdeau located and catalogued this intercept. Polish radio staff preserved it and CAW-WBH supplied the scans. Earlier SALAMBO work by Andrew Beling and Craig Vander Galien concerns other orders. The Stomoniakov solver and Russian corpus from tttzqw with Gemini 4 Carbon and Wikipedia contributors underlie the controls. Craig Vander Galien directed the work. OpenAI Codex recovered the order and prepared the reading and replay. Google Gemini reviewed the scans, proposed corrections and tested the order. All model reviews were internal.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Berlin mission to Georgy Chicherin, 22 November 1920](https://www.ww1ciphers.com/m/15322). 39% of the words of his text stand without brackets. Our own key on our own transcription gives 25% letter for letter. State kept.
