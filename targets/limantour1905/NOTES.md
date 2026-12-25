# Limantour 1905: three Speyer & Co. code telegrams "sin traducción" (catalogue 1461, the 1905 part)

Status: in progress (maintainer review, 9 Dec 2026, round 28). 12.86 and 12.106 are read from their contemporary decodes;
12.31 is not read code word by code word, but its contemporary English translation is now known (12.24 image 4,
found by Craig Vander Galien, issue #2459; see "12.31 and its contemporary translation" below).

Two of the three telegrams are read through their contemporary decodes, which are filed under other numbers in the
same file; the third (12.31) has a contemporary English translation filed as 12.24 image 4 (issue #2459), but its
seven code values are not checked against any key, so no reading of its code words is claimed.

## Documents (CEHM-Carso, Fondo CDLIV, Colección José Y. Limantour, file CDLIV.2a.1905.12 = Speyer & Co., 1905)

| record | date, place | words | decode found | state |
|---|---|---|---|---|
| 12.31 (archivo 227591) | stamped 3 Apr 1905, New York, form No VX 33 | 11 | **12.24 image 4** (typed English translation, NY 3 Apr 1905, S P Y; found by Craig Vander Galien, #2459) | code values not checked |
| 12.86 (227646) | 25 Aug 1905, Paris, No 23, signed `medikus` | 37 | **12.87 doc. 1** (typed, Paris 25 Aug 1905, James Speyer) | read |
| 12.106 (227666) | stamped **24 Nov** 1905 (CEHM record: 14 Nov), New York, No 293 | 48 | **12.102** (typed, NY 24 Nov 1905, SPY; catalogued as a plain telegram) | read |

Images: CEHM viewer, public JPEGs `visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/1905/12/<n>/CDLIV.2a.1905.12.<n>.000N.jpg`,
no login (record n = archivo 227560 + n). No licence: images are not included here.

## System

The private cable code of Speyer & Co. ("our Cable Code"), shared with Limantour. Code words are dictionary or
dictionary-like words of several languages (German *naturstand, mengung, sandzucker, schrank*; English *headland,
nameplate, mandrake*; Spanish/Italian/Latin-like *regoadura, sarampion, rigoglio, portolano*), in an alphabetical
book with numbered pages: the supplement letters in the file give e.g. p. 32 Kammerherr, p. 84 Lustwald, p. 107
Nadelholz, p. 135 Outdrinks, p. 159 Parafonia, p. 341 Reniform, p. 408 Saepsimus, p. 602. Names and securities sit
in the early pages (Outdare = J. Y. Limantour, Ornament = Samuel Montagu & Co., Naturstand = Rock Island Co.,
Nebinort = American Bank Note Co.), phrases later. Code words take English endings: medikus / medikusas,
mengung / mengungs, serenar / serenars, schrank / schranks, outdare / outdares, stralings / stralinged. Clear English
words are mixed in. The codebook itself is not in the fund: only the supplements ("additions and alterations",
12.16 of 2 Mar 1905, 12.77 Nos 6-7 of 14 Jul 1905, 12.98 No 8 effective 1 Nov 1905; 1906.9.x Nos 5, 9-12), none of
which covers a code word of the three telegrams. Not the 1899 Núñez code (nunez1899). The code was new in 1904:
CDLIV.2a.1904.11.43 (CEHM record 223626, one page) is a covering letter of Speyer & Co., New York, 1 July 1904, to
Limantour: a copy of "our new Telegraphic Code" is sent under separate registered cover, to be used from 20 July 1904,
the old copy to be returned afterwards. The letter holds no code words. It dates the code used in the 1905 telegrams
and is consistent with the book's absence from the file (it travelled apart from the letters).

## Key and held-out test

- `pairs.tsv` / `key_frozen.tsv` (109 code words): built only from other glossed telegrams of the fund (code form +
  typed decode, or decode written under the code): 1905.12.10, 12.17, 12.22, 12.34, 12.35, 12.41, 12.53, 12.81, 12.88
  and 1906.9.9/9.10. Order of work: the pairs up to 12.53 were written before 12.87 was opened; 12.81 and 12.88 were
  seen before 12.87; 12.102 and 1906.9.10 after (sleekstone = silver comes from 1906.9.9, aligned on the clear word
  *interior*). Some pairs are marked ambiguous in pairs.tsv.
- Preregistered single measure (`scripts/measure.py`, prereg hashed and timestamped by DigiCert RFC 3161 on
  2026-12-09 07:28:16 GMT before the run): of the 46 code tokens of 12.86 and 12.106, **5 are covered** by the frozen
  key (medikus, medikusas, relazadas, sleekstone, schranks); **5/5 agree** with the contemporary decodes;
  S = 1.000, best of 200 permuted-key witnesses 0.400 (mean 0.010) -> pass by the rule S >= 0.85 and S >= best + 0.30
  (`heldout_measure.txt`). Coverage is small: the test shows that 12.87 doc. 1 and 12.102 are the decodes of 12.86
  and 12.106 and agree with the code as used elsewhere; the other 41 code values rest on those decodes.
- Further support: date, place, sender and word count match; every clear word falls in step; repeated code words
  map to repeated values (naturstand x3 = Rock Island Co. x3; mengung x2 / mengungs = B. F. Yoakum / Yoakum's;
  serenar(s) = road(s); rosenranke x2 = Mexican dollars; miethshaus x2 = San Francisco).
- `key.tsv`: the 41 distinct code words of 12.86 and 12.106 with their values and basis.

## Content

- 12.86 (Paris, 25 Aug 1905): James Speyer, confidentially, as a director of the Rock Island system (which includes
  the St. Louis & San Francisco), says that no Rock Island director is interested in B. F. Yoakum's roads, that Yoakum
  cannot bring Rock Island traffic over the proposed road, and that Yoakum is close to Henry Clay Pierce and other
  Mexican Central interests. Limantour's answer of the same day is 12.87 doc. 2.
- 12.106 (New York, 24 Nov 1905): Speyer & Co. bid 50 5/8 cents per Mexican dollar for up to 250,000 Mexican dollars
  delivered to the Hongkong & Shanghai Bank at San Francisco, paid on delivery, or a price in pence payable in London
  ("agrefant thirty one thirty seconds" = the clerk's "24 (?), 31, 32"; agrefant left open); the bid rests on
  quotations from Samuel Montagu & Co. Limantour declined on 25 Nov (12.107: "much better offers").
- 12.31 (New York, 3 Apr 1905, 11 words, ends with the clear "petits bleus", a term Speyer uses for a security in
  12.22 and 12.104): falls between the settlement of the Paris quotation of the 4% Gold Bonds (12.22, 12.32) and
  Limantour's congratulations of 4 Apr (12.32). None of its code words (stralings, headland, heedman, salzhecht,
  rogueship, scidarum, sestermos) is in the frozen key. Its contemporary translation is 12.24 image 4: "Refer to our
  wires of March 17th and 20th. Paris wires meeting has ratified sale 'Petits Bleus'." (S P Y). Code values not checked.

## Counts
12.86: 34 units, 34 with a value (1.00); 12.106: 48 units, 47 with a value, agrefant unresolved (0.979); the running
English texts are about 415 and 400 characters. 12.31: 11 units, only the clear words (wires, has, petits bleus) are
read here; the 7 code words stay unread in the count (0/7) although the message is known from 12.24 image 4.

## Open
- 12.31: its translation is found (12.24 image 4). What is missing is the code values: widen the key with glossed
  Speyer telegrams not yet used (1905.12.23, 12.26, 1904.11.61, 1903.7.x) and test the candidate values below on any
  of them that contains one of the seven code words.
- More glossed Speyer telegrams (1903.7.68/71/95/97, 1904.11.61, 1905.12.26 long telegram, 12.76) would widen the
  frozen key. 12.23 and 12.26 do have decodes: 12.24 images 2-3 and 12.26 image 6 (issue #2985; corrected 21 Dec 2026).
- 1904 data (PR #2762, Brice Dudout): `speyer1904/` holds transcriptions of the 1904 Speyer telegrams (CEHM
  CDLIV.2a.1904.11, fichas 44-70) and a graded 309-word code table. Against `key_frozen.tsv`: 21 common code words,
  16 agreeing, 0.76, under the 0.80 set beforehand, so the same book is **not established**; the 1904 table is data,
  not key material for this target (`speyer1904/README.md`).

## Maintainer review (9 Dec 2026, round 28)

- Contributed by Brice Dudout (PR #1564), with Claude agents; lead: catalogue 1461 (Daniel Bourdeau).
- Sibling: `limantour1909` is a different correspondence (López Portillo and Reyes, 1909, a numeric key); not the same
  code. `nunez1899` is the 1899 code, which the contributor checked is not this one. No other target on the Speyer code.
- Outcome method: read from existing decipherment. The text of 12.86 and 12.106 comes from the typed decodes 12.87 doc. 1
  and 12.102; the frozen key only shows that those decodes belong to these telegrams (5 of 46 code tokens covered, all
  agree). The held-out test is preregistered with an RFC 3161 token (DigiCert, 07:28:16 GMT), but its coverage is small
  and it cannot test the other 41 code values, which rest on the decodes alone.
- Read share recounted on code words only: 45 of 53 (0.849): 12.86 22/22, 12.106 23/24, 12.31 0/7. The contributor's 0.914
  counted clear words too.
- The CEHM viewer was not reachable from the review (proxy refusal), so the transcriptions were not compared with the
  images here. The readings of 12.86 and 12.106 read as English sentences (the contributor's blind review is grade A).
- Profile fixes: length unit "mixed", plaintext location "none", nomenclator kinds within the schema, the 12.31 text
  entry removed (no decryption), the "key" credit made a verification credit.

## Glossed telegrams and lists of 1905-1906 (issues #2985, #2998, #3001; review round 21, 21 Dec 2026)

Vincent Johansson reported 18 more glossed Speyer telegrams (1905.12.23-12.76 and 1906.9.12-9.59) and seven supplement lists. The check on
the images, the values seen and the corrections are in `speyer1905_1906/README.md`. For 12.31, rogueship = meeting is attested in two
telegrams of 1906 and salzhecht = Paris in the 1904 telegrams; stralings has a sibling form, stralinged = refer to our wires of. The other
four stay candidates. His transcriptions, lists and merged key table came in with PR #3036 (`speyer1905_06/`, 22 Dec 2026); the read share stays 45/53. Four rows of `key_frozen.tsv` are
corrected there (subtenses, suedpoles, schrank, ravines) and a fifth is doubtful (pannicolo); the frozen file itself is not edited.

Issue #3108 (`speyer1904_08/`, 22 Dec 2026) adds seven more telegrams with their decodes, of 1904, 1907 and 1908, and a supplement letter of 1 June 1907:
41 code words that the tables of 1905-1906 do not have. *Alpentrift* is 50,000 (1904.11.102), so *antappen* is 6,200,000; both corrected in
`speyer1905_06/key.tsv`. The reading of 12.31, 12.86 and 12.106 does not change.

## Transcription doubts

- sardavit (12.106 L06), final -it - read: sardavit; checked: decode (= pence in 12.102); image not checked here.
- prusions (12.106 L07), p or f - read: prusions; checked: decode (= deliveries in 12.102); image not checked here.
- amtsname (12.106 L02), squeezed in the margin - read: amtsname; checked: decode (= 250,000); image not checked here.
- sestermos (12.31 L02), the clerk's correction mark over -t- - read: sestermos; checked: image (contributor); no decode.

## Remaining gaps

- 12.31 (3 Apr 1905), 7 code words - blocker: no-key-material; the message is known from its contemporary translation
  (12.24 image 4, #2459), but none of the seven code words is in the frozen key and the codebook (1904.11.43: sent
  under separate cover) is not in the fund. Candidate values below are unchecked.
- 12.106, agrefant - blocker: no-key-material; the 1905 decoder wrote "24 (?)"; the word is in no other telegram seen.

## Escalation

- [x] siblings: file 12.1-12.110 searched for decodes (12.87, 12.102 found); 1906.9.9-10 used for the frozen key.
- [x] clear-pages: the typed decodes are the clear pages; for 12.31 the clear page is 12.24 image 4 (Craig Vander
  Galien, #2459).
- [x] known-keys: the Speyer supplements 12.16, 12.77, 12.98 and 1906.9.x (no code word of the three telegrams); the 1899
  Núñez code (nunez1899) ruled out.
- [ ] print: no edition of the Limantour-Speyer cables searched.
- [ ] key-rebuild: more glossed Speyer telegrams (1903.7.68/71/95/97, 1904.11.61, 1905.12.26, 12.76) would widen the
  frozen key and may cover 12.31's code words.
- [ ] retry: 12.31 code values once more key pairs are found (the decode itself is found).

## 12.31 and its contemporary translation (update 19 Dec 2026)

- Source: Craig Vander Galien (issue #2459, 15 Dec 2026) identified the typescript CDLIV.2a.1905.12.24, image 4, as the
  contemporary English translation of 12.31; Daniel Bourdeau recorded it in catalogue entry 1461 (16 Dec 2026, code
  values "not checked", no reading of the code words claimed). The CEHM images are not reproduced here.
- Typescript (re-read on the CEHM image, 19 Dec 2026, by an AI agent for the contributor): "Telegrama / Nueva York,
  Abril 3 de 1905. / Sr. Lic. Don José Y. Limantour. / México. / Refer to our wires of March 17th and 20th. Paris wires
  meeting has ratified sale "Petits Bleus". / S P Y." SPY is the cable address of Speyer & Co., New York
  (letterhead of 1904.11.43). Same city, date and addressee as the form VX 33 (stamped
  ABR 3 1905); the form's 11 words were re-checked on the image of 12.31 (as in transcription_1905.txt).
- Shape: 11 words on the form (7 code words + wires, has, petits bleus) against 17 English words in the typescript.
  The three clear words fall in the same order, so the translation keeps the order of the telegram.
- Check by the order of the key (an analysis, made after the typescript was read, not preregistered): in the frozen
  key the code words of the phrase section (pallidity ... suedpoles) run in the alphabetical order of the plain
  keyword (pandspels affairs, pangam afford, panificem agree ... seeluft regret, seepfau relation, seerose remain),
  with a few exceptions (plaustro = (an) offer, sollzunge = Mexico); the date entries run in date order (hawbuck =
  23 Feb, heliolatry = 20 April, helmles = 24 April, hemigale = 6 May). Each candidate below falls in the place the
  key's order predicts for its value. This is consistency, not proof: the bracket is wide, places and names partly
  sit in their own section, and no candidate is in a glossed telegram.

| code word(s) | aligned English | grade | basis |
|---|---|---|---|
| wires, has, petits bleus | wires, has, "Petits Bleus" | certain | clear on the form and in the typescript, same order |
| rogueship | meeting | probable | only code word between "wires" and "has"; key order: rincolite (management) < rogueship < rossmuehle (Municipal) |
| salzhecht | Paris | hypothesis | code word just before clear "wires", where the typescript has "Paris"; key order: rubrensis (nominal) < salzhecht < sambuco (participation); place names are not always in this section (sollzunge = Mexico). Against it: the 1904 Speyer telegrams (CEHM CDLIV.2a.1904.11.44-70, checked after this alignment) code Paris as outlast seven times, and it is not established that 1904 and 1905 use the same book |
| scidarum | ratified | probable | first of the two code words before "petits bleus"; key order: schrotmaus (quotation) < scidarum < seeluft (regret) |
| sestermos | sale | probable | second of the two; key order: separatif (responsability) < sestermos < shelducks (seems); the swap with scidarum would break both brackets |
| stralings | refer to our wires of | probable | first code word; key order: stracotto (before receipt of your wire) < stralings < streifmaus (we shall wire in a few days), a "wire" phrase; compare revuelto = this refers to our letter of. The exact span (with or without "of") is a hypothesis |
| headland, heedman | March 17th, (and) 20th | hypothesis | the two words between stralings and salzhecht; both fall in the date section between hawbuck (23 Feb) and heliolatry (20 April), in date order; how "and" and the month are carried is not known |

- Not a reading and not a measure: the seven values are candidates. 12.31 is too short for a held-out portion
  (7 code words, none in the frozen key), so no test can be run on it alone; the read share above stays 45/53 on
  code words.
- What would test them: a glossed Speyer telegram not used for the frozen key that contains one of the seven code
  words (1905.12.23, 12.26, 1904.11.61, 1903.7.x), opened only after these candidates are frozen.
