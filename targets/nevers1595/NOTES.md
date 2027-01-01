# Nevers to Villeroy, Saint-Quentin, 16 August 1595 — BnF fr. 3993 no. 102, ff. 148r–149r

Catalogue entry 277. Status: **read in part** (1 January 2027): 120 of 180 cipher words, key recovered from the
ciphertext. Contributed by chikchikchak. An AI agent (Claude Opus 5.6) did the work on the contributor's behalf; no
person has checked the transcription or the reading.

## What the letter says

Louis de Gonzague, duke of Nevers, writes to the secretary of state Villeroy while Fuentes besieges Cambrai. The clear
text asks for a decision; the cipher carries the military judgement:

* "Cambré se perdera si [le] Roy ne les secourt bien tost";
* to help the town the army must come within a league and a half, "entre Catelet et Cambrai", where there is neither
  cover nor forage, so that it cannot stay more than one day;
* or two thousand men must be risked;
* "nous nous trouerons bien engagés et bien foibles";
* "dens dix iours le coup se frapera".

Marcoing and Noyelles, named in the cipher, lie side by side south-west of Cambrai. The town fell in October 1595.

## The cipher

Mixed homophones: figures 1–27 and about 45 drawn signs, each worth one letter; two syllable signs (re, de); signs for
whole words (Roy, hommes, faire, nous, les, bien, un, et). The writer does not separate the figures, so 2 and 20, or 1
and 16, have to be told apart by the sense. 618 units, 92 different; 70 have a value (588 units).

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
50 signs "sure" (three or more), 18 "probable", 2 "proposed". The word signs for nous, les, bien and un come from the
sense and are graded "probable" at most. 72 stands in the clear text for the enemy, as the September session saw.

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
  agree with the final key on 64–70% of the 537 letter units, one on 43%, one on 3%. These solver runs do not know the
  words proposed by hand.
* **Shuffled keys** (`python check.py CORPUS`): the key scores −2.257 per letter; the same values dealt out at random
  among the signs average −3.810 (sd 0.118), best of 2,000 −3.403.
* **The project's test** (`docs/_validate.py nevers1595`): pass. The key scores −2.266; random keys −4.222 (z 9.3); the best
  key refitted to shuffled text −2.610.
* **Places**: Catelet, Cambrai, Marcoing and Noyelles fit the siege and the distances given in the clear text.
* **Other keys**: the figures agree at no compared place with nos. 37, 35, 20 and 19 of fr. 3995 (issue #3021).

## Reading

`decryption.txt` is the unedited output of the key. `reading.txt` gives the passages with the clear words around them.
A word with any letter changed or supplied, or with an unknown sign, is a hole, also when the sense is plain
("sucedet" for succeder, "pouroiet" for pourroient). `words.py` lists and counts the words (`reading.tsv`).
The copyist or the cipher clerk seems to have made slips; where I checked such a place again, the page does show what
`ct.txt` has.

## Remaining gaps

- 30 units of 22 signs without a value (WO, q, u three times each; H, d2 twice; the rest once) - blocker: too-short; too few uses to settle a value
- 27 words that contain such a sign - blocker: too-short; they fall with the signs
- 33 words with every sign known but a letter off or missing - blocker: needs-physical-access; the page shows these signs, so only the letter as sent can tell a slip from another word
- two blotted signs before passage 7 - blocker: illegible; f. 148v, after "Car an"
- the letter as sent - blocker: needs-physical-access; not located

Ideas for open signs, not used in the count: WO a word for cavalry or horses, d2 "plus", H "pour", q "qu", u a null.

## Transcription doubts

- "20 2 27" in Cambrai (passage 2); read: 2 0 2 2 7 on the page, cut 20 2 27; checked: image, decode (r a i; the cut 20 22 7 gives r b o)
- the blotted signs before passage 7; read: p and t, left out of ct.txt; checked: image, decode; open
- two struck signs in passage 9; read: cancelled by the writer, left out; checked: image, decode
- last sign of passage 13; read: 21 (t), where succeder wants 20 (r); checked: image, decode; kept as on the page

## Escalation

- [x] siblings: fr. 3993 no. 133 (18 Aug, next letter to Villeroy) is all clear; see notes_2026-09-22.md
- [x] clear-pages: none; the copy has no decipherment and no gloss
- [x] known-keys: fr. 3995 nos. 60, 65, 66, 68-76 and the Balagny alphabet (22 September); nos. 37, 35, 20, 19 (1 January)
- [x] print: Memoires de Nevers (1665) t. 2 searched on 22 September, not printed there; Tomokiyo lists it undeciphered
- [x] key-rebuild: done from the ciphertext, see above
- [x] retry: solver rerun without values on the final transcription; remaining signs tried by hand against the sense

## Credits

Satoshi Tomokiyo (Cryptiana) listed the letter as undeciphered and described its signs. This project's session of
22 September 2026 located the pages, tested the Nevers keys and ruled out a plain reading of its transcription.
Its notes are kept in `notes_2026-09-22.md`; their conclusion that the runs cannot be broken without the key no longer
holds.
