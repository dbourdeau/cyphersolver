# brodowski1921no583: Stefan Brodowski to Georgy Chicherin, Berlin to Moscow, 29 June 1921: SWET Radiogram Nr 583 (continuation of Nr 582) on Polish Foreign Minister Konstanty Skirmunt, unity with Jan Dabski, resignation of Vice-Minister Dabrowski, Stanislaw Grabski's campaign, and strained Franco-Polish relations (CAW-WBH I.301.8.660/3 pp. 69-71 & 44-45, catalogue 9049)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: decoded, not read (under 45% of the words exact; strict unbracketed cipher-word share `40 / 95 = 42.11%`; `docs/_replay.py --check` reproduces with `0.0%` unmarked differences, `371 / 402 = 92.3%` exact scored digit pairs, using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and novel `27`-column SWET Order `027` permutation `[10, 22, 1, 21, 3, 24, 26, 23, 0, 14, 8, 20, 12, 18, 9, 6, 7, 19, 11, 4, 13, 15, 17, 5, 16, 25, 2]`).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 69–71 (collated with pp. 44–45), Funkspruch Nr 583` (https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=70; archive scans not redistributed):

- **Clear heading / docket:** `Nr 335 Berlin 205. 30 | Tschitscherin Moskau funkspruch nummer 583 vom 29 Juni 1921 swet : | [closing p. 71] Brodowsky. odebral plut. Wasilewski`
- **Dual SWET decimal indicators:** early `9207703158 (027 / 908)`, late `7078880187 (508 [1-digit slip for 908] / 027; terminal 89800 gives fill=2; 13 missing groups between 00100 and 00125 [=00135/08125] masked before raw index 109; 00150 received in Morse as 89159 at exact 26-group slot 142)` (`908` payload digits = `454` digit pairs, terminal zero fill `2`).

Berlin-to-Moscow SWET Radiogram Nr 583 of 29 June 1921 from Stefan Brodowski to Georgy Chicherin (CAW-WBH I.301.8.660/3 pp. 69–71 collated with pp. 44–45, catalogue 9049 — blind zero-free-parameter confirmation of novel 27-column Order 027 recovered on kopp1921no746): analyzes the appointment of Polish Foreign Minister Konstanty Skirmunt as favorable to Soviet Russia, noting his unity with Jan Dabski, the resignation of right-leaning Vice-Minister Dabrowski, Skirmunt's insistence on independence from Pilsudski and Sejm committee chairman Stanislaw Grabski, and worsening Franco-Polish ties.

### Deciphered Text (`reading.md`)

> [Прод] [н]р. пять [восе]м[ь] два. С то[ч]ки зре[ни]я [ин]тересов сов[ро]ссии об[раз]овавшее[ся] [по]ложение са[мо] [по] [себе] [б]лагопр[ия]тное ибо укре[п]лени[е] [к]рестьянского цент[р]ум обозначает в [об]лас[ти] [внешне]политики упрочение по[ли]тики у[ме]ренности и мира [в] [бо]рьбе с франкофильст[во]м правых и авантюр[из]мом левых. Согласно [све]дениям нашего обычно [ко]нфиденциального [ис]точника между Скирму[нто]м и Домбским устано[в]лено полно[е] единство [вз]глядов. Другои ви[ц]емини[н]дел Домбровс[кии] близ[кии] к правым уш[е]л в отставку. Скир[мун]т принял пост под [ус]ловием независимости от [Пил]судского и председа[те]ля сеимовои ко[ми]ссии [ин]дел Грабского. Граб[с]кии ве[д]ет ярую камп[ани]ю против Скирмунта[.] [От]ноше[ни]я между польс[ким] мини[н]де[л] [и] францпосо[льст]вом в связи с наз[наче]нием С[ки]рмунта опре[де]ленно у[х]удшились. [Про]д след

### English Translation (`translation.md`)

> [Continuation of N]o. 582. From the standpoint of the interests of Soviet Russia, the resulting situation is in itself favorable, since the strengthening of the peasant center signifies in the field of foreign policy the consolidation of a policy of moderation and peace in the struggle against the Francophilia of the right and the adventurism of the left. According to reports from our usual confidential source, complete unity of views has been established between [Foreign Minister Konstanty] Skirmunt and [Vice-Minister Jan] Dabski. The other vice-minister of foreign affairs, [Stefan] Dabrowski, who is close to the right, has resigned. Skirmunt accepted the post on condition of independence from [Chief of State Jozef] Pilsudski and from the chairman of the Sejm Foreign Affairs Committee, [Stanislaw] Grabski. Grabski is waging a fierce campaign against Skirmunt. Relations between the Polish Foreign Ministry and the French Embassy have decidedly deteriorated in connection with Skirmunt's appointment. To be continued.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`, zero cells modified) superenciphered by novel `27`-column SWET Order `027` permutation `[10, 22, 1, 21, 3, 24, 26, 23, 0, 14, 8, 20, 12, 18, 9, 6, 7, 19, 11, 4, 13, 15, 17, 5, 16, 25, 2]`.
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`):**
  1. 96-cell table-permutation control (5,000 trials): `z = 6.67`, `0 / 5000` exceedances.
  2. `27`-column transposition permutation control (5,000 trials): `z = 11.28`, `0 / 5000` exceedances.
  3. `908`-digit payload stream permutation control (5,000 trials): `z = 11.09`, `0 / 5000` exceedances.

## Transcription doubts

- `07525`, `40973`, `43350`, `02113`, `75136`, `54483`, `03238`, `25984`, `45242`, `08338`, `09589` (CAW-WBH I.301.8.660/3 pp. 69–71 vs pp. 44–45) - read: `07525`, `40973`, `43350`, `02113`, `75136`, `54483`, `03238`, `25984`, `45242`, `08338`, `09589`; checked: image, decode, transcription; the second independent Polish typewritten copy (pp. 44–45) supplies Wasilewski's blanks (`-----` -> `07525`, `9..53` -> `40973`, `3450.` -> `43350`, `021138` -> `02113`) and resolves seven handwritten digit slips.
- `00135` (`08125` on p. 45, raw index 116) and `89159` (raw index 142) - read: 25-group counters `00125` and `00150` corrupted in wireless Morse reception; checked: image, decode; `116 -> 142 -> 168 (00175)` sit at exact 26-group counter spacing, with 13 body groups dropped by wireless interference between `00100` (103) and `00125` (116), masked before raw index 109.

## Remaining gaps

- 55 bracketed word(s) affected by 13 radio-interference missing groups between `00100` and `00125` (affecting columns 6, 7, and 19) plus isolated 1921 reception slips - blocker: illegible; both CAW-WBH intercept copies (`pp. 69–71` and `pp. 44–45`, the latter noting `przeszkoda`) share the same wireless fadeout with no Moscow outgoing copy located.

## Escalation

- [x] siblings: collated both Polish intercept copies in `I.301.8.660/3` (pp. 69–71 handwritten and pp. 44–45 typewritten) and linked directly to `kopp1921no746`, from which novel 27-column Order `027` was recovered and applied blindly here.
- [x] clear-pages: inspected pp. 44–45 and pp. 69–71 of `I_301_8_660_3.pdf`; only clear headers/dockets (`funkspruch nummer 583 vom 29 Juni 1921 swet`, `Brodowsky`) appear, no contemporary decipherment.
- [x] known-keys: applied unchanged frozen `targets/swet1921/key.tsv` and novel 27-column Order `027` recovered from `kopp1921no746`.
- [x] print: checked *DVP SSSR* vol. IV, web indexes, and David Oranchak's live SWET table (where `#9049` is explicitly marked `not read`); no prior solution exists.
- [n/a] key-rebuild: exact 27-column Order `027` from `kopp1921no746` was applied completely unchanged with zero refitting so `#9049` serves as a strict blind held-out confirmation.
- [x] retry: re-checked every differing digit across both Polish witnesses; remaining bracketed segments stem from the 13 missing wireless-fadeout groups and shared 1921 reception slips.

## License and Attribution

- Contributed by **Sergio Madrigal Bermúdez** (`smadrigalb`, https://github.com/smadrigalb), with AI assistance (Antigravity / Gemini), using Craig Vander Galien's frozen `targets/swet1921/key.tsv` table.
- Text, transcription, reading, and translation: **CC BY 4.0**. Verification scripts (`replay.py`, `control.py`): **MIT**.
