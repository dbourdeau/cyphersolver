# Charles Colbert to his brother, Ensisheim, 24 June 1659: the towns of Alsace fear their governor (BnF, Mélanges de Colbert 101, ff. 491r-492v)

Status: read by the rule for short texts, 23 of the 25 cipher words (92.0%), two holes; both have a blocker outside our reach. The French runs on without a break.
Key state: S. Tomokiyo's published key ("Colbert-Croissy Cipher (1659)", Cryptiana), with two values proved by a decipherment of 1659 in the same volume.

**What was there before us, and what is new.** Tomokiyo found this letter, rebuilt and published the key that opens it, and printed its first words ("M. le Cardinal n'a point le gouvernement de l'Alsace..."). New from us: the full text of the cipher passage, the English, the count, and two values (18 = *et*, and the sign for Philippsburg) proved from f. 440r.

## The passage

> [What makes this business harder still is that] the Cardinal does not have the government of Alsace and Philippsburg, for these towns [will fear] the violence of the Count of Harcourt, [whereas if they were assured of having] the Cardinal as governor, [the hope that they, and chiefly the magistrates, would have] of receiving graces and favours from him [would surely make my strongest argument for persuading them].

Here, and only here, the words in brackets are the clear ones. The whole first article is in `reading.md` and `translation.md`. "Governor" and "receiving" are the two holes.

## How the cipher works
Seven lines of one letter are in cipher, mixed with clear words.
- **Letters** are mostly drawn signs: a barred *o* is *u*, a slashed *o* is *s*, a *c* under a bar is *n*.
- **Syllables** are two-digit numbers in alphabetical order: 58 to 62 are *la, le, li, lo, lu*; 88 to 92 are *ra, re, ri, ro, ru*.
- **Three-digit numbers** all carry a bar and go on from there: 103 to 106 are *va, ve, vi, vo*.
- **A bar over a two-digit number makes it a name:** 30 with a bar is the Cardinal, 50 with a bar the Count of Harcourt.
- **Four signs mean nothing** and stand mostly before names: 113, 114, a crossed loop and a capital R.

The end of line 2 and the start of line 3 (`_` = bar; sign names as in `key.tsv`):

| cipher | 23 | SO | 105_ | LN | 59 | SO | *craindront* | 114_ | 59 | SO | 105_ | 7O | 59 | NB | 23 | SO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| key | ce | s | vi | l | le | s | (clear) | null | le | s | vi | o | le | n | ce | s |

"Ces villes craindront les violences": these towns will fear the violence.

## What was happening
- **The towns.** By the peace of 1648 the King of France held the Austrian rights over ten imperial towns in Alsace, among them Colmar and Sélestat. The towns clung to their freedom under the Empire (Bardot, throughout). Charles Colbert, later marquis de Croissy, was the King's intendant there and president of the sovereign council. This letter is about how to bring the towns under the King's sovereignty.
- **The governor.** The Count of Harcourt had been named the King's lieutenant general in Alsace and *grand bailli* of Haguenau on 20 April 1649 (Bardot, p. 80). In April 1659 Charles Colbert wrote, in the same cipher, about arresting him if he came by. M. de St Geniez, whom he had consulted, wanted an order from the King, since this was a man of high birth "dans une province dont il est gouverneur" (f. 440r). A week later he writes "nous avons deschiffré ensemble la lettre du Roy touchant M. le comte d'Harcourt", and tells how they are watching for him (f. 449v). Both passages are read from the decipherments of the time.
- **What the cipher adds.** The clear text gives two obstacles: the townsmen are "infatuated with this name of liberty", and they speak another language than those who would govern them. The third is in cipher: they fear Harcourt, and would come over more easily if Cardinal Mazarin were governor in his place.
- **The answer.** J.-B. Colbert drafted it in the margin on 11 July: the matter is of very great consequence for the King's service, every expedient must be thought over, and the greater the difficulties, the more honour in success. He says nothing there about the cipher passage.
- **Six months later.** In December 1659 Harcourt resigned both offices in favour of Mazarin (Bardot, p. 115). On 16 December the intendant wrote a memoir on the difficulties the ten towns might make about receiving Mazarin (Bardot, p. 31 note, from BnF, Baluze 178). We have not seen the memoir. That the advice in this letter helped to bring the change about is possible, but nothing we have seen says so.

**A check from outside the letter.** Bardot (p. 25, note, from Legrelle) prints a passage of 1659 by the same intendant: the townsmen are "tellement infatués du nom de liberté" that they will always prefer it to the hope of all the "graces, faveurs, charges et bienfaits" a powerful monarch can give. The first phrase stands in the clear text of our letter, and the second is close to the "graces et faveurs" of the cipher.

The rest of the letter is in clear and holds no cipher (ff. 491v-492v looked at). Article by article: (2) a fault in the memoir on the Val de Lièpvre; (3) the letters patent of the gift of Belfort, Delle, Thann and Altkirch to Mazarin; (4) the cost of setting up the sovereign council; (5) a colleague who wants to retire to Toul; (6) pay for the garrison of Philippsburg; (7) young Mancini, willing but lazy; (8) the Val de Villé; (9) the accounts of the regiment of Alsace; (10) a summons from the King that has alarmed the family of the man who is leading that regiment to its meeting place. These articles are not transcribed here.

## Count
`count_words.py`, output in `COUNTS.json`:

| | words of 25 |
|---|---|
| by Tomokiyo's table alone | 20 |
| with 18 = *et* (two places) and the sign for Philippsburg (one place), proved on f. 440r | **23 (92.0%)** |
| holes | 2 |

The rule: every sign of the word has a value from the table or from the office of 1659, and the values joined spell the word, letter for letter (*u/v* and *i/j* alike). A word that fails on spelling is a hole, even when every sign has its value and the sense is plain. Four of the 20 words use 23 = *ce*, which Tomokiyo prints in brackets, as following from the order of the table; f. 440r proves it ("naissance", "province"). Under 95% a text counts as read only by the repository's rule for short texts: fewer than 40 cipher words and at most two holes (README, Conventions, 19 Nov 2026). This passage has 25 words and two holes.

`docs/_replay.py` gives a higher figure because it counts letters within a run and splits the names into words; the figure to quote is 23 of 25.

**Statistical test** (`docs/_validate.py`, `validation.tsv`): pass. The key scores -1.913 a letter; 200 random keys average -3.076, and the best key fitted to shuffled signs reaches -2.114. With 75 signs of 36 kinds this is a small sample; the stronger evidence is the key, which f. 440r confirms.

## Who read it before
- **J.-B. Colbert, 1659.** He held the key and answered the letter. No decipherment stands on it. The office wrote decipherments over the cipher of sister letters: f. 440r (21 April) and f. 449v (28 April).
- **S. Tomokiyo** (https://cryptiana.web.fc2.com/code/louisxiv0.htm): the find, the key and the first words. The page puts the letter in April 1659; its heading reads 24 June.
- **G. Livet**, *L'Intendance d'Alsace sous Louis XIV* (1956), p. 196 n. 3, cites the letter by date and leaf among those on the Mancini affair, and does not quote the cipher passage there.
- **Not found** in the books searched, by runs of four words in machine-read text: Livet; Van Huffel (1840); *Lettres de Mazarin* IX; Reuss, *L'Alsace au XVIIe siècle* I (1897); Clément, *Lettres de Colbert* I (1861), which prints J.-B. Colbert's side of the exchange; Bardot. Legrelle, whom Bardot quotes, was not seen. Other books may have the passage.

## Transcription doubts
Three AI readers copied the seven lines: A, who knew the key; B, blind; and C, blind to the key and the reading, as part of an outside check. All three agree on all 75 signs, once their names for the signs are matched (`readers/`).
- Bars. 104, 105, 106, 113 and 114 carry a bar on the leaf in every place. Copy A left them out; `transcription.txt` has them, checked on the image.
- `7O`, line 3 - read: *violences*; checked: image, independent transcription. A 7 with a light level stroke across its stem, the same sign as on f. 440r. Settled before decoding.
- `30_`, line 1 - read: *M. le Cardinal*; checked: image, independent transcription. The 3 is written over something; the same number stands clean in line 4.
- `104_`, end of line 4 - read: *gouve[r]neur*; checked: image, independent transcription. It is the last sign before the dark, worn edge. Small dark marks stand beyond and below it. They do not have the form of the *r* used elsewhere on the page, and all three readers left them out. The image does not decide.
- `89`, end of *recevoire*, line 6 - read: *[recevoir]*; checked: image, independent transcription. The sign is clear: 89 = *re*.

## Remaining gaps
- *gouverneur* (line 4): the signs give *gouveneur* - blocker: needs-physical-access; the original leaf, or a colour photograph of its worn edge, would show whether an *r* stood after 104. Only a black-and-white film is online.
- *recevoir* (line 6): the signs give *recevoire*. All five signs are clear and have printed values; it is the writer's own spelling or slip - blocker: needs-physical-access; only a draft or second copy of the letter could settle it, and we know of none.

## Escalation
- [x] siblings: ff. 440r and 449v, with the decipherment of 1659 between the lines, used to prove values.
- [x] clear-pages: ff. 491v-492v looked at; no decipherment there. The answer is in the margin of f. 491r.
- [x] print: the books listed above.
- [x] known-keys: Tomokiyo's table, two values added.
- [x] key-rebuild: not needed.
- [x] retry: the two holes looked at again on enlarged images (22 December 2026).
- [x] check: an AI agent that did not build the folder copied the lines blind, retyped the key from Tomokiyo's table and recounted (22 December 2026): same signs, same count. Its remarks on the notes were applied.

## Tools and models
AI agents under Andrew Beling's direction (Claude Opus 5.6) transcribed, read, counted and wrote. No person has checked the image, the reading or the translation. Scripts: `count_words.py`, `decrypt.py`, `replay.py`, `make_validation.py`.

## Sources
- BnF, Mélanges de Colbert 101: Gallica ark:/12148/btv1b10035513z, views 508, 509 and 511 (view 510 repeats 509); f. 440r is on view 456.
- G. Bardot, *La question des dix villes impériales d'Alsace* (1899): https://archive.org/details/laquestiondesdi01bardgoog. Machine-read text; page numbers from its running heads.

## Provenance and licence
Images: Bibliothèque nationale de France, Gallica; not included here. Key: S. Tomokiyo, Cryptiana. Reading, translation, two added values and notes: Andrew Beling (ajbeling), with AI agents.
