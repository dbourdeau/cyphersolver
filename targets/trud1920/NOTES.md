# Soviet TRUD field radiograms, June–July 1920

Status: read in part.

Pairs of digits stand for Russian letters. TRUD was a Red Army field cipher of the South-Western Front in the summer of 1920; two of the sheets name it in clear ("kawycki trud kawycki" on 6964, "trud" on 6965). The table comes from the Polish cipher office's pencil decipherment of another TRUD radiogram, catalogue 6986 (relay 324 of 12 July 1920). The original entries 6957 and 6965 write every number one higher than 6986 does. At this setting, a written pair p is read as the table letter at p + 99 (mod 100), "shift 99". The pairs restart after every figure or word sent in clear and after zero padding. Another telegram of the same days, 6964, reads the same way but is not included (its directive number and surnames are not settled). The NATISK table of [natisk1920](../natisk1920/NOTES.md) is a different table, so TRUD has its own folder.

The p-numbers below refer to the first PDF page in I.301.8.667 part 2. The additional messages use the known TRUD table at shift 0. Only the surviving parts are counted. [Evidence for printed priority and unchecked pages](PRIOR_ART.md#the-additional-intercepts-in-i3018667-part-2).

| Item | Date | Correspondents | Exact words | State | Contents |
|---|---|---|---:|---|---|
| [6957](https://web.archive.org/web/20200704002911id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_667_1.pdf#page=122) | 30 Jun 1920 | staff of the 12th Army (OVU) → 8 NQ, 3 GA, 8 DA | 23 of 25 (23 of 24 actual words) | read in part | By order of the army commander, report by 12 o'clock on 1 July the returns of trophies for 1–30 June; signed Sedachev, chief of staff of the 12th Army, and Krauklis. |
| [6965](https://web.archive.org/web/20200703191912id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_667_2.pdf#page=33) | 3 Jul 1920 | field staff of the 1st Cavalry Army (PRIMA) → KWINTA, no. 90, part 1 | 12 of 26 | read in part | From Novograd-Volynsk: a unit reached and occupied the district of Gorodishche, Andruseev and Sinev; after a gap in reception, Goshcha and Simonovo, and contact with the 44th Rifle Division. |
| [p020](https://web.archive.org/web/20200703191912id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_667_2.pdf#page=20) | 3 Jul 1920 (received) | 3ga → Ovu, part 3 | 36 of 71 | decoded, not read | Tentative interpretation. Part of a divisional order mentioning Olevsk, Perga, Sushchany and Begun. [Draft Russian](telegrams/p020/reading.md) · [Draft English](telegrams/p020/translation.md) |
| [p045](https://web.archive.org/web/20200703191912id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_667_2.pdf#page=45) | 1 Jul 1920 | Ovu → 8dn / 8da, no. 98 | 25 of 33 | read in part | Army headquarters rebukes a division for radio silence and calls for urgent action. Signed Sedachev and Krauklis, enciphered by Vanin. [Russian](telegrams/p045/reading.md) · [English](telegrams/p045/translation.md) |
| [p094](https://web.archive.org/web/20200703191912id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_667_2.pdf#page=94) | Jul 1920 (undated) | Ovu → 8da, part 1 (corrected form) | 17 of 41 | decoded, not read | Tentative interpretation. A conference of political departments is announced for 8 July, probably at Korosten. The agenda breaks off. [Draft Russian](telegrams/p094/reading.md) · [Draft English](telegrams/p094/translation.md) |

Only 6957, 6965 and p045 count toward the reading total of **60 of 84 estimated cipher words (71.4%)**. The exact matches in the drafts for p020 and p094 are shown for checking and excluded from both totals.

**Limits of the check on p020 and p094.** The pencil on p. 17 supplies a table value in another dispatch. No parallel wording was found for either page. An earlier local test chose the shift from the first cipher run and scored the later runs for letter order and dictionary coverage. It used an earlier transcription and table. Parts of both messages had already been screened, including later figures. There was no public freeze.

The test's dictionary matches include *занять* and *участок* on p020 (segment 4 in this edition), and *работе*, *первое* and *второе* on p094 (segments 5 and 7). These strings survive unchanged. The test selected *двум* and *полка* inside the proposed *двумя полками*. It cannot verify that wording or the English. The corrected *дивизии* after *tok* on p094 was absent from the earlier output. Both drafts remain **decoded, not read**.

**Counting rule.** Each exact word of the cipher segments (`strict_words.tsv`) is one read word; the other letters count as one hole per L letters in each run, rounded, where L is the mean length of the telegram's exact words (the rule of natisk1920). In 6965 the 12 exact words include the one-letter words *и* (twice) and *с*. We also count *к* and *о* as words in 6957. For 6957 and p045, each received twice, a letter counts as received when it stands in either copy. A remaining span counts as at least one hole. A single figure left before pairing restarts counts as an unread position. Exact-word offsets are zero-based, end excluded. The edit lists number pairs from one. `replay.py` measures these figures and checks them against profile.json. [6957 Russian](telegrams/6957/reading.md) · [English](telegrams/6957/translation.md) · [6965 Russian](telegrams/6965/reading.md) · [English](telegrams/6965/translation.md).

Grzegorz Nowik (2004) quotes the trophy-return order in 6957 and passages of the 3 July operational report matching 6965 in Polish. He also records the Cipher Bureau's distribution of the TRUD key on 7 July. *Bitwa o Ukrainę*, part 3/2 (Nowik and Tym, eds., 2020), prints the Bureau's Polish translation of the 10 July report used here as source 6986. This edition contributes the digit transcriptions (with two copies collated for 6957), the partial Russian readings, and the pair-table reconstruction, corrections and shift evidence from the archive. The printed excerpts were found after the readings. [Publication evidence](PRIOR_ART.md#polish-editions).

## The table

`frozen/key.json` holds three layers:
- **gloss**: the 37 pairs that carry one letter each in the Polish pencil gloss on 6986 p. 45 (`frozen/gloss_p45.tsv`, as transcribed by an earlier lane; uncertain letters and overwritten digits left out).
- **corrected**: 85 is л, not т. The gloss has т for 85 once, in пять; 44 places need л (июля, полк, Малынская, Новоград-Волынск, занял…).
- **added**: nine values found from contexts: 37 с, 29 к, 59 ш, 67 м, 73 ю, 43 у, 65 щ, 27 и, 23 е. `evidence/table_values.txt` lists every occurrence in 6986 and in the three telegrams of 30 June–3 July. Most of them occur in 6986 many times (с 33, к 25, м 13, ю 8, ш 7). The weakest are 27 и and 23 е (three and four occurrences, one of them in 6965) and 65 щ (two in 6986).

The supplement [key_667.json](frozen/key_667.json) keeps `frozen/key.json`, the gloss transcriptions and `frozen/SHA256SUMS` untouched, and supplies the contemporary 29-letter Polish Cipher Bureau TRUD base chart (`chart_631`, all odd numbers 13..87) from CAW I.301.8.631/2 pp. 30 and 66 (confirmed +2 by *Trud III* on p. 15 and +3 by *Trud IV* on p. 16). It retains **87 = ф** and **83 = ц** (already attested in 6986 p. 113 and p. 17; written 89 on the Hughes relay stays unvalued), establishes **53 = х** (resolving *трофеях* in 6957 via written 54 at shift 99, corroborated by CAW 632/3 p. 30 *wiadomości o trofeach*) and **77 = ж** (resolving *желания* in p045 and *продолжая* and *поддерживая* in p020, and independently confirmed in sister target [trud1920no39](../trud1920no39/NOTES.md) *Укажите* and *Житомир*), and retires blank chart cells 23 and 27 along with 19 unattested or mis-shifted gloss pairs from p. 45. Retiring blank cells 23 and 27 withdraws *связ[и]* and the first *ч[е]тыре* in 6965 from strict credit; pair 19 stays unvalued, so *Олевс[к]* remains bracketed. [Table evidence](evidence/table_values.txt) lists the figures and witnesses.

The counts use the full table. The values added from contexts that include these telegrams make some of their exact words partly self-supporting (for example сообщите, which needs 65 щ). The shift comparisons use the original gloss layer alone. The segmentation and readings were already known when these controls ran. They are internal checks, with no public held-out claim.

## Verification

Run `python3 targets/trud1920/replay.py` from the repository root. It checks the frozen files against `frozen/SHA256SUMS`, rebuilds the gloss layer from p. 45 and tests it on the separate gloss of p. 47 (27 of the 29 letters whose pair it has). It then checks every tape's segments against its transcription, decodes them and the exact words, measures the counts, and scores the text with a Russian letter-trigram model (the Wikipedia corpus of stomoniakov1921, reduced to 30 letters as in natisk1920/check_blind.py):

| Item | Shift | Gloss alone (bits) | Best other shift | Extended table (bits) | Best of 1,000 shuffles |
|---|---:|---:|---:|---:|---:|
| 6957 | 99 | 39.2 | 5.4 | 97.3 | -27.5 |
| 6965 | 99 | 32.1 | 3.2 | 16.9 | -27.6 |
| p020 | 0 | 89.1 | 2.3 | 175.7 | -156.0 |
| p045 | 0 | 61.5 | 3.9 | 128.6 | -67.4 |
| p074 | 0 | 58.5 | 3.6 | 116.8 | -63.9 |
| p094 | 0 | 51.1 | 4.3 | 109.8 | -78.5 |

The shared replay checks the displayed words and marked gaps. For 6957 it uses the primary reception except for the second cipher run, where the other copy preserves *командарма*. The profile uses the standalone count, which estimates how many words each gap represents.

The Russian controls score the receptions of no. 98 separately. After excluding the second 75372 on p. 45 and the repeated seven groups on p. 75, the two copies align throughout. Segment D records both repeats. A C line starts a fresh run except across D. In a damaged group the last unmatched digit stays visible as # in the literal output. A proposed restart is an editorial decision.

**No. 98 collation.** Entries below are segment.pair, first / second. All other aligned positions agree. The shared replay takes 2.40 (54 → 55 = р) and 2.59 (18 → 13 = е) from p074 for радио and бездеиствует; under `chart_631`, both 54 and 18 are unvalued, so both substitutions change the decoded letter.

- 1.6 52/54, 2.6 47/57, 2.40 54/55, 2.59 18/13.
- 3.1 29/19, 3.11 55/5?, 3.12 47/?7, 3.55 25/23, 3.62 54/55.
- 6.3 59/79, 6.46 55/54. See the [second reception](telegrams/p045/second_copy/transcription.txt) and [literal decryption](telegrams/p045/second_copy/decryption.tsv).

Other checks on the original entries:
- **The primary copy of 6957.** The reading was made on the second copy of 6957 (.667/2 pp. 72–73, read by the reading lane). It emended nine pairs from the sense. The catalogue's primary copy (.667/1 pp. 122–123, station no. 7, operator Fabia) was not reachable for that lane; it was read for this edition and collated (`telegrams/6957/primary_copy`). It has the emended number itself in eight of the nine pairs: 68 (часа[м]), 74 (*июля*, read as 87486 rather than 87786 on p. 122 and confirmed by an independent blind reading), 22 (сведени[я]), 26 ([о]), 56 (т[р]офеях, two digits not received in the second copy), 76 (о[т]), 34 (о[д]ин), and 48 (краукл[и]с), leaving *п[р]иказанию* (26 in both copies) as the sole open word in 6957 (23/24 actual words, 23/25 by the gap estimator). Together with the 29-letter Polish Cipher Bureau chart in CAW I.301.8.631/2 pp. 30 and 66 (`53 = х`, `77 = ж`; blank cells `23`, `27` retired), this resolves *трофеях* (6957), *желания* (p045), *продолжая* and *поддерживая* (p020), while withdrawing *связ[и]* and first *ч[е]тыре* (6965). It writes 80216 where the second copy has 30266, so the first group of командарма stands only in the second copy.
- **The names.** Sedachev was chief of staff of the 12th Army; he also signs natisk1920's 6980. Krauklis signs as military commissar beside Sedachev in a 1920 document printed in *Гражданская война на Украине* (1967), as a Google Books snippet shows; the contemporary Polish Bureau translation (CAW I.301.8.632/3 p. 30) renders Krauklis's title as *W zast. kom. woj.* ("acting for the military commissar"). The places of 6965 are neighbouring villages on the Goryn (none was given to the decoder).

## Transcription doubts

- 6957, primary copy p. 122, row 3 group 3 - read: 87486; checked: image, decode, transcription; corrected from 87786 after direct and independent blind inspection of the scan (open-bowl 4 matching adjacent 46264, distinct from crossed 7), giving pair 74 (table 73 = ю, *июля*). The second copy has 84486.
- 6957, second copy p. 72, the damaged line - read: 62680 26000 76564 85026 86424; checked: image (review), decode; the review favours [1/8]6424, and the primary copy has 86424.
- 6957, primary copy p. 123, rows 1–2 - read: a repeat of 45882 38143 48240 14580 zapataa, put in brackets and struck through by the operator; checked: image, decode, transcription; left out (segment D), the pairs run on.
- 6965, p. 34 - read: 6568? with the last figure written over; checked: image, decode, transcription; the pair stays unread (котор[а]я).
- 6965, p. 33 - read: three groups marked not received ("- - - 46"); checked: image, decode, transcription; the cipher restarts after them and its first word lacks its opening ([…]оща).

- p020, pp. 20–22 - read: 13759 75513, 93585 and 17591 as written. checked: image, decode. The ambiguous 79{2/1}53 is read 79253 for по. Four question marks, ?2?98, 13?47 and ??336 remain uncertain. Preserve 92 5285 and the six figures 381179. Pairing restarts after the unmatched figures in 252 and 179.
- p045, pp. 45–46 - read: 772555, 54813 and the overwritten 37255. checked: image, decode, transcription. The second copy confirms the extra 5 in the first group, but gives 55813 for 54813. Both have a damaged opening and a short ending in следствия.
- p074, pp. 74–75 - read: 37253 at the right edge and 772555 on the next line. checked: image, decode, transcription. Keep 5??72. The repeat has 65672 and 54734 where the previous line has 55672 and 54737.
- p094, p. 94, line 5 - read: 76347 and 73347. checked: image, decode, transcription. Before tok, 25 47 57 47 63 47 47 yields оивизии, hence [д]ивизии. After tok, 33 47 57 47 63 47 47 gives дивизии exactly.
- p094, p. 95 - read: 71733, ?7925 and 94747. checked: image, decode, transcription. The beginning of ?7925 is the operator’s question mark. The marks in 2529?, 25?72, 7476? and ?133 remain unresolved.

## Remaining gaps

- Unread stretches in 6965 (including written 28/24 on blank cells 27/23 in *связ[и]* and *ч[е]тыре*) - blocker: too-short. Pair 53 = х from CAW I.301.8.631/2 pp. 30 and 66 resolves *трофеях* in 6957, and 77 = ж resolves *желания* (p045), *продолжая* and *поддерживая* (p020).
- 6965, three groups not received, one figure written over, and the unit named before the cipher - blocker: illegible; the operator marked the groups as not received; no second copy of radiogram 90 is known in the volume.
- 6965, part 2 of radiogram 90 - blocker: needs-physical-access; it is not on these sheets or the neighbouring pages of .667/2.
- 6957, *п[р]иказанию* (sole remaining open word) - blocker: needs-physical-access; both copies write 26 for 56 (р). Primary copy p. 122 reads 87486, resolving *июля*.

- p020 (PDF pp. 20–22) - blocker: illegible. Missing figures on pp. 20–22, irregular groups and the broken ending. No other reception of this part was identified.
- p045 (PDF pp. 45–46 and 74–75) - blocker: too-short. Both receptions leave the opening and the end of следствия defective. Neither preserves the missing letters.
- p094 (PDF pp. 94–95) - blocker: illegible. Unreceived figures, a damaged line on p. 95 and a break in the agenda. No parallel of this part was identified.

## Escalation

- [x] siblings — The table is read off the gloss on 6986 and reads 6957, 6964 and 6965 at shift 99 (6964 is not included; its directive number and surnames are open).
- [x] clear-pages — The clear words of each tape (stations, numbers, hour, the cipher name TRUD) are kept in the readings and agree with them (6957: 12 before часам, zpt between the signatures; 6965: Novograd-Volynsk in the heading and in the cipher).
- [x] known-keys — The NATISK table of natisk1920 does not read these tapes at any shift: its best trigram gain over all 100 shifts is 4.4 bits on 6957 and 2.9 on 6965, against 39.2 and 32.1 for the TRUD gloss table at shift 99.
- [x] print — Searched the Google Books feed in Russian and Polish, Zenodo, GitHub and Cyphersolver. Nowik (2004) and *Bitwa o Ukrainę*, part 3/2, yielded the excerpts in PRIOR_ART.md. Full pages of those volumes and *Bitwa o Ukrainę*, part 3/1, Nowik's 2010 annex, *Krasnyi arkhiv* (1941) and the 12th Army document collections remain unchecked.
- [x] key-rebuild — The gloss layer is rebuilt by replay.py and tested on p. 47; the old table and the two additional values are documented in evidence/table_values.txt.
- [x] retry — The catalogue's primary copy of 6957 was read and collated (12 December 2026). 6986 itself is not edited here: with the full table it decodes much further than the nine exact words of its earlier reading, but that edition has not been made.

- [x] parallels — Compared pp. 45–46 with pp. 74–75, the pencil on p. 17 and the two endings of 6986. Other parts of the division order discussed by Nowik do not supply the broken text of p020. No parallel in the material checked restores the agenda on p. 95.
- [x] editions — Searched the indexed text of Nowik (2004), *Bitwa o Ukrainę* cz. 3/2 and its combined indexes. Cz. 3/1 was not accessible. See PRIOR_ART.md for the pages requiring inspection.

## Sources and credit

The intercepts are held by the Central Military Archive of the Military Historical Bureau (CAW-WBH), Warsaw, records of Division II of the Polish Supreme Command, I.301.8.667 and I.301.8.671. The links lead to public archived WBH PDFs; [sources.tsv](sources.tsv) gives the pages and PDF digests. The Polish radio-intelligence staff took the intercepts and the Polish Cipher Bureau pencilled the decipherment on 6986 that gives the table. Daniel Bourdeau catalogued and vetted the intercepts; Marek Grajek described the collection ([Grajek](https://ecp.ep.liu.se/index.php/histocrypt/article/download/158/114/57)).

AI tools were used under Craig Vander Galien's direction. Codex (GPT-6.2 Sol) read the 6986 gloss into the first table. Claude Fable 5.2 found the shift, corrected and extended the table, and read 6957 and 6965 from the scans. An internal OpenAI GPT-6.2 Sol review replayed every segment, re-read the disputed groups and recounted. Claude Opus 5.5 read and collated the primary copy of 6957, wrote the replay and packaged the folder. For the additional dispatches, Claude Opus 5.5 transcribed and read the sheets and drafted the translations. Gemini reviewed the scans, readings and printed sources. Codex supplied earlier partial transcriptions, collated the two receptions and prepared this edition and replay. All these model checks are internal. Responsibility rests with Craig Vander Galien.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Station Ovu to 8da, part 1, July 1920](https://www.ww1ciphers.com/m/4422) (his count: 100 of 101 (deciphered)). 70% of his words stand without brackets; our key on our transcription gives 20% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
- [Station 3ga to Station Ovu, part 3, 3 July 1920](https://www.ww1ciphers.com/m/4420) (his count: 136 of 143 (deciphered)). 77% of his words stand without brackets; our key on our transcription gives 37% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
