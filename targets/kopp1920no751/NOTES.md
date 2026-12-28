# Berlin to Moscow, SALAMBO radiogram 751, 15 December 1920: Polish political news (Wilno, the Riga talks, a Sejm foreign-affairs committee), continuing no. 750 (catalogue 6891)

Status: in progress. Key recovered (SALAMBO key 34, width 25); read in part: 55 of 129 words as received (42.6%), 71 corrected, 3 unread. Submitted by Bryce Adams with Antigravity (Gemini), issue #4645; no person has checked the reading.

[Transcription notes](transcription.md) · [ciphertext](ciphertext.txt) · [key](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [words](reading.tsv) · [reading](reading.md) · [English](translation.md)

## The document

Catalogue 6891. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 6, [PDF pp. 58-61](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=58): Toruń 5233, Berlin relay 216 W198, Kopp to Chicherin, radiogram 751 of 15 December 1920, indicator 34900 (key 34, 900 letters).

It opens *prod.* (continuation) and goes on with the Polish news of no. 750 of the same day (`targets/kopp1920no750`, Łapiński on the Polish Senate and the Silesian plebiscite, which ends *prodolzhenie sleduet*). No. 750 has another key (21971). The review noticed the link; the contributor read the opening as "continuation, no. 51".

## Key

`key.json`. Single columnar transposition, width 25, a full rectangle of 36 rows. Sending slot of each column, from 0: `14 0 15 6 3 7 24 16 9 10 17 12 1 8 4 21 11 18 5 19 13 20 22 23 2`. `python decode.py` writes `decryption.txt` and recounts `reading.tsv`. Not in any integer list of width 19, 21 or 25 in the repository's JSON files (review, 28 Dec 2026).

## How it was found, and controls

Contributor: a width sweep of 18-30 with a floating lost group on the copy made without the key gave all 25 columns at width 25 (+0.598 a letter; every other width negative); 0 of 10,000 random keys, 0 of 10,000 shuffles with the same mask, 0 of 300 swaps and 0 of 600 inserts as high. Not repeated by the review. Review: the contributor's replay applied to the issue's 900 letters gives the issue's output letter for letter. The contributor found that key 34 does not read 34542 of October (catalogue 6894).

## Reading

In Russian: the British proposal is unacceptable to the leading ministers; the Wilno question grows more entangled and a compromise is to be reckoned with; Staugaitis does not want one and invokes the Russo-Lithuanian treaty; the Lithuanian delegation is said to act at the prompting of the Soviet envoy in Kovno; the Riga talks will hardly end before the plebiscite, but Dąbski's instructions allow him to hasten peace; a foreign-affairs committee is to be formed on 9 January; the envoy Kamieniecki asked the Latvian foreign minister to inform the Polish government on the reports of the Latvian envoy in Moscow.

Counting rule as in kopp1920no745. The copy is heavily garbled (e/c, o/a, b/d, s/o): 71 words carry at least one corrected letter.

## Remaining gaps

- 71 corrected words - blocker: workable; many are one letter of this hand; a re-reading on the scan blind to the Russian, and a reader of period Russian.
- *ksionagr*, *pooix inamv* (after Staugaitis) - blocker: workable; perhaps ксендз and по-видимому (contributor).
- *russkii posol* before Kamieniecki - blocker: workable; clear on the copy; the sense wants the Polish envoy; check against Polish or Latvian sources.
- The eleven lost letters - blocker: illegible; no second copy known.

## Escalation

- [x] siblings: no. 750 of the same day is the first part of the same report (another key); no second reception of 751 searched.
- [x] known-keys: compared with the repository's key files; no match; key 34 does not read 6894.
- [ ] print: Polish press of 12-15 December 1920 on the Sejm committee and the Riga talks not searched; *Dokumenty vneshnei politiki SSSR* III not checked.
- [ ] retry: blind re-reading of the corrected places on the scan.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, key 34, reading and translation (issue #4645, CC BY 4.0). Daniel Bourdeau: catalogue 6891.
