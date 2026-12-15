# iskra1901_1903: cipher passages in letters to the Iskra editors, 1901-1903 (leads 4571-4574)

Status: in progress (maintainer review, 9 Dec 2026). The doc. 449 block is deciphered with the Gimn key; the other
three letters are in other keys that are not identified, so under "one key, one entry" doc. 449 should become its own
target before it is written up, and the three unread letters stay open (see Remaining gaps and Escalation).

Source for all ciphertext: *Perepiska V. I. Lenina i redaktsii gazety „Iskra“ s sotsial-demokraticheskimi organizatsiiami v Rossii, 1900-1903*, 3 vols (Moscow, 1969-1970). PDFs: leninism.su/images/PDF/perepiska11.pdf, perepiska2.pdf, perepiska3.pdf. The ciphertexts are transcribed from the printed pages. No manuscript was seen and no page images are reproduced.

| lead | doc. | letter | tokens | state |
|---|---|---|---|---|
| 4572 | 449 | Lepeshinskii, Pskov → editors, before 6 June 1902, final block | 42 | **read** (short): Lenin's London address |
| 4571 | 266 | Basovskii, Kyiv → editors, ≤ 9 Dec 1901 (police intercept) | 152 | not read |
| 4573 | 517 | Bogdanov, Vologda → editors, 18 July 1902 | 17 | not read |
| 4574 | 1319 | Elizarova, Samara gub. → Lenin, 9 July 1903 | 5 + 13 | not read |

## 4572: Lepeshinskii, doc. 449, final block: read

**System.** Row.letter coordinates on a poem: row = line of the poem, letter = position in the line. Pre-1918 spelling; hard signs count as letters. Clear letters and figures sit inside the run ("Ф", "30"). Krupskaya's reading "Уфу" = 18.6 15.11 Ф 16.6 7.4 9.22, in the same letter, shows the same habit.

**Key.** Martov's "Гимн новейшего русского социалиста" (Zarya no. 1, 1901). Rows are counted from the poem's 2nd line. This key and its starting line come from A. V. Sinelnikov, *Shifry i revoliutsionery Rossii*, Appendix 2 no. 14 (leninism.su/images/PDF/sinelnikov.pdf).

**Departure from Sinelnikov.** Sinelnikov says Lepeshinskii counted the refrain "Тише вперед, рабочий народ" as one line, so he worked from a manuscript copy. He reports that the key fails on the final block (Appendix 4 no. 6). Both statements hold, but for different parts of the letter:
- the nine words in the body (seven runs of groups) that Krupskaya deciphered at the time decrypt only with the one-line refrain;
- the final block decrypts only with the refrain on two lines, as printed in Zarya.

`python3 scripts/decode.py` prints both tables side by side (verification/decode_output.txt).

**Check against a decipherment made at the time.** The printed-lineation table, counted from the 1st line, decrypts doc. 277 (Dimka, i.e. I. G. Leman-Smidovich, Kyiv, 16 Dec 1901). The edition prints the period reading "Киев, Большая Житомирская …, Софье Николаевне Афанасьевой": deciphered by Krupskaya, except the surname, which the 1969 compilers deciphered (footnote ****: "кроме фамилии, расшифрованной подготовителями"). 44 of its 47 enciphered letters agree with that reading. The three differences are all in Krupskaya's part: 3/5 gives к for б (Большая), 6/3 gives с for я (Житомирская), 11/5 gives в for ф (Софье). The surname agrees in full. With the refrain on one line, only 41 of 47 agree. `scripts/decode.py` prints both counts and the differences. The Gimn was Dimka's key in 1901 (Sinelnikov, Appendix 2 no. 14).

**Reading.** See reading_449.md and 449_en.md: "‹иа› Якоб Рихтер, Холфорд — сквер 30, Пентонвил[л], Лондон ВС" ("‹Ia› Jakob Richter, Holford Square 30, Pentonville, London W.C."). The cipher has a single л between "Pentonvil-" and "London"; we restore the second one as [л]. This was Lenin's address in London, 1902-1903. The edition corroborates it: doc. 450, note "probably J. Richter's", and doc. 528, "JaKOB etc.".

**The opening ‹иа›.** These two groups (10.2 2.2) may be dummy fractions. Sinelnikov reports that Lepeshinskii began to insert dummy fractions in January 1902; his example is "Уфу" in this same letter, where the one-line table gives ъ у [Ф] у ъ ·. "Жоржу" also has two extra groups (жоржуъъ). We leave ‹иа› unresolved.

**Hypothesis, unproven.** The block may have been written by Krupskaya on Lepeshinskii's letter, as the address to send in reply. That would explain why it uses the printed text of the poem rather than Lepeshinskii's own lineation. The manuscript (TsPA IML f. 2, op. 1, d. 769, l. 18v) would settle the hand.

**Counts in Sinelnikov.** His Appendix 4 no. 6 gives 43 fractions for the block; we count 42 groups, 40 enciphered letters plus "Ф" and "30" (43 if the printed dash is counted). His no. 7 cites Bogdanov's letter as "№ 515"; it is doc. 517.

## Not read: what we found, for other contributors

We tested about 25 keys under these variants:
- start at row 1 or 2;
- hard signs added or dropped;
- letters counted from either end;
- rows reversed;
- the two numbers swapped.

The keys: the Gimn (both lineations); Nadson "Друг мой, брат мой" (checked on Sinelnikov's "Сев[ерным] союзом"); Tanya's key, Nadson "Песни Мефистофеля" from "Как он вошел"; and from memory Lermontov "Дума", "Сон", "Ангел", "Выхожу один я на дорогу", "Парус", Pushkin "Пророк", "Брожу ли я", "У лукоморья", "Песнь о вещем Олеге", "Узник", "Зимний вечер", "Я помню чудное мгновенье", "Есть на Волге утес", Gorky "Буревестник", the Warszawianka, the Russian Marseillaise, Yazykov "Нелюдимо наше море", Nekrasov "Сеятелям", "Железная дорога", "Калистрат", "Отпусти меня, родная". "Дума" is the 1901 key of the Kyiv Iskra group; we checked it on doc. 18. We scored each output with a trigram model trained on vol. 2 of the edition. None rose above noise.

**4571 Basovskii (doc. 266).**
- Row.letter on a text of at least 9 lines. Highest letter number used per row:
  - row 1: 18
  - row 2: 11
  - row 3: 23
  - row 4: 19
  - row 5: 22
  - row 6: 19
  - row 7: 16
  - row 8: 17
  - row 9: 7

  So row 3 has at least 23 letters, row 5 at least 22, and so on.
- 152 tokens, 100 distinct. Most frequent: 3.8, 7.10 and 9.2 (4 each).
- With so few repeats it cannot be solved from the ciphertext alone. The key text is needed.
- Candidate keys still untested here:
  - Krylov "Пловец и море" (Vecheslov's 1901 key; Basovskii belonged to Vecheslov's Berlin "neutral group");
  - Leman's no. 1 key, Nekrasov "Внимая ужасам войны", which fails the row-3 bound in its usual lineation.
- Possible crib: the editors' offer in doc. 192, "взять на себя заведование всей транспортной частью". Span 1 ("Вы предлагали мне …", 20 letters) may refer to it.

**4573 Bogdanov (doc. 517).**
- 17 fractions; rows 1-9, letters up to 20.
- The letter says the key is "the one I agreed with Tanya (?)". Tanya's key as known from 1903, Nadson "Песни Мефистофеля", fails here.
- Krupskaya's reply (doc. 527) shows the editors could not read it either ("we do not understand which address you ask for"). Context: the request is "an address for a meeting and, more important, [cipher]".

**4574 Elizarova (doc. 1319).**
- Two-figure tokens are row digit + letter digit. A dot is written when a figure reaches 10 (3.10, 3.20, 10.4).
- The editors read "Порт-Артур" from 11 24 34 ?.7 15 21 93 12 33 46. The letter prints the word in the locative, "в Порт-Артуре", so the 10 tokens are most likely портартурѣ (ѣ or е, not ъ). Read as row+letter, it fixes these key letters:
  - row1 = п у ? ? а
  - row2 = р ? ? о
  - row3 = ? ? р р
  - row4[6] = ѣ (or е)
  - row9[3] = т
- Read as letter+row instead:
  - row1 = п р
  - row2 = у
  - row3[3] = р, row3[9] = т
  - row4 = ? о р
  - row5 = а
  - row6[4] = ѣ (or е)
- The letter+row reading gives the more natural key-text start ("Пр…").
- Neither the Tomsk key (Lenin, *Razvitie kapitalizma*, 1899, p. 274), nor "Брожу ли я" (the Ulyanov family key), nor any poem above fits more than 3 of the 9 constraints.
- Plekhanov's *Obosnovanie narodnichestva…* (1896), pp. 150 and 200, the keys of the Samara Iskra bureau, could not be checked here.

Also tested without result (9 Dec 2026): the 214 fables of Krylov on Wikisource (including Vecheslov's "Пловец и море"), Lermontov "Три пальмы", "Пророк", "К гению", Pushkin "Граф Нулин", Nekrasov "Внимая ужасам войны", "Маша", "Похороны", "Саша", each line taken as a starting row; and, for 4573, Bogdanov's own poem "Мысль человечества" (his 1904 key, text in Sinelnikov). The "Tanya" of 1902 in 4573 is probably Lidiia Kantsel (Martov's sister), not the Tver "Tanya" of 1903.

## Prior art

- Sinelnikov, Appendix 4 nos 5, 6, 7 and 11: all four listed as unread.
- Searched 9 Dec 2026, with nothing found: the repository's targets and catalogue, our own files, and web search.
- Sinelnikov's 2026 revision on libmonster.ru (*Obojudoostroe oruzhie*) could not be consulted. curl gets an anti-bot JavaScript challenge, and an ordinary browser gets 403 Forbidden. Web search finds no other copy. Whether that revision reads these passages is unknown.

## Credits

- Key: A. V. Sinelnikov (identification of the Gimn key and its starting line).
- Control: N. K. Krupskaya's decipherments made at the time, as printed by the 1969 editors.
- Lead: Daniel Bourdeau (4571-4574).
- Work: Claude agents run by Brice Dudout.

## Maintainer review (9 Dec 2026, round 27)

- The decode was checked by hand on the first tokens of the doc. 449 block (10.2 и, 2.2 а, 1.6 я, 2.5 к, 11.4 о,
  rows from the poem's 2nd line) and `scripts/decode.py` was rerun; the output agrees with
  `verification/decode_output.txt`. The two lineations are the only choice made; the key is not fitted to the block.
- Contamination: *Perepiska* prints Krupskaya's readings of the nine body words (seven runs of groups) of doc. 449 and of doc. 277, but
  not of the final block, which its editors only guessed at (doc. 450, note: "probably J. Richter's"). Sinelnikov
  says the key fails on the block. No earlier reading of the block is known, apart from Sinelnikov's 2026 revision,
  which could not be opened.
- Read bar: the block has 8 cipher words with two holes (‹иа›, and Пентонвил[л] with its restored letter: round 28
  recount after 12cec5a), so it is read under the short-text floor (at most 2 holes)
  (`floor_used`); the profile had 0.95, then 0.875, now 0.75 with the floor recorded.
- Duplicates: leads 4571-4574 match no existing target or catalogue entry (searched `targets/*/profile.json`,
  `catalogue.json`, `research/leads.json` for the lead ids, Iskra, Lepeshinskii, Basovskii, Bogdanov, Elizarova).

## Transcription doubts

- none: the ciphertext is transcribed from the printed edition (no manuscript seen), not from handwriting; each
  token of the doc. 449 block gives a letter of the address under the key, and the clear "Ф" and "30" are printed as
  such. The manuscript (TsPA IML f. 2, op. 1, d. 769, l. 18v) was not seen.

## Remaining gaps

- doc. 449, first two letters ‹иа› - blocker: too-short; two tokens with no context; possibly dummy fractions
  (Sinelnikov) or a false start; the manuscript would show which.
- doc. 449, Пентонвил[л] - blocker: needs-physical-access; the printed cipher has one л for Пентонвилл + Лондон; only
  the manuscript can show whether the edition or the writer dropped it.
- doc. 266 (Basovskii), 152 groups - blocker: no-key-material; about 25 poem keys and the 214 Krylov fables fail;
  100 distinct groups among 152, so the key text is needed.
- doc. 517 (Bogdanov), 17 groups - blocker: no-key-material; the 1902 "Tanya" key is not identified, the 1903 one
  fails, and Krupskaya could not read it either (doc. 527).
- doc. 1319 (Elizarova), 5 + 13 groups - blocker: not-attempted; Plekhanov's *Obosnovanie narodnichestva* (1896),
  pp. 150 and 200, named as the Samara bureau's keys, has not been tried.
- Sinelnikov, *Obojudoostroe oruzhie* (2026) - blocker: not-attempted; the libmonster.ru copy refuses scripts and
  browsers; whether it reads any of these passages is unknown.

## Escalation

- [x] siblings: doc. 277 (Dimka, same poem) used as a control; doc. 450 and 528 corroborate the address.
- [x] clear-pages: the edition prints Krupskaya's readings where they exist; none for the four passages.
- [x] known-keys: Sinelnikov's keys for the period, about 25 poems and the 214 Krylov fables tried.
- [ ] print: Sinelnikov's 2026 revision not opened; the 1896 Plekhanov edition not found.
- [n/a] key-rebuild: the unread passages are too short and too varied (100 distinct groups in 152) to rebuild a
  key text from the ciphertext alone.
- [ ] retry: to do once a key text or Sinelnikov's revision is found.

## Maintainer review (9 Dec 2026, round 28)

- 12cec5a (Brice Dudout) integrated: the doc. 277 comparison was rerun (`scripts/decode.py`: 44 of 47 letters agree
  with the period reading on the printed table, 41 of 47 on the one-line table, the three differences all in
  Krupskaya's part); the surname credited to the 1969 compilers; nine body words, not seven; ‹иа› as possible dummy
  fractions; Sinelnikov's 43 fractions and "№ 515" explained.
- Recount: Пентонвил[л] now carries a restored letter, a second hole; the block reads 6 of 8 words, still under the
  short-text floor.
- Still in progress for the reasons of round 27: doc. 449 needs its own target (one key, one entry), and Plekhanov
  1896 (doc. 1319) and Sinelnikov's 2026 revision are untried.
