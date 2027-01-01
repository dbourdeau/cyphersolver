# A letter from Turin, 3 October 1582 (BnF fr. 15566, f. 50)

Status: read in part, open avenues. 70 of 79 cipher words (88.6%) come out whole from the key.
Key state: recovered, but for one sign (used twice, in a surname) and one sign with two values.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Paris, Bibliothèque nationale de France, Français 15566, f. 50r ([Gallica, view 61](https://gallica.bnf.fr/ark:/12148/btv1b9063929g/f61.item), right-hand page). An original letter; 14 lines mix plain French and cipher, 385 signs of 30 kinds. Not in the catalogue. No image is copied here.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [French](reading.md) · [English](translation.md)

## What it says

Captain Alisandre Ca?eto has sent a man, Ian Anbrosio (Gian Ambrogio), with letters. He wants to speak to the writer and to the addressee "for our great advancement and that of your children". It is done in secret, and it touches something that is owed to the addressee. The addressee cannot come to negotiate. He is asked to write in cipher what he wants. The writer will then ask leave to go and speak to "the aforesaid".

The letter opens "Monsieur" and is signed "Vre serviteur"; the signature is not read. **Writer and addressee are not known.** The docket in which the contributor saw the name of Mandelot stands on the left-hand page of view 61. That page is f. 49v, the back of another letter, so it says nothing about this one. Ff. 50v and 51r (view 62) are blank.

## Key

- One sign for one letter. Two signs each for *a, e, i, t, u, c*; u = v, i = j.
- Six signs mean nothing. They stand mostly at the start or end of a run of cipher.
- S05 is *a*, and also *q* in *qu'il* (twice), *qui* and *que* (twice). The two look alike on the image, also under enlargement. *Auec* and *au* have the same sign before *u*, so the place does not decide it. These five words are holes in the count.
- S27 stands only in the surname, twice. Its value is open.

## How it was found

Andrew Sabo, with Claude, solved it from the signs with a model of sixteenth-century French, together with the plain words around each run. The letters for *q*, the nulls and one *t* were settled by hand from the joins with the plain text. Contributor's controls, not repeated: five shuffled texts give no word longer than five letters; five invented texts in the same system were solved at 99.5 to 100 percent.

## What was checked, and what the review changed

An AI agent, with the text in view, compared the 14 lines with the Gallica image. Seven places in the cipher change:

| line | first transcription | on the image | result |
|---|---|---|---|
| 2 | S21 | S30 (flat top, as in *brieue*) | ANTROSIO -> **ANBROSIO** |
| 4 | S10 | S06 (blotted) | POUI -> **POUR** |
| 4-5 | a dot; S20 | S01; S25 | AUANSANT -> **AUANSEMANT** |
| 10 | not transcribed | S07 before *ous* | OUS -> **UOUS** |
| 11 | S23 | S24 | *receu* no longer needs S23 = *c* |
| 13 | S05 | S04 | EAERA -> **ESERA** |
| 14 | S10 | S06, with S01 written above the line | PARLI -> **PARLER** |

Two more changes do not touch the text: S29 (line 2) is S04, and S31 (line 10) is S22, a null. In plain French the review reads *selui* (not "selon"), *et noblies seque* (not "est nob lies sequez") and *aiant* (not "avant").

With *receu* corrected, S23 is *g* everywhere: *ne coucier* is *negoucier* (négocier), "you cannot come to negotiate". So one of the contributor's two exceptions goes away.

- `docs/_validate.py` with the French model of 1600 ([pairs](validation.tsv)): -2.203 per letter; best key fitted to shuffled signs -3.023. Verdict: pass.
- No person has checked the signs or the reading.

## Prior work

**George Lasry solved this letter on 29 May 2022.** The key and the text of all 14 lines are on Satoshi Tomokiyo's page [Ciphers solved by George Lasry](https://cryptiana.web.fc2.com/code/GL.htm) ("A Letter in BnF fr.15566"), which calls the solution preliminary because the text is short. Andrew Sabo found the entry after working out the letter (issue #4397, 27 December 2026), from the signs and without having seen it. The review of 26 December had missed it.

The two solutions agree on nearly every sign, also on the ring with a stem as both *a* and *q*, and on the open sign of the surname. Lasry differs in these points (seen on his key image, 27 December 2026): the triangle S13 is the word *et*, S20 is a second sign for *a*, and S21 is *m* (here *t*, which gives *secretement*, *atent*, *item*). S13 = *et* fits several places where this folder has a null, for example *Anbrosio, et auec letres*, *negoucier, et escriués*. It has not been tried on the whole text.

The printed letters of Mandelot and Villeroy were not searched. Catalogue 11373 is another letter of the volume (f. 74, 5 May 1584).

## Verification, 29 December 2026
Brice Dudout, with a Claude agent, copied cipher lines 6 to 11 blind from the image and then applied `key.tsv` ([issue #4988](https://github.com/dbourdeau/cyphersolver/issues/4988)): 155 of 156 signs agree with `transcription.txt`, and 34 of 34 words with *q* as the second value of S05 (31 with *a* only). Lines 1 to 5 and 12 to 14 were not checked. The published work also used Claude models. No key value and no count changes.

## Transcription doubts

- *ESERA* (line 13) - read: S01 S04 S01 S06 S05; checked: image, decode; clear signs, not understood
- *PRENSE* (line 6) - read: as transcribed; checked: image, decode, blind copy (#4988); clear signs. Brice Dudout proposes another word division, *grant esprense* (*grant espérance*, "great hope of what is owed to you"); it changes no sign and fits the sentence, but the word stays a hole until a reader of sixteenth-century French agrees
- line 9, sign 35 (S18) - read: null; checked: image, decode, blind copy (#4988); its bar is at the top, while the other seven S18 have it at the foot. It may be a sign of its own, perhaps *h* (*chifre*); one occurrence, open
- line 11, sign 7 (S32) - read: null; checked: image, decode, blind copy (#4988); a blotted or cancelled sign rather than a sign of its own; open

## Remaining gaps

- *CA?ETO*, twice - blocker: workable (find the captain in letters from Turin and Lyon of 1582, or a second letter with this key)
- *q* written with the sign of *a*, five words - blocker: open-codes; two values of one sign, or two signs that look alike
- *PRENSE* and *ESERA* - blocker: workable (a French reader)
- the signature and the addressee - blocker: workable (compare hands in fr. 15565 and 15566)

## Open avenues

Lasry's S13 = *et* and S20 = *a*: try both on all lines. The surname sign: a list of captains in the service of Savoy or of Mandelot in 1582. The same hand elsewhere in fr. 15565-15566.

## Escalation

- [x] siblings: the leaves next to it opened (views 60-62): a letter from Grenoble before it, blank leaves after it; no second letter in this cipher. The rest of the volume was not searched for this hand
- [x] clear-pages: the plain French of the letter used; no decipherment on the leaf
- [x] known-keys: the contributor searched this project's issues for the names; the key of f. 74 (Aubeterre) was not compared
- [x] print: one web search in the review for the captain and Gian Ambrogio, nothing found; the printed letters of Mandelot and Villeroy were not opened
- [x] key-rebuild: every sign but one has a value
- [x] retry: signs compared again with the image, seven places corrected

## Provenance and licence

Transcription, key, reading and translation: Andrew Sabo with Claude, issue #4397, text CC BY 4.0, code MIT. Corrections of signs: review with Claude, for the maintainers.
