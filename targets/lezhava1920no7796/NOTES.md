# Lezhava’s inquiry in SALAMBO 7796

Status: read (20 of 24 words; write-up docs/lezhava1920no7796.html, 31 December 2026)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged.

A 15-column key recovers a telegram from Lezhava asking for the status of an order by **10 November** and calling the situation critical. The body spells its own number, **274**. On 31 December 2026 it was classed read in part: 20 of 24 words come out letter for letter. [Ciphertext](ciphertext.txt) · [Literal projection](decryption.txt) · [Russian reading](reading-ru.md) · [English translation](translation.md)

## Witness and routing

The Central Military Archive of the Military Historical Bureau, Warsaw, preserves the manuscript under Polish High Command Division II, **I.301.8.660 part 6, folio 833, PDF p. 133 lower**. A horizontal rule separates it from dispatch **7801** above. The lower heading reads `moscou 4.11.20.` and gives radio no. **298** and `salambo sem piat odin piat / piat`. The five spoken figures give **75155**. The close repeats **75155** in figures and reads `3. november 1920. / nummer 7796 =tchitcherin=`. The separate `Nr. 253` sits below the lower rule. The catalogue identifies Viktor Kopp in Berlin as the outer addressee. The enciphered body opens `OT X LEJAVY` and closes `NOMER DVA SEMQ CHETYRE STOP X LEJAVA X`. The number **274** and Lezhava’s name occur inside the dispatch. [Archive facsimile](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=133) · [Catalogue 6703](https://cyphersolver.com/solve/6703.html) · [Service text](evidence/manuscript-service.tsv) · [Source checksum](sources.tsv)

## Transcription doubts

Two frozen Sol high image readings agree on all **155 letters**, in 31 five-letter groups across seven written rows. The last spoken `piat` shares the first row with four code groups and completes the indicator. The body starts `XEZAE UKECH VERER IKTRN` and ends `OEGPB LOKSX`. The dotted letters in `JADII WIIOY` and the J in `AKJXC` are distinct. The replay follows the manuscript without adding, removing or replacing letters. [First rows](evidence/first-rows.txt) · [Independent rows](evidence/cold-rows.txt) · [Group ledger](evidence/manuscript-groups.tsv)

- `BAIERU` - read: Байеру; checked: image, decode, transcription; Baier and Bayer are possible renderings, and who is meant is open.
- `KWASJK` - read: KWASJK, unresolved; checked: image, decode, transcription; George Lasry reads *красок* (dyes), which needs two other letters. Ink confirms W in `WIIOY` and J in `AKJXC`, at projected 81 and 84.
- `GLAVTEKSTITW` - read: as written; checked: image, decode, transcription; it suggests **[Главтекстиль]** with `TW → LQ`. The T in `ATTMR` and W in `SWIEE` at projected 97–98 are written clearly.
- `STCP` and the missing *в* - read: as written; checked: image, decode, transcription; the edition marks **[в]** before `KAKOM POLOJENII`. Projected `STCP` is printed as **[Стоп]** on the strength of two literal `STOP`s. The C is visible in `UKECH`. [Position trace](evidence/position-trace.tsv) · [Editorial spans](evidence/spans.tsv)

## Recovery and counting

A Russian transliteration model searched widths 11–30 directly from the complete unedited wire. Width 15 gave **1.64226** per cell. The same-width shuffle in the first screen gave **0.107528**. The selected-width run reproduced the real fit and its **39** shuffled refits reached at most **0.201282**. The real width-30 run scores **1.60658** and breaks the continuous reading through an interleaved projection. The larger shuffle comparison is conditional on the width already chosen using this message. [Recovery and rerun](RECOVERY.md)

The editorial ledger contains **18 direct, one restored and one open lexical span**, plus **11** punctuation markers, including `STCP`. The stock replay checks those 20 lexical spans. The implied **[в]** has no projected position and is a supplied word for a strict edition count. Including it as a hole would give 18 direct of 21 under the same punctuation exclusions. With the two literal STOPs the published count is 20 of 24: 20 words, three stops and the supplied *в*. [Span ledger](evidence/spans.tsv) · [Repository replay](replay.tsv)

## Remaining gaps

- `KWASJK`, `GLAVTEKSTITW`, `STCP` and the missing *в* (four words of 24) - blocker: needs-physical-access; the letters are clear in the one Polish copy, so the errors were made before or during its copying; a second reception or the Moscow file copy is needed
- who Baier or Bayer is, and what the inner number 274 counts - blocker: needs-physical-access; the telegram does not say

## Escalation

- [x] siblings: key 75 is used again in SALAMBO 737 of 14 December 1920 (`targets/kopp1920no737`, indicator 75533). The order found here, unchanged, gives damaged Russian on its 533 places (35 of 87 words whole; filed there as decoded, not read); none of 5,000 random orders scored as well there
- [x] clear-pages: the heading and close of the sheet are service text, with no decipherment
- [n/a] known-keys: no key 75 was held before this recovery
- [x] print: PRIOR_ART.md; no printed text found
- [x] key-rebuild: the order of all 15 columns is known
- [x] retry: two image readings agree on all 155 letters. The scan could not be opened again on 31 December 2026, because the web archive did not answer

## Credit

Daniel Bourdeau’s catalogue project identified the exact witness and its clear routing. Polish interception staff preserved the Warsaw copy. Andrew Beling with AI agents contributed the frozen manuscript transcriptions, the ciphertext-only rank, and the bilingual provisional edition. The name and trade context have parallels in other Lezhava traffic. [Earlier work and scope](PRIOR_ART.md)

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Chicherin, Moscow, to Kopp, Berlin, 3 November 1920](https://www.ww1ciphers.com/m/2756) (his count: deciphered). State raised on this list: see the reading named in profile.json (words our key does not give letter for letter stay in brackets).
