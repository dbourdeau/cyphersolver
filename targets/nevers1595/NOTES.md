# Nevers to Villeroy, Saint-Quentin, 16 August 1595 — BnF fr. 3993 no. 102, ff. 148r–149r

Catalogue entry 277. Status: **read in part** (1 January 2027): 126 of 183 cipher words, key recovered from the
ciphertext. Contributed by chikchikchak. An AI agent (Claude Opus 5.6) did the work on the contributor's behalf; no
person has checked the transcription or the reading.

## What the letter says

Louis de Gonzague, duke of Nevers, commands the King's small army in Picardy; Villeroy, secretary of state, is with
Henri IV at Lyon. Fuentes has taken Doullens and is closing in on Cambrai. The clear text describes the town: the
governor fears his own people on the day of the assault, they are paid "en monnoye de chaudrons rouges" (the copper
siege money) and worked on by their archbishop, and there are only 1,600 men for two breaches and the citadel. The
cipher carries the military judgement:

* the time the King must take to come has to be kept from the enemy (passage 0);
* "cambre se perdera [si] Roy ne les secourt bien tost ou nous natardions le conbat" (1);
* the army would have to come within a league and a half of the enemy, between Le Catelet and Cambrai, without cover,
  and could not stay more than a day (2);
* two thousand men must be risked (3), and the retreat would be made in terror (5);
* seen at Marcoing and moving towards Noyelles, with five thousand men, "nous nous trouerons bien engages et bien
  foibles" (6, 7); "dens dix iours le [coup] se frapera" (8);
* his own choice: from Marcoing take all the men into Cambrai, send out two days later those who could not live there,
  and hold until the King comes (9). He adds that the King should say so if he cannot come (10).

## Historical context

From other letters in the same volume, read here quickly from the images and not checked by a person:

* f. 172, Nevers, 17 August: the 350 horse he has sent, with the 300 already in Cambrai, can open the way for more
  cavalry and infantry, but only before the enemy finishes his forts; after that it would take a battle.
* f. 204, Nevers to the King, 18 August: he put his own son at the head of the relief. It left at seven in the evening
  on Tuesday 15 August and got in the next morning. Forts and trenches are going up "à l'exemple de Gruningue".
* f. 202, Nevers to Villeroy, 18 August, in clear: the King should try by every means to save the place.
* ff. 177–200: a printed pamphlet of 1595 with letters from Cambrai about the same relief.

The town opened a gate to the Spanish on 2 October, and the citadel surrendered some days later (J. Rickard,
historyofwar.org, *Siege of Cambrai*, 2018). France gave up its claim at Vervins in 1598.

## The cipher

Mixed homophones: figures 1–27 and about 45 drawn signs, each worth one letter; two syllable signs (re, de); signs for
whole words (Roy, hommes, faire, nous, les, bien, un, et, que, plus). The writer does not separate the figures, so 2 and 20, or 1
and 16, have to be told apart by the sense. 616 units, 93 different; 76 have a value (596 units), two of them as nulls.

| letter | figures | letter | figures |
|---|---|---|---|
| a | 2, 4 | l | 15 |
| b | 22 | m | 13 |
| c | 16 | n | 12 |
| d | 14 | p | 19 |
| e | 1, 3 | r | 20 |
| g | 11, 23 | s | 17 |
| i | 5, 8, 27 | t | 21 |
| o | 6, 7 | u | 9, 10 |
| | | z | 26 |

The full key is `key.tsv`. Its last columns give each sign's uses, how many stand in words that are read, and a grade:
51 signs "sure" (three or more), 24 "probable", 1 "proposed". The word signs for nous, les, bien, un, que, ie and plus
and the two nulls come from the sense and are graded "probable" at most. 72 stands for the enemy, in the clear
text (as the September session saw) and in passage 2.

## Why the earlier attempt failed

1. **The transcription joined different signs.** A plain ring, a ring with a bar on the left and a ring with a bar on
   the right are three letters (u, m, i). The same holds for c (i) and barred c (d), for the reversed c with and without
   bar, for the plain and barred infinity signs, and for the ring joined to a d.
2. **Two whole lines of f. 148v were missing** ("Car an· 12 14 10 20 …" and "21 20 7 9 3 …").
3. **Syllables and words were not in the model.** The syllabic solver failed its own control, as its notes say.

`ct.txt` is a new transcription; the names of its signs are at its head. The old files stay for the record.

## How the key was found

`solver.c` is a homophonic annealer. A sign may be a letter, a consonant and vowel, a vowel and consonant, a null or an
unknown word. The score is a 5-gram model of French of about 1600 (59 million letters, from some 70 Internet Archive
texts, not included). First it was run on matched controls of 690 units and 88–96 signs, which it reads. On the letter,
runs under different lists of allowed values gave the same core letters before any word was guessed. The word signs and
the rare letters were then settled by hand from the sense.

## Checks

* **Blind runs** (`blind_runs.txt`, `python check.py blind blind_runs.txt`): eight restarts with no value given. Six
  agree with the final key on 64–70% of the 533 letter units, one on 43%, one on 3%. These solver runs do not know the
  words proposed by hand.
* **Shuffled keys** (`python check.py CORPUS`): the key scores −2.238 per letter; the same values dealt out at random
  among the signs average −3.813 (sd 0.117), best of 2,000 −3.445.
* **The project's test** (`docs/_validate.py nevers1595`): pass. The key scores −2.251; random keys −4.105 (z 8.4); the best
  key refitted to shuffled text −2.581.
* **Places**: Catelet, Cambrai, Marcoing and Noyelles fit the siege and the distances given in the clear text.
* **Other keys**: the figures agree at no compared place with nos. 37, 35, 20 and 19 of fr. 3995 (issue #3021).

## Reading

`decryption.txt` is the unedited output of the key. `reading.txt` gives the passages with the clear words around them.
A word with any letter changed or supplied, or with an unknown sign, is a hole, also when the sense is plain
("sucedet" for succeder, "pouroiet" for pourroient). `words.py` lists and counts the words (`reading.tsv`).
The copyist or the cipher clerk seems to have made slips; where I checked such a place again, the page does show what
`ct.txt` has.

## Remaining gaps

- 20 units of 17 signs without a value (WO three times, H2 twice, the rest once) - blocker: too-short; too few uses to settle a value
- 19 words that contain such a sign - blocker: too-short; they fall with the signs
- 31 words with every sign known but a letter off or missing - blocker: needs-physical-access; the page shows these signs, so only the letter as sent can tell a slip from another word
- the letter as sent, and BnF fr. 3992 no. 108 (f. 196), Nevers to Villeroy, Troyes, 13 June 1595, "avec chiffre", perhaps in the same cipher - blocker: needs-physical-access; the BnF catalogue shows no online images of fr. 3992

Ideas for open signs, not used in the count (the sense asks for them, but each rests on one place, or on places that
allow more than one word): WO "cavalerie" or "chevaux", XX "en", ZZ "end", R2 "e", w "si", w1 w2 "m b", OR2 "iu", + "y", z "iusques".

## Transcription doubts

- first sign of passage 1; read: E (nous), heavily rewritten; checked: image, decode ("desireriez bien fort que nous puisions")
- "72" in passage 2; read: one number, the code for the enemy, which the clear text uses too; checked: image, decode (the earlier cut 7 24 gave "do[24]")
- three minims with a long last stroke (m2, passages 1 and 9); read: a sign of its own, que or qui; checked: image, decode
- "20 2 27" in Cambrai (passage 2); read: 2 0 2 2 7 on the page, cut 20 2 27; checked: image, decode
- two blotted signs in Marcoin (passage 6); read: p and t, taken as cancelled; checked: image, decode (without them the name is complete)
- two struck signs in passage 9; read: cancelled by the writer, left out; checked: image, decode
- hooked sign in passage 11; read: h (r) in "secosrs", first copied as 5; checked: image, decode
- last sign of passage 13; read: 21 (t), where succeder wants 20 (r); checked: image, decode; kept as on the page

## Escalation

- [x] siblings: fr. 3993 no. 133 (18 Aug, f. 202) is all clear; the September notes give it ff. 173-174, which is another letter of 17 August. The BnF catalogue of fr. 3974-3994 lists one more Nevers to Villeroy letter with cipher, fr. 3992 no. 108, not online
- [x] clear-pages: none; the copy has no decipherment and no gloss
- [x] known-keys: fr. 3995 nos. 60, 65, 66, 68-76 and the Balagny alphabet (22 September); nos. 37, 35, 20, 19 (1 January)
- [x] print: Memoires de Nevers (1665) t. 2 searched on 22 September, not printed there; Tomokiyo lists it undeciphered
- [x] key-rebuild: done from the ciphertext, see above
- [x] retry: solver rerun without values; second pass over all lines at full size with the clear text, 120 of 180 to 133 of 183 words (126 in review, when the word signs que, plus, un and ie were counted as holes)

## Credits

Satoshi Tomokiyo (Cryptiana) listed the letter as undeciphered and described its signs. This project's session of
22 September 2026 located the pages, tested the Nevers keys and ruled out a plain reading of its transcription.
Its notes are kept in `notes_2026-09-22.md`; their conclusion that the runs cannot be broken without the key no longer
holds.
