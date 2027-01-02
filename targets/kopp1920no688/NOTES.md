# Berlin to Moscow, SALAMBO radiogram 688, 8 December 1920: report no. 28 from Łapiński (catalogue 6633)

Status: in progress. Key recovered (SALAMBO key 80, width 21); 6633: decoded, not read, 26 of 117 words as received (22.2%), 82 corrected, 9 unread. Submitted by Bryce Adams with Antigravity (Gemini), issue #4806; no person has checked the reading.

[Transcription notes](transcription.md) · ciphertext [6633](ciphertext.txt) · [key](key.json) · [script](decode.py) · output of the key [6633](decryption.txt) · words [6633](reading.tsv) · [reading](reading.md) · [English](translation.md)

## The document

Catalogue 6633. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 5, [PDF pp. 85-88](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=85): Toruń 5047, Berlin relay 130 W200 of 9 December, Kopp's dispatch 688 of 8 December 1920 to Chicherin, indicator *salambo vosem nul deviat odin nul stop* (80910; the close has 70 910). The text opens "Number 28 from Łapiński" (*nomer dvadcatq vosemq ot lapinskogo*, as read); it forwards a report from the Polish side. The continuation sheets carry `z msp do poz` in the printed form; the opening sheet `poz do msp`.

## Key

`key.json`. Single columnar transposition, width 21; 910 = 21 × 43 + 7, the first seven columns are long. Sending slot of each column, from 0: `0 3 10 14 18 1 20 13 4 8 5 11 12 6 2 7 17 15 16 9 19`. `python decode.py` writes `decryption.txt` and recounts `reading.tsv`. No width-21 SALAMBO key was in the repository; the order is in no key file (review, 28 Dec 2026).

## How it was found, and controls

Contributor: a width sweep of 18-25 on the copy made without the key gave all 21 columns at width 21 (+0.154 a letter; next best -0.32), 0 of 10,000 random keys and 0 of 10,000 shuffles with the same mask as high, no swap or insert improves. Review: our own script gives the issue's output letter for letter. The key is real: the output has long runs of Russian (*russkih voisk*, *v polqskih voennyh*, *berlinskim posolqstvom*, *pilsudskogo*, *partii rabochih*).

## Reading

The contributor reads: Orlov reports that the Russian troop concentration alarms Polish military circles; a telegram received by the Berlin embassy on 7 December says that a General Staff council is called in Warsaw, where Piłsudski will ask for credits for ammunition and mobilisation; a Polish envoy said an unfavourable Vilna plebiscite would mean the bankruptcy of Polish policy; Dąbrowski resigned; the parties and the trade unions issued sharp appeals; Skulski inclines to compromise with the Left.

The count: 26 of 117 words as received (22.2%), 82 corrected, 9 unread. Many words carry two or more wrong letters (o for v, c for e), and long stretches (Dąbrowski's resignation, the voting of 10 December) are conjecture. The review therefore keeps the text **decoded, not read**. The output is not in doubt; the transcription is the weak point.

## Transcription doubts

- The re-check with the key known changed 22 letters in 21 groups (listed in transcription.md).
- Review, p. 85 and part of p. 86 against the scan: `etaoip` (p. 85, before `gvoii`) and `xnemel` (p. 86, before `bspno`) have six letters on the sheet; the copy has five. `eiosn` and `slsep` (p. 86, row 3) look like `eiesn` and `elsep` on the sheet; at the second the key then gives *obsc[e]stva*, nearer the reading. The sheet's first group `utore` (p. 85) was read as `ntore` with the key known.

## Remaining gaps

- The whole text - blocker: workable; only about a fifth of the words stand as received; long stretches are conjecture or unread; a re-transcription of pp. 85-88 blind to the Russian, then a recount.
- Six-letter groups and doubtful letters - blocker: workable; etaoip (p. 85), xnemel (p. 86) and others: the frame of 910 cells may need a different gap placement.
- The unmarked lost group after otopp (p. 86) - blocker: illegible; no second copy known.

## Escalation

- [x] known-keys: compared with the repository's key files; no match.
- [x] key-rebuild: ciphertext-only fit at width 21 (contributor).
- [ ] retry: a new transcription of pp. 85-88 made without the key, with the six-letter groups kept, then the frame re-fitted.
- [ ] siblings: no. 686 of the same day (kopp1920no594) has another key; Łapiński's numbered reports in this series not searched.
- [ ] print: Polish press of 8-12 December 1920 (General Staff council, Skulski) not searched.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, SALAMBO key 80, width 21, reading and translation (issue #4806, CC BY 4.0). Daniel Bourdeau: catalogue 6633.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Berlin to Chicherin, Moscow, 8 December 1920](https://www.ww1ciphers.com/m/2724). 22% of the words of his text stand without brackets. Our own key on our own transcription gives 22% letter for letter. State kept.
