# Chicherin to Litvinov, 17 December 1919 · Copenhagen series 82

Status: read in part (first continuation). Key recovered from ciphertext-only.

The first continuation reports transfers to Reich through Osipov and Rotkegel, funds carried by Gruzenberg and instructions about the Dutch bureau. The Comintern favours admitting the German Independents without their right, Kautskyan wing, but will wait for their official declaration before replying. The last passage denies granting authority to [Kibich?] and Kagan. The opening and second continuation survive as fragments.

[Russian and English wire text](reading_ru.md) · [English translation](translation_en.md) · [Unedited decryption](decryption.txt) · [Letter evidence](alignment.tsv) · [Prior searches](PRIOR_ART.md)

The amounts are the sender's report. The first two have no stated currency. After six hundred, *tysiac* lacks the final h of *tysiach*. The later *reiha* needs a supplied h. Both remain doubtful. The letter b in *bez* (without) is supplied. The text gives only Gruzenberg's surname. Mikhail Borodin used that surname and travelled to the Americas in 1919. The [next day's cable](PRIOR_ART.md#the-next-cable) also mentions Gruzenberg and the Dutch bureau. Neither point establishes identity, delivery or the sums.

## Cipher and key

The sheets give Polish radio 228, Copenhagen number 82 and indicator 41675. No Moscow dispatch number appears. The last three digits suggest a trial length of 675 letters per part. For the first continuation all three receptions begin *mapas* after the repeated indicator. These letters fill the start of column 2. The [key](key.json) gives the plaintext columns in transmission order, starting at zero. Written from one, D27 is

    2 5 9 12 1 6 8 13 15 19 23 16 26 27 25 4 11 14 20 22 21 24 3 10 17 7 18

The original search varied the width and permutation using transliterated Russian letter sequences. Its 25-column mask scattered across the 27-column result, isolating no complete word. A later search recovered D27 with the first ten rows removed but failed with the last ten removed. No blind prediction is claimed.

Claude Opus 5.5 recovered D27 again by beam search over the 27 slices of 25 letters. The accompanying [search replay](check_order.py) uses the first transcription, with no crib, edition, fixed first column or known order in the search. It keeps 3,000 paths by bigram and trigram likelihood. Scoring within rows alone ranked the correct path second. Including the trigrams across the row breaks puts it first. This reconstruction was checked with the order already known.

The replay also compares mean log₁₀ four-letter probabilities on intact windows of the revised first continuation. All 351 single swaps lose on the composite and separately on M and K. On N four swaps score higher. They move columns affected by the two long losses. N alone cannot decide those placements. The order shares eight directed joins with [no. 53](https://github.com/dbourdeau/cyphersolver/pull/2012) in transmission order (1→6, 3→10, 4→11, 6→8, 7→18, 8→13, 17→7, 25→4). A relationship is possible. The keys differ.

## Sheets and collation

The Polish Cipher Bureau intercepts are held by the Central Military Archive of the Military Historical Bureau (CAW-WBH), Warsaw, I.301.8.653/2. The public PDF is linked from [catalogue 6241](https://cyphersolver.com/solve/6241.html).

- N, Nowoświęciany 1314, [pp. 20–21](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=20). The relay is dated 18 December. N shares errors with M and may copy the same reception.
- K, Kołomyja 191, [pp. 69–70](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=69). The beginning is missing. The end gives the signature and 17 December.
- M, manuscript, [pp. 114–116](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=114). Its first continuation ends with eixxr.

The [first pass](first/transcription.txt), [scan corrections](collation.tsv) and [transcription](transcription.txt) retain the written groups. The scan table numbers groups within each source section. The [collation by transmitted field](stations.tsv) numbers aligned fields separately in each part. Question marks preserve damage. Groups of irregular length are masked unless a placement is specified below. The [ciphertext](ciphertext.txt) and decryption separate the three parts by blank lines.

The opening places M and N on the left, omitting the apparent extra eltlyd in N, and K on the right after 38 unplaced groups. The continuation uses M where available, preferring K for M c against e, u against n and fields 130–133. M ends two groups early. In N omit the false start oeld, allow for losses at 48–52 and 113–117 and leave 134–135 empty. In K allow three absent groups after ainea and two fields at the dots before peosx. Only K preserves the final part. Equal losses of eight groups after surviving groups 18 and 49 failed. A search across those breaks and the start favoured twelve missing groups before the surviving start and four after group 18. The English radio terms support transfer but give no reliable schedule.

## Transcription doubts

- Opening (M p. 114, N p. 20) - read: ucivi in M, ncivi in N. Checked: image, decode, transcription. The manuscript's initial stroke resembles u. The service references differ too. Retain both 5292 and 5992 as doubtful.
- First continuation (K p. 69, fields 18, 31, 34, 44, 47, 60 and 85) - read: xmoer at 31. Checked: image, decode, transcription. The round o matches the typed form. The damaged d/i in t?ts, dots by rp and rh and isolated faint signs stay masked. The position of rh within its group is tentative.
- First continuation (M p. 115, fields 10, 27, 29 and 47) - read: x?kds, ussmn, nukup and heuxf. Checked: image, decode, transcription. Compare the crossed x in oxpmk. The next letter may be u or n. The cursive u/n and h/k distinctions remain weak. N supports the latter readings in part.
- Page turn (M p. 116, fields 72, 95–97) - read: yacai, xipvz, vxmtz and oohrm. Checked: image, decode, transcription. The fourth sign at 95 resembles o or v. N gives v. The second sign at 96 crosses like x. K lacks these last three fields.
- Close (K p. 70, fields 107, 117, 130–135) - read: t?tdi, l?lsu and ikivr scxtg iczyx rokn ouhia niikr. Checked: image, decode, transcription. Keep the weak strokes unknown. The four letters of rokn align as ro?kn opposite M and N eixxr. The missing n remains supplied. The three scan corrections at 10, 31 and 96 and this placement raise the exact count from 67 to 71 without changing a proposed word.
- Second continuation (K p. 70) - read: incomplete and overlong groups as written. Checked: image, decode. The operators recorded interference. No parallel controls the dots, the short aiii and msrw, or the six signs of tousoe, ystgtd and skaxas.

## Word counts

| Part | Exact | Corrected | Unread or doubtful | Total |
|---|---:|---:|---:|---:|
| Opening, fragments | 4 | 3 | 9 | 16 |
| First continuation | 71 | 17 | 8 | 96 |
| Second continuation, fragments | 20 | 38 | 32 | 90 |
| Whole dispatch | 95 | 58 | 49 | 202 |

The whole-text count includes isolated words in the two fragmentary parts. All four exact opening words are stops. The 107 holes include each bracketed word and each unsegmented loss, counted once because its word extent is unknown. This is a minimum estimate of losses. The alignment gives one-based inclusive cell ranges by part, with the first continuation labelled body. A word is exact only if each letter occurs at that cell in at least one copy and the interpretation is secure. Separators and clear text are excluded. The replay declares differing received letters as alternatives for the same position. Square brackets in the evidence column mark individual supplies, braces mark doubtful interpretations.

## Remaining gaps

- Opening - blocker: needs-physical-access. No surviving overlap secures the join across the missing middle. A longer reception or sender's copy is needed.
- First continuation - blocker: needs-physical-access. Damage and conflicting receptions leave the run after America, the other marked words, tysiac, reiha, the Swedish name and the final names and instruction uncertain. A clear copy or contemporary decrypt could decide these.
- Second continuation - blocker: needs-physical-access. Interference left gaps of unknown placement. A second reception would test the placement, readings and transfer of D27.

## Escalation

- [x] siblings. Compared the Copenhagen intercepts, including 1499, 1586, 1576 and 53. None supplies an identical key or clear copy.
- [x] clear-pages. Compared the service headings, continuation markers, neighboring sheets and all three receptions. No interlinear decipherment was found.
- [x] known-keys. All 29 comparison orders scored below D27 on the combined first continuation. The closest was the distinct 27-column order of no. 53.
- [x] print. Searched the editions and indexes in [PRIOR_ART.md](PRIOR_ART.md). Three works remain unread. The British decrypts and Soviet outgoing file were unavailable.
- [x] key-rebuild. Recovered the order from the ciphertext and applied it anew to each complete trial grid.
- [x] retry. Enlarged the disputed signs, collated the page turns and tested alternative placements. The unrecovered text stays open.

## Replay and credit

Run `python targets/chicherin1919caw6241/replay.py` and `python docs/_replay.py chicherin1919caw6241 --check` from the repository root. The first checks the [hashes](SHA256SUMS.txt), every station grid, inverse, alignment and word count. Run `python targets/chicherin1919caw6241/check_order.py` with NumPy for the beam and swap checks. The substitution-pair test does not apply to a permutation of positions.

Credit the Polish station operators, CAW-WBH, Daniel Bourdeau and the Cyphersolver contributors for the intercepts, archive and catalogue. The work draws on the Stomoniakov tools and [Russian Wikipedia corpus](../stomoniakov1921/NOTES.md) by tttzqw with Gemini 4 Carbon, with credit to the Wikipedia authors under CC BY-SA 4.0.

AI disclosure. Craig Vander Galien directed the work. Codex GPT-6.3 Astra transcribed the sheets, fitted D27, prepared the reading and implemented the replay. Claude Opus 5.5 reviewed the scans and reading and re-derived D27 from the ciphertext. The reading awaits maintainer review.
