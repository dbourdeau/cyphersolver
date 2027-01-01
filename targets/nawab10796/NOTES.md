# nawab10796: two Persian legation telegrams from Berlin in Mahmud Miftah al-Mulk's code book

Status: read in part, open avenues. Telegram no. 338 of 9 June 1918 (document b) and the telegram of 4 February 1916 (document a,
catalogue 10796). Both were sent by Hussein Kuli Khan Nawab, Persian minister in Berlin, and passed through the
German Foreign Office, which kept copies (PAAA, RZ 201). Readings in `reading_a.md` and `reading_b.md`.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## What they say

**1916 (a).** Hussein Kuli Khan writes, by way of the Persian legation in Bucharest, to correct reports about Germany
that Tehran had believed. The rumour of [...] is a lie; prices are no higher than in the other countries at war; the
people are calm; recruiting ended some time ago; Qara[...] has just surrendered: only قره "Qara-" is read, and Qaradagh (Montenegro, which capitulated in January 1916) is inferred, not read;
the long Russian attack on the Austrian frontier failed; the Ottoman troops at the Straits are free to reinforce other
armies. It is signed "Husseinkuli, Berlin, fourth of February, number five".

**1918 (b).** The Persian government explains why it is careful with Bravin, the Soviet envoy who had come to Tehran.
The Russian troops at Qazvin and the Russian colonel in Tehran oppose him and obey Etter, the old Tsarist minister.
The Russian consuls in the provinces are with Etter. The British have brought troops to Hamadan and Qazvin. To
disown Etter would make trouble for the government and might be dangerous for Bravin himself. Even so the government
gave Bravin a house and guards and let him raise the red flag, and he is content. Persia wants sincere, friendly
relations with the Soviet government; the Bolsheviks should take its constraints into account and not press it.
Details by courier. It was sent for Assad Khan, the Persian charge d'affaires in Petrograd, through Berlin and Moscow.
It agrees with what is known of Bravin's mission: the Persian government was slow to recognise him formally, and
the British worked against him (Encyclopaedia Iranica, "Russia ii"; the Tabriz study of his mission in Persian).

## The system

The code book is *Nasikh al-rumuz va ramz-i Mahmudi* by Mirza Mahmud Khan Miftah al-Mulk, cipher secretary of the
Persian Foreign Ministry (printed Tehran 1881 and 1901; both in full view at HathiTrust; the 1901 copy,
njp.32101077104311, was used: book page = viewer seq - 24). It lists about 13,800 words and phrases in alphabetical
order, each against a group of three different letters out of 25 Persian letters, the groups also in alphabetical
order (اضک, اضل, اضم ...). His *Kashf al-asrar-e Naseri* (1895, Google Books ExFLQI7KtvEC) pp. 7-14 shows how the
groups go on the wire: each Persian letter is given a Latin letter by a table agreed between the two ends. In these
telegrams the clerk wrote each group left to right, so the Latin trigraph must be turned round before the table is
applied. W is not used. The table differs between the two telegrams (key.tsv, part 1).

A British report of 1916 says the Indian Government borrowed a copy of "Nasikhurramuz" from a provincial official to
read Persian telegrams (Qatar Digital Library, IOR file 3360/1916 pt 1, f. 307r). The book was no secret; the
letter table was.

## How it was read

1. Telegram 338 is in 15-letter groups. Cut in threes from each group start, it has 91 repeated pairs of trigraphs;
   cut one or two letters later, 14 and 19. Inside a trigraph a letter repeats in 1% of cases (11% by chance). This is
   the shape of the book's groups.
2. A hill climb over the 25! letter tables scored each decoded group by a model of where Persian words fall in the
   book's alphabetical order (word frequencies placed between code values read on the pages). Telegram 338: best
   score 276 with groups turned round, 111 as written; letters shuffled within each position, 17 or less. 1916: 156
   against 74.
3. Every group used was then looked up on the page images (239 values, key.tsv part 2). Four words had been
   predicted from context in 338 before their pages were opened; all four were where the key put them.
4. Replay: `docs/_replay.py` reproduces both readings, every difference marked.

## Who and what made it

William L. L. Williams V asked for Mahmud Miftah al-Mulk's code books to be found and directed the work. Anthropic
Claude (claude-opus-5-6) found the scans, ran the statistics and the solver, looked up the code values on the page
images, compared telegram 338 with PAAA image 196, and wrote the readings and translations. No person has yet read
the Persian against the images. The translation is the model's; a reader of Qajar Persian should check it.

## Transcription doubts

- MAX (338, line 28, first letter) - read: M; checked: image 196 enlarged, decode; the project transcription had "?"; M gives
  تهیه "prepared".
- ?SO (338, line 10, first letter) - read: not read; checked: image, decode; the letter is in the binding, so the group has no value.
- lines of 14 letters (338, lines 3, 4, 19) and of 16 letters (line 12) - read: as typed; checked: image, decode; the clerk
  dropped or added a letter, so the groups after it in the line are out of step (left as holes).
- EQE (338, line 1; for EQH, "او"), UNF (line 20; for JNF, "بر"), JNE FQH (line 24; for JNF EQH), JOF (line 26; for JNF) - read: as typed; checked: image, decode; typing slips in the name Bravin, put right in [ ] in the reading.

No sign of the 1916 telegram is marked doubtful in its source, and its letters were not compared with the images by eye
(see the gaps). They come from the WWI Cipher
  Repository's copy of PAAA RZ 201/1755, images 238-241, transcribed by George Lasry
  (https://www.ww1ciphers.com/message/paaa-rz201-1755-238-persian-berlin-bucharest), and the credit for them goes to the
  Repository and George Lasry. The decode is consistent throughout except where noted as holes.

## Code values in doubt

- خکی (1916 lines 3, 12, 13) - the book prints بیان "statement" (p. 45), but all three places need بی "without" ("left without answer", "without information", "baseless"). The book gives بی as خکظ, one letter away, so the clerk's slip is read [بی] each time (review of 28 Dec 2026).
- خمی (1918 line 30) - بیدق "flag", p. 45; the row was missing from key.tsv in the first upload and has been added.
- عقغ (1916 line 21) - the page crop reads کال; the sense wants کمال "complete". Marked [?کمال].
- دضل (1916 line 7) - read ثا; the sense wants تا "until". Marked [?ثا].
- ریص (1916 line 1, "governor") and EXB (1916 line 26, دد) - do not fit; marked doubtful.

## Remaining gaps

- 338 lines 3, 4, 10, 12, 19: out of step after a dropped or added letter - blocker: workable; try each position of the slip
- 28 groups with no value (not valid codes, or not found; `#` in the decryptions) - blocker: workable; look them up in the 1881 edition, which may differ
- the 1916 transcription, not compared with the PAAA images by eye - blocker: workable; compare it with images 238-241
- the leaves beside the 1916 telegram in RZ 201/1755, not opened for a clear copy or a German translation - blocker: workable; open them

Not part of this reading: telegrams 354, 368/369 and 1235 of June-July 1918 (same sender, same form) and catalogue 12072
(1921). The solver gives no clear table for them; they may use a different table per telegram and are short.

## Escalation

- [x] siblings - 354, 368/369, 1235 (1918) and catalogue 12072 (1921) were tried with the solver; not read. Brice Dudout tried
  354, 368, 369 and 1235 again (PR #4629, 28 Dec 2026): a table learnt on 354 and 369 gave 5 of 11 on 1235, held out, against
  0.85 asked for in advance. 354, 369 and 1235 probably share one table; not proved.
- [x] clear-pages - RZ 201/20273 images 1-214 were looked through whole on 23 Dec 2026 (research/hunt_2026-12-23/paaa/README.md);
  no clear copy of 338 is recorded there. The leaves beside the 1916 telegram were not opened (see the gaps)
- [x] known-keys - the printed code book *Nasikh al-rumuz* (1901)
- [x] print - two web searches on 28 Dec 2026 found neither telegram in print. The 1881 edition of the code book was not
  compared for the groups with no value (see the gaps)
- [x] key-rebuild - both letter tables recovered (25 letters each)
- [ ] retry - the lines of b with a dropped or added letter (3, 4, 10, 12, 19) were not tried at each position of the slip

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Persian minister, Berlin, to Persian chargé d’affaires, Petrograd, 3 July 1918](https://www.ww1ciphers.com/m/12078) (his count: 13 of 42 (partially deciphered)). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
- [Mohamed Ali, Persian chargé d'affaires, Moscow, to Persian minister, Berlin, for Teheran, 2 June 1921](https://www.ww1ciphers.com/m/9563) (his count: 88 of 288 (partially deciphered)). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
