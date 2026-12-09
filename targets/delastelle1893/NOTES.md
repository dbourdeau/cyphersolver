# delastelle1893: Delastelle's final challenge in *Cryptographie nouvelle* (1893), a trifid with two key rounds, read from its own crib

Status: read, written up 9 Dec 2026 (docs/delastelle1893.html): key recovered from the adjacent plaintext of sentence 1 (re-enciphers its 111 signs exactly); sentence 2 read, 18 of 18 cipher words.

**AI reading.** AI agents (Claude Opus 5.5, run by Brice Dudout) transcribed the page images, recovered the key and
read the text. No person has read the page images or checked the transcription against them. On 9 Dec 2026 a second
AI agent (Claude Opus 5.5, write-up sweep) compared all eight cipher lines with the crops in `images/` sign by sign,
found no difference, decoded both sentences again with its own trifid routine from `key.tsv`, and recorded the
`reading_review`.

## Documents

- Félix-Marie Delastelle, *Cryptographie nouvelle, assurant l'inviolabilité absolue des correspondances chiffrées*
  (Paris, P. Dubreuil, 1893), pp. 54-57: « Exercices » and the final challenge (p. 56, end on p. 57).
- Copy used: Bibliothèque Sainte-Geneviève, digitized on archive.org as `BR43743` (duplicate `BSGBR43743bis`),
  Public Domain Mark 1.0. Page 56 = `BSG_BR43743_080.jpg`, p. 57 = `_081.jpg` (printed page = image number - 24).
  The largest image on archive.org is 1200 px high (150 ppi). Four crops of p. 56 are in `images/` (the two sentences, the printed translation of sentence 1 and exercise 8).
- First publication: Delastelle serialized « Cryptographie nouvelle » in *Les Tablettes du chercheur* (P. Dubreuil),
  1892 p. 308-310 and 1893 p. 24, 37, 54, 69, 81, 130, 140, 147 (Géraud-Steward & Naccache, below). The 1893 volume
  (Gallica ark:/12148/bpt6k5816309t) carries the exercises and the final challenge. The brochure was built from these
  articles.

The challenge is set « aux cryptologues qui croient qu'il est toujours possible d'achever la traduction d'un
cryptogramme à demi-déchiffré ». Two sentences are enciphered « exactement » the same way. Sentence 1 is given in clear;
sentence 2 is to be read. Delastelle says only that one 3-digit alphabet and two key rounds were used: neither the
alphabet nor the groupings are given. He adds that a 31-sign block (« + que + l + ingéniosité + humaine + ne + p ») is
repeated in sentence 1 and leaves no trace in the cipher.

## Historical context

Félix-Marie Delastelle (Saint-Malo 1840 - Saint-Ideuc 1902; these facts after Géraud-Steward & Naccache) was an official of the French tobacco administration and
an amateur of mathematical and puzzle journals. He is known for the « bifide » and « trifide » ciphers. The trifid is
usually dated to his posthumous *Traité élémentaire de cryptographie* (Gauthier-Villars, 1902). This brochure of
1893 already sets it out with a 27-sign alphabet of three digits (1-3), with `+` as the word separator. It also gives
the two-digit version (the bifid).

On p. 54 Delastelle adds an eighth condition to Kerckhoffs' seven: comparing a cryptogram with its translation must
never reveal the key, nor let one read the untranslated part of a dispatch. He says two key rounds achieve this
« facilement et sûrement ». The challenge puts that claim to the test. Sentence 1 paraphrases Poe's *The Gold-Bug*
(1843), where Legrand doubts that human ingenuity can make a cipher that human ingenuity cannot solve. Sentence 2
answers it.

## The system (pp. 19-41; `frozen/METHODE.md`)

- Alphabet: 27 signs (`+ A ... Z W`), each with three digits from 1-3. The book gives a fixed alphabet (p. 28) and
  « decimated » alphabets (p. 37-40). For these, the signs are dealt round a circle and every D-th one is taken out;
  they receive 111, 112, 113, 121 ... in turn.
- One round, grouping G (a cycle of block sizes such as 5, 4, 7): in each block of m signs, the three digits of each
  sign are written in a column. The three rows are then read one after the other, cut into threes, and each three is
  replaced by its sign. The last block may be short.
- Two key rounds: the output is enciphered again with a second grouping. The book: « Les groupements indiqués se
  rapportant à l'écriture, il convient d'en intervertir l'ordre pour la lecture ».
- Punctuation in the plaintext: `+` word space, `++` comma, `+++` full stop (p. 29, note).

## The key (`key.tsv`) and how it was obtained

- Round 1: blocks of 5 and 4, alternating. Round 2: blocks of 7.
- Alphabet (digits up to renaming): + 211, A 322, B 312, C 212, D 311, E 112, F 131, G 333, H 313, I 331, J 213,
  K 233, L 231, M 321, N 122, O 222, P 232, Q 123, R 323, S 221, T 121, U 111, V 223, X 132, Y 332, Z 133, W 113.
  In the order 111 ... 333 the signs run `UEWTNQFXZ+CJSOVLPKDBHMARIYG`. This is not one of the book's decimated
  alphabets: no base and start gives it, under any renaming of the digits.

Steps (pre-registered, `tests/PREREGISTRATION.md`):
1. Method checked on the book's exercises 1, 2, 6 and 7, which decode with their printed keys (`exercises.md`).
2. Exhaustive search over the p. 28 alphabet and all decimated alphabets × uniform, alternating and 3-cycle groupings,
   meeting in the middle on sentence 1. No key was found. The one-stream variant (S1+S2 as 215 signs) found none either.
3. Alphabet-free attack. A trifid round only moves digits, so two rounds are a fixed permutation of the digit stream,
   whatever the alphabet. For a pair of groupings, the crib says that each cipher digit equals one plaintext digit:
   an equality between two unknowns (sign, position). Union-find merges them, and a pair is impossible when two signs
   are forced onto the same code. Over all uniform pairs and alternating pairs up to 20 (241,081
   combinations), exactly one pair has no collision: (5, 4) then 7. Its 81 unknowns fall into three classes, so the
   alphabet is wholly fixed. It re-enciphers sentence 1 exactly, 111 of 111 signs. Departure from the freeze: the frozen
   plan (`frozen/PREREG.md`) allowed this fall-back with uniform groupings only; it was extended to alternating groupings
   after the freeze, still on sentence 1 alone and before sentence 2 was touched (`tests/PREREGISTRATION.md`). The key
   found is an alternating one.
4. Sentence 2 decoded once with that key, by a script that checks the freeze hashes first.

Run from the repository root:
`python targets/delastelle1893/scripts/delastelle.py freeze | exercises | recover | decode` (`recover` takes a few
minutes).

## Reading (`reading.md`, `translation.md`, line by line in `decryption.txt`)

> La cryptographie nouvelle me semble donner un démenti à cette assertion de l'auteur du *Scarabée d'or*.
>
> The new cryptography seems to me to give the lie to this assertion by the author of *The Gold-Bug*.

18 cipher words, all certain, no holes: read share 1.00, so the 95% bar is met outright. The text, 104 signs, is under
the 300 characters the pre-registration set as the minimum for a statistical language test, so the check that matters
is the exact re-encipherment of the 111 signs of sentence 1.

So the challenge falls to the very attack Delastelle said two key rounds prevent: a known plaintext. The weakness is
that both rounds use the same alphabet, so they only permute digits.

## Transcription doubts

- none: both sentences were read by an AI agent on crops of p. 56 enlarged 2.6× (`images/`). The print is clean and
  no sign was flagged. The decode is a check: one wrong sign in sentence 1 would have broken the exact constraint
  solution, and one in sentence 2 would show as a garbled block of up to 7 signs. Checked: image, decode. Not checked
  by a person. Second check, 9 Dec 2026: the eight cipher lines (111 + 104 signs) compared with `images/p56_sentence1.jpg`
  and `p56_sentence2.jpg` by a second AI agent, no difference; an independent decoder written for the check gives the
  same two sentences and re-enciphers sentence 1 exactly.

## Prior work (searched 28-29 Nov 2026)

- This repository: no target, catalogue or lead entry, and no pull request mentioning Delastelle.
- DECODE basic search on 9 Dec 2026 (de-crypt.org RecordsList, searchtype =) for Delastelle, trifid, trifide, "Cryptographie nouvelle" and "Traité élémentaire": no record (control: Charost returns R2734).
- Web: no published solution of the challenge was found. R. Géraud-Steward and D. Naccache, « On the tracks of
  Félix-Marie Delastelle » (University of Tartu repository), give his life and his articles but do not discuss the
  exercises.
- *Les Tablettes du chercheur*, checked in Gallica's full-text OCR on 29 Nov 2026:
  - 1893 volume (ark:/12148/bpt6k5816309t): the serialized text, with the exercises and the final challenge. Only the
    translation of sentence 1 is given. There is no hit for scarab, Poe, assertion or « semble donner ».
  - 1894 volume (ark:/12148/bpt6k5409250b): « scarabée » occurs only in a word puzzle.
  - So no solution of sentence 2 is printed in 1893-1894. This rests on OCR only, and 1895-1896 are not checked.
- *Les Tablettes du chercheur* 1893, page images seen on 29 Nov 2026. Gallica's text and manifest pages answered
  403 (Cloudflare) to a script, so we stopped there. The images came through the BnF IIIF API (openapi.bnf.fr):
  pp. 81, 116, 130-135, 140, 147.
  - The serial differs from the brochure: other examples, and alphabets « conjugués ». It ends on p. 135 « en guise
    d'adieu ».
  - We did not find the exercise pages or any solution in these pages.
  - **Delastelle's own method.** On pp. 132-134 (« Problèmes néo-cryptographiques ») he shows how to find a key that
    turns a given word into another by « égalant les composantes des lettres ». He treats two key rounds too, and
    names the incompatibility when two letters are forced onto the same components. That is the principle of our
    constraint attack (step 3 above); he did not apply it to his own challenge. Credit for the idea is his.

## Other exercises (`exercises.md`)

All eight « Traduire, sachant que… » exercises now read with Delastelle's printed keys. Exercise 8 needs one printed
sign removed (declared emendation).

## Credits

Brice Dudout, with AI agents (Claude Opus 5.5, Anthropic): transcription, key recovery, reading. Images:
Bibliothèque Sainte-Geneviève via the Internet Archive (public domain). Context: Géraud-Steward & Naccache.

## Remaining gaps

- No person has checked the transcription of the two sentences against the page image (`images/p56_sentence*.jpg`).
- *Les Tablettes du chercheur* 1895-1896 have not been searched for a reader's solution. 1893-1894 were checked by OCR
  only.
- Exercise 8 reads only after removing one printed sign (`exercises.md`); this emendation is ours.
- *Les Tablettes du chercheur* 1893: the pages carrying the exercises were not found among the pages we could open
  (see Prior work), so we cannot say whether the Tablettes printed solutions to them.
