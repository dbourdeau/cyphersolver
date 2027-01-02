# Berlin to Moscow, SALAMBO radiogram 751, 15 December 1920: Polish political news (Wilno, the Riga talks, a Sejm foreign-affairs committee), continuing no. 750 (catalogue 6891); and radiogram 6575, 21 October 1920, in the same key (catalogue 6894)

Status: in progress. Key recovered (SALAMBO key 34, width 25); decoded, not read (under 60%; shown as read in part until 29 December 2026): 55 of 129 words as received (42.6%), 71 corrected, 3 unread. Submitted by Bryce Adams with Antigravity (Gemini), issue #4645; no person has checked the reading.

[Transcription notes](transcription.md) · [ciphertext](ciphertext.txt) · [key](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [words](reading.tsv) · [reading](reading.md) · [English](translation.md)

## The document

Catalogue 6891. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 6, [PDF pp. 58-61](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=58): Toruń 5233, Berlin relay 216 W198, Kopp to Chicherin, radiogram 751 of 15 December 1920, indicator 34900 (key 34, 900 letters).

It opens *prod.* (continuation) and goes on with the Polish news of no. 750 of the same day (`targets/kopp1920no750`, Łapiński on the Polish Senate and the Silesian plebiscite, which ends *prodolzhenie sleduet*). No. 750 has another key (21971). The review noticed the link; the contributor read the opening as "continuation, no. 51".

## Key

`key.json`. Single columnar transposition, width 25, a full rectangle of 36 rows. Sending slot of each column, from 0: `14 0 15 6 3 7 24 16 9 10 17 12 1 8 4 21 11 18 5 19 13 20 22 23 2`. `python decode.py` writes `decryption.txt` and recounts `reading.tsv`. Not in any integer list of width 19, 21 or 25 in the repository's JSON files (review, 28 Dec 2026).

## How it was found, and controls

Contributor: a width sweep of 18-30 with a floating lost group on the copy made without the key gave all 25 columns at width 25 (+0.598 a letter; every other width negative); 0 of 10,000 random keys, 0 of 10,000 shuffles with the same mask, 0 of 300 swaps and 0 of 600 inserts as high. Not repeated by the review. Review: the contributor's replay applied to the issue's 900 letters gives the issue's output letter for letter. The contributor first found that key 34 does not read 34542 of October (catalogue 6894); issue #4813 corrects this (see below).

## Reading

In Russian: the British proposal is unacceptable to the leading ministers; the Wilno question grows more entangled and a compromise is to be reckoned with; Staugaitis does not want one and invokes the Russo-Lithuanian treaty; the Lithuanian delegation is said to act at the prompting of the Soviet envoy in Kovno; the Riga talks will hardly end before the plebiscite, but Dąbski's instructions allow him to hasten peace; a foreign-affairs committee is to be formed on 9 January; the envoy Kamieniecki asked the Latvian foreign minister to inform the Polish government on the reports of the Latvian envoy in Moscow.

Counting rule as in kopp1920no745. The copy is heavily garbled (e/c, o/a, b/d, s/o): 71 words carry at least one corrected letter.

## A second telegram in key 34

### Catalogue 6894: radiogram 6575, 21 October 1920 (indicator 34542)

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 6, ff. 803-804, PDF pp. 103-104; Toruń 2066, relay 253. [Scan](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=103). Georgy Chicherin, Moscow (from Andrei Lezhava) → Viktor Kopp, Berlin, copy to Krasin. Decoded, not read: 24 of 92 words as received (26.1%), 33 corrected, 35 unread. The sentences rest on corrected words and are provisional.

Lezhava to Kopp, copy to Krasin. The price is that of gold: the review put back the z of *zolota* and *za*, which the sheet has and the posted copy had changed to q. With that the text says: a lowest price of 605 dollars a kilo; the price on the London exchange has reached 117 shillings an ounce, which gives up to six hundred and more dollars a kilo; agreement to the sale only for lack of another way out. (The issue read 117 kilos and five to six dollars a kilo.) The sum fits: 117 shillings an ounce is about 188 pounds a kilo. The dollar rate and the London price of October 1920 were not looked up.

The first 77 letters and about 80 letters near the end give no words, and 11 letters of p. 104 are left out. So the layout is not settled. The contributor reports 0 of 10,000 random orders and 0 of 10,000 shuffled texts as high, on the copy made before the key was applied; the scoring table is not public, so this was not repeated. The review's own script gives the posted output letter for letter.

[Transcription](6894/transcription.md) · [ciphertext](6894/ciphertext.txt) · [output of the key](6894/decryption.txt) · [words](6894/reading.tsv) · [reading](6894/reading.md) · [English](6894/translation.md) · `python 6894/decode.py --check`

## Remaining gaps

- 6894: Opening, 77 letters - blocker: workable. No words in this layout; the 11 letters left out and the place of the loss have to be tried again.
- 6894: Stretch before "ibo imeem" - blocker: workable. About 80 letters unread.
- 6894: Letters lost at the qrm mark - blocker: illegible. 15 places in this layout; no second copy known.

- 71 corrected words - blocker: workable; many are one letter of this hand; a re-reading on the scan blind to the Russian, and a reader of period Russian.
- *ksionagr*, *pooix inamv* (after Staugaitis) - blocker: workable; perhaps ксендз and по-видимому (contributor).
- *russkii posol* before Kamieniecki - blocker: workable; clear on the copy. No. 752 of the same day (key 35, `targets/kopp1920no764/6890`) repeats the sentence and has *rijskii posol*, the envoy in Riga, which settles the sense.
- The eleven lost letters - blocker: illegible; no second copy known.

## Escalation

- [x] siblings: no. 750 of the same day is the first part of the same report (another key) and no. 752 (key 35, `targets/kopp1920no764/6890`) is the third; no second reception of 751 searched.
- [x] known-keys: compared with the repository's key files; no match; key 34 also gives Russian on 6894 (#4813).
- [ ] print: Polish press of 12-15 December 1920 on the Sejm committee and the Riga talks not searched; *Dokumenty vneshnei politiki SSSR* III not checked.
- [ ] retry: blind re-reading of the corrected places on the scan.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, key 34, reading and translation (issue #4645, CC BY 4.0). Catalogue 6894: the same contributor, issue #4813, CC BY 4.0. Daniel Bourdeau: catalogue 6891 and 6894.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Georgy Chicherin, Moscow, to Viktor Kopp, Berlin, 21 October 1920](https://www.ww1ciphers.com/m/2745). 86% of the words of his text stand without brackets. Our own key on our own transcription gives 36% letter for letter. State kept: no higher state by our count.
