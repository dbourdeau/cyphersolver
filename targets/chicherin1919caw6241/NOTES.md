# Chicherin to Litvinov, 17 December 1919 · Copenhagen series 82

Status: decoded, not read as a whole (114 of 316 estimated cipher words, 36.1%, below the 40% read-in-part bar; partial readings of both continuations and one radio fragment in the opening). Key recovered from ciphertext-only.

The opening gives the radio call sign **MSK** and the word **только** (“only”). The damaged passage mentions a radio station, metres, a damped signal and call signs. Neither the wavelength nor what the station could do is secure in the opening. The earlier isolated words before this passage remain tentative. No connected reading of the first twenty rows is claimed.

The first continuation reports transfers to Reich through Osipov and Rotkegel, funds carried by Gruzenberg and instructions about the Dutch bureau. The Comintern favours admitting the German Independents without their right, Kautskyan wing, but will wait for their official declaration before replying. The last passage denies granting authority to [Kibich?] and Kagan.

The second continuation says that food and medicines will be permitted across the [Finnish?] border. The Helsingfors paper *Rassvet* [reports] that Danish volunteers [are going] to Murman. In answer to an inquiry, the wire switches to English. It gives a wavelength of 5,000 m, power in the antennae of 70 to 100-odd kW, damped spark and an antenna measurement of 100 m. It lists times for sending press news abroad in Middle European time. No hour is secure. The closing instruction is to buy books and journals on science, technology and medicine, works on radio engineering, and stationery.

The reading leaves 194 of 675 cells in this part unread or doubtful. These include most of the opening lines, names, the route, the person behind the inquiry and the increment above one hundred. Of the measurements, only the number word *seventy* is wholly received. The expression before the second *antennae* is doubtful. The report of the volunteers does not establish that they travelled.

[Russian and English wire text](reading_ru.md) · [English translation](translation_en.md) · [Unedited decryption](decryption.txt) · [Letter evidence](alignment.tsv) · [Prior searches](PRIOR_ART.md)

The amounts are the sender's report. The first two have no stated currency. After six hundred, *tysiac* lacks the final h of *tysiach*. The later *reiha* needs a supplied h. Both remain doubtful. The letter b in *bez* (without) is supplied. The text gives only Gruzenberg's surname. Mikhail Borodin used that surname and travelled to the Americas in 1919. The [next day's cable](PRIOR_ART.md#the-next-cable) also mentions Gruzenberg and the Dutch bureau. Neither point establishes identity, delivery or the sums.

## Cipher and key

The sheets give Polish radio 228, Copenhagen number 82 and indicator 41675. No Moscow dispatch number appears. The last three digits suggest a trial length of 675 letters per part. For the first continuation both receptions begin *mapas* after the repeated indicator. These letters fill the start of column 2. The [key](key.json) gives the plaintext columns in transmission order, starting at zero. Written from one, D27 is

    2 5 9 12 1 6 8 13 15 19 23 16 26 27 25 4 11 14 20 22 21 24 3 10 17 7 18

The original search varied the width and permutation using transliterated Russian letter sequences. Its 25-column mask scattered across the 27-column result, isolating no complete word. A later search recovered D27 with the first ten rows removed but failed with the last ten removed. No blind prediction is claimed.

Claude Opus 5.5 recovered D27 again by beam search over the 27 slices of 25 letters. The accompanying [search replay](check_order.py) uses the first transcription, with no crib, edition, fixed first column or known order in the search. It keeps 3,000 paths by bigram and trigram likelihood. Scoring within rows alone ranked the correct path second. Including the trigrams across the row breaks puts it first. This reconstruction was checked with the order already known.

The replay also compares mean log₁₀ four-letter probabilities on intact windows of the revised first continuation. All 351 single swaps lose on the composite and separately on M, F and K. On N four swaps score higher. They move columns affected by the two long losses. N alone cannot decide those placements. The order shares eight directed joins with [no. 53](https://github.com/dbourdeau/cyphersolver/pull/2012) in transmission order (1→6, 3→10, 4→11, 6→8, 7→18, 8→13, 17→7, 25→4). A relationship is possible. The keys differ.

## Sheets and collation

The Polish Cipher Bureau intercepts are held by the Central Military Archive of the Military Historical Bureau (CAW-WBH), Warsaw, I.301.8.653/2. The public PDF is linked from [catalogue 6241](https://cyphersolver.com/solve/6241.html).

- N, Nowoświęciany 1314, [pp. 20–21](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=20). The relay is dated 18 December. N is the typed relay of station 16’s reception, also preserved in M.
- K, Kołomyja 191, the typed copy of F, [pp. 69–70](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=69). The beginning is missing. The end gives the signature and 17 December.
- F, Folkman’s station 11 manuscript, [pp. 107–108](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=107). The close reads “11 stop 18/XII stop” with Folkman’s name. K has “11 stop 18/12 stop” and “radiostacya 11 kolomyja”. Both record the same interference and stray *schun die*.
- M, station 16 manuscript, [pp. 114–116](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=114). Its first continuation ends with eixxr.

The [first pass](first/transcription.txt), [scan corrections](collation.tsv) and [transcription](transcription.txt) retain the written groups. The first pass covers M, K and N. The revised transcription adds F directly from the two manuscript pages. The scan table numbers groups within each source section. The [collation by transmitted field](stations.tsv) numbers aligned fields separately in each part. Question marks preserve damage. Groups of irregular length are masked unless a placement is specified below. The [ciphertext](ciphertext.txt) and decryption separate the three parts by blank lines.

There are two receptions and four documents. Only station 11 preserves the second continuation, in F and K. No second reception checks its losses.

The first continuation uses M where available, preferring K for M c against e, u against n and fields 130–133, then F at 20, 117, 131 and 133. M ends two groups early. In N omit the false start *oeld*, allow for losses at 48–52 and 113–117 and leave 134–135 empty. In K allow three absent groups after *ainea* and two fields at the dots before *peosx*. The four F readings turn *komitet*, *shvedy*, *povez* and *priniatie* into exact words without changing the proposed text.

## Opening · probable restart at station 16

After removing the relay’s extra *eltlyd* in N, both M and N have 70 groups. Two groups near fields 34–38 appear to be a false start. The forms have no deletion mark. The score comparison supports a restart, but the precise two surplus groups are uncertain. The edition replaces fields 35–38 by two blank fields in both copies. This leaves 68 fields, a gap of 40 fields, and the 27 fields preserved by station 11. The composite takes M before N and F before K, using the second copy only where the first has a gap.

[The restart check](check_restart.py) scores only plaintext rows 1–20 under D27. It sums over unknown letters within each row with the Russian model from the Stomoniakov corpus and compares against a uniform alphabet. The best of 70 single omissions gains 1.18 log₁₀ units over no omission. The best of 2,415 pairs, 37–38, gains 57.04. Omitting 35–36, 35 and 37, or 36–37 gains 52.22. These are comparisons of layouts after inspection of the message. They do not establish precisely which groups the operator repeated.

Without the restart, cells 638–640 and 663–667 give *msc* and *kilke* in the earlier edition. With the restart, the fourth signs in fields 125 and 135 of F and 50 of M give *msk*. All five letters of *tolko* also survive. In *me[t]ro[v]* and *zatuc[hai]us[c]h[a]ia* only lost letters are supplied. The phrases for “radio station” and “call signs” require corrections. The English passage in the second continuation and the [later schedule](PRIOR_ART.md#radio-fragment-in-the-opening) cannot fill the opening’s gaps.

## Second continuation and interference

The 119 surviving groups leave 16 missing. Place 12 before the first surviving group, one beside *sifxa* and three after the 18 groups at the foot of p. 107. Leave both fields 20 and 21 blank since the internal loss is unmarked. Resume with *eomia* at 35. Insert nothing at the interference note after *ennkt*. The composite uses F, filling unknown cells from K. Both spellings remain visible in the alignment.

The earlier trial with four losses at the page turn displaced part of column 1. The [layout test](check_layout.py) compares 1,048 placements. It distributes the losses between the start, the page turn and the break after *ennkt* (zero to three there), allowing at most one additional loss at any of the 17 internal boundaries on p. 107. Russian and English four-letter models switch language with probability 0.001 per letter. A forward calculation sums the probabilities over the unknown letters.

On both F and the composite, a loss immediately after *sifxa* ranks first. The earlier 12 + 0 + 4 layout ranks 17th. On this transcription a loss after the next group, *vmsvv*, runs close, within 0.6 log₁₀ units. That would put field 22 in doubt as well. All five cells it contributes already belong to corrected or unread words.

Scoring only complete four-letter windows had favoured eight swaps in the earlier comparison. Moving empty columns changes which windows count. With the missing letters summed out and fields 20–21 masked, none of the 351 swaps or 200 random orders beats D27 on either input. Exchanging the two entirely lost columns, 2 and 5, produces the sole tie. This tests the order and layout. It cannot recover absent letters.

## Transcription doubts

- Opening, M p. 114 field 35 - read: ttchu or ttehu. Checked: image, decode, transcription. The loop may be e. Both landing fields are masked. N is a relay of the same reception.
- Opening, M p. 115 field 66 - read: utsxh. Checked: image, decode, transcription. The small loop belongs to the cursive s in the revised reading. The first pass and N have utosxh. The six-letter group in N is masked.

- Opening (M p. 114, N p. 20) - read: ucivi in M, ncivi in N. Checked: image, decode, transcription. The manuscript's initial stroke resembles u. The service references differ too. Retain both 5292 and 5992 as doubtful.
- First continuation (K p. 69, fields 18, 31, 34, 44, 47, 60 and 85) - read: xmoer at 31. Checked: image, decode, transcription. The round o matches the typed form. The damaged d/i in t?ts, dots by rp and rh and isolated faint signs stay masked. The position of rh within its group is tentative.
- First continuation (M p. 115, fields 10, 27, 29 and 47) - read: x?kds, ussmn, nukup and heuxf. Checked: image, decode, transcription. Compare the crossed x in oxpmk. The next letter may be u or n. The cursive u/n and h/k distinctions remain weak. N supports the latter readings in part.
- Page turn (M p. 116, fields 72, 95–97) - read: yacai, xipvz, vxmtz and oohrm. Checked: image, decode, transcription. The fourth sign at 95 resembles o or v. N gives v. The second sign at 96 crosses like x. K lacks these last three fields.
- Close (K p. 70, fields 107, 117, 130–135) - read: t?tdi, l?lsu and ikivr scxtg iczyx rokn ouhia niikr. Checked: image, decode, transcription. Keep the weak strokes unknown. The four letters of rokn align as ro?kn opposite M and N eixxr. The n is visible in F.
- First continuation (F p. 107, fields 2, 12, 13, 38, 94 and 105) - read: lcheo, bocci, alcca, cizao, ainca and pcosx. Checked: image, decode, transcription. K often types e for a crescent c. Unresolved c/e strokes remain ? in F. Field 76 may be rosro, but the loop could be e as in K. Leave the o in raboty supplied.
- First continuation (F p. 107, fields 20, 117, 131 and 133) - read: ŭmnts, lkdsu, csxtp and ronkn. Checked: image, decode, transcription. After the marked u come three arches and then two. K has unnts. The d loop, descending p and n before k supply letters the typescript obscures. The short groups at 15–17 stay masked. F has xipoz v?mtz oo?rm at 95–97 where K skips a line.
- Second continuation (F p. 108, K p. 70) - read: kghmg, miior, lnaid, rsdre, tdoty, erdms, tdell, aftŭi, egkte and dknda at 37, 45, 50, 52, 54, 57, 69, 87, 105 and 135. Checked: image, decode, transcription. The three arches and tall l give *middle*, the two k strokes give *nauki* and *knigi*, and the looped f agrees with K in *gelsingforskii*. Field 43 reads xpevs in both, where the reading wants xepvs for *wavelength* and *power*.
- Second continuation (F and K, fields 40, 59, 61, 70, 81, 108 and 118) - read: mask irregular groups, including msrw and aiii. Checked: image, decode, transcription. K gives six letters at 40, 61 and 81. F has an overstrike at 40 and five signs at 61 and 81. The end of 108 may be np but is overwritten. At 118 the possible r resembles z. Keep *hundred*, *damped* and the first *from* corrected.

## Word counts

| Part | Exact | Corrected | Unread or doubtful (est.) | Total (est.) |
|---|---:|---:|---:|---:|
| Opening, fragments | 5 | 10 | 91 | 106 |
| First continuation | 75 | 13 | 8 | 96 |
| Second continuation | 34 | 47 | 33 | 114 |
| Whole dispatch | 114 | 70 | 132 | 316 |

The whole-text count includes isolated words in damaged passages. Three stops, MSK and tolko are exact in the opening. The former stop at 547–550 now needs a letter. The last gap of the earlier edition is now divided at cell 566 and the radio units are counted separately. The 202 estimated holes include 70 corrected words, 19 doubtful [?word] readings, 27 shorter unsegmented gaps of 1–16 cells counted as one word each (extent unknown where words run together), and estimated word counts [… 3], [… 15], [… 12], [… 16], [… 26], [… 8] and [… 6] (86 estimated unread words in place of 7 bare marks) across the seven multi-word unread stretches of 20–160 cells (opening 10–29, 39–134, 144–215, 226–328, 333–492, 497–546; final 1–38), rounded from cell length divided by 6.26 (the mean cell length 1,270 / 203 of the dispatch's segmented words). Sizing those seven multi-word gaps moves the whole-dispatch count from 114 of 237 (48.1%) to 114 of 316 estimated words (36.1%, below the 40% read-in-part threshold; sizing only the 365 received non-? cells in those seven stretches likewise gives ~114 of 288, 39.6%). The alignment gives one-based inclusive cell ranges by part, with the first continuation labelled body. A word is exact only if each letter occurs at that cell in at least one copy and the interpretation is secure. Separators and clear text are excluded. The replay declares differing received letters as alternatives for the same position. Square brackets in the evidence column mark individual supplies, braces mark doubtful interpretations.

## Remaining gaps

- Opening - blocker: needs-physical-access. No surviving overlap secures the join across the missing middle. Neither copy settles the exact pair of surplus groups, the wording before MSK or the verb after tolko. A longer reception or sender's copy is needed.
- First continuation - blocker: needs-physical-access. Damage and conflicting receptions leave the run after America, the other marked words, tysiac, reiha, the Swedish name and the final names and instruction uncertain. A clear copy or contemporary decrypt could decide these.
- Second continuation - blocker: needs-physical-access. Only one reception survives. The placement rests on the likelihood comparison. A further reception or outgoing copy could resolve the unmarked loss, names, power limit and hours.

## Escalation

- [x] siblings. Compared the Copenhagen intercepts, including 1499, 1586, 1576 and 53. None supplies an identical key or clear copy.
- [x] clear-pages. Compared the service headings, continuation markers, neighboring sheets and both receptions. No interlinear decipherment was found.
- [x] known-keys. All 29 comparison orders scored below D27 on the combined first continuation. The closest was the distinct 27-column order of no. 53.
- [x] print. Searched the editions and indexes in [PRIOR_ART.md](PRIOR_ART.md). Three works and the December issues of Rassvet remain unread. The British decrypts and Soviet outgoing file were unavailable.
- [x] key-rebuild. Recovered the order from the ciphertext and applied it anew to each complete trial grid.
- [x] retry. Enlarged the disputed signs, collated the page turns and tested alternative placements. For the opening, compared single and paired omissions without scoring the radio rows. The earlier fragments stay open.

## Replay and credit

Run `python targets/chicherin1919caw6241/replay.py` and `python docs/_replay.py chicherin1919caw6241 --check` from the repository root. The first checks the [hashes](SHA256SUMS.txt), every station grid, inverse, alignment and word count. Run `python targets/chicherin1919caw6241/check_order.py` with NumPy for the beam and swap checks. The substitution-pair test does not apply to a permutation of positions.

Run `python targets/chicherin1919caw6241/check_restart.py` to compare the opening layouts.

For the second continuation run `python targets/chicherin1919caw6241/check_layout.py /path/to/pg1342.txt` with the [Project Gutenberg text of Jane Austen’s Pride and Prejudice](https://www.gutenberg.org/cache/epub/1342/pg1342.txt). The script checks its SHA-256 after line-ending normalization. The book supplies English letter frequencies only.

Credit the Polish station operators, CAW-WBH, Daniel Bourdeau and the Cyphersolver contributors for the intercepts, archive and catalogue. The work draws on the Stomoniakov tools and [Russian Wikipedia corpus](../stomoniakov1921/NOTES.md) by tttzqw with Gemini 4 Carbon, with credit to the Wikipedia authors under CC BY-SA 4.0.

AI disclosure. Craig Vander Galien directed the work. Codex GPT-6.3 Astra transcribed the sheets, fitted D27, prepared the reading and implemented the replay. Claude Opus 5.5 reviewed the scans and reading and re-derived D27 from the ciphertext. The model checks are internal reviews. The maintainer review of #2079 refers to the earlier edition. The opening revision awaits review.
