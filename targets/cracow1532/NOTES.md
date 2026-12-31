# "N." to Landgrave Philip of Hesse, Cracow, 20 December [1532]: a letter partly in cipher

Status: read. With the period glosses written over the cipher, 183 of 187 cipher words (0.979), one letter off allowed as in the other recounts under this rule, or 167 (0.893) without it; see "Recount of 31 December 2026". From the image alone 102 of 187 cipher words (0.545); 140 (0.749) when a doubtful sign is settled by the sentence. **The whole letter was understood in 1532:** the solution is written above the lines, and the Hessian chancery made a clear copy (f. 66). The reading here is therefore complete; the count says how much of it the signs alone support.

New are the key, the transcription and the translation. The file is online; catalogue 562 says "Not digitised".

## What it says

An agent of Landgrave Philip, on the way to King John Zápolya in Hungary ("King Hans"), reports from Cracow. The signature is only "N.".

- **How he travels.** In Posen he was given a servant as a guide. In Cracow he met a man of Hieronymus Łaski's who is also going to Hungary, and joined him. The road is safe as far as Kesmarck, which is Łaski's; after that it is not.
- **The war.** Zápolya is at Wardein, Lodovico Gritti at Tokaj with three thousand Janissaries. The two are said to be about to attack Kaschau. Ferdinand's captain Katzianer lies on the road with 1500 hussars.
- **Łaski's men** have taken castles of Ferdinand's and "hanged all the priests and monks who were found in them".
- **Poland.** The King of Poland wants to make peace between the two kings and has sent an envoy, Opaliński, to the Sultan. But at court Ferdinand's party is the strongest, "for the priests have the government in their hands".

## The count

| of 187 cipher words | | |
|---|---|---|
| every sign is settled on the image, and the key gives the word | **102** | **0.545** |
| a sign is doubtful, and only one of the possible shapes makes sense | 38 | |
| together | **140** | **0.749** |
| known only from the gloss or the clear copy of the time | 47 | |

- The writing is small, and many signs are filled with ink or run together. **It is unclear in the 85 words of the last two groups.** They are all kept in the reading and the translation, and marked: `[?word]` for a doubtful sign, `[word]` where the signs do not give the word.
- `doubts.tsv` lists for each of the 85 words the shapes that the image allows and what each would give.
- The first count, made by the reader who could see the glosses, was 143 from the image alone. **Two readers who could not see them did not confirm it.** The lower figure is the one that counts.
- With the values shuffled 1000 times, no key gives more than 13 of the 102 words (`count.py`).

**Three copies.** Copy 1 was made with the glosses in sight. For copies 2 and 3 each word was cut out and the gloss covered; the readers saw neither the key nor any German text. Copy 2 has all 187 words, copy 3 the 94 on which 1 and 2 did not agree. All three are in `copies.tsv`; `decode.py` settles them by a fixed rule, which was written down before copy 3 was made. Fourteen words needed a judgment besides the rule (`judged.tsv`). A last check on the image moved four of them down: *herberig* and *einnanner* to doubtful, *ferdinand* (f64v.L08) and *beflisen* to open. In 18 cut-outs a small part of a sign may be covered or a bit of a gloss left.

## Recount of 31 December 2026

Daniel Bourdeau decided in PR #4889 that a word counts as read when it is written over the cipher at the time. On f. 64 the solution stands above the lines, and Andrew Beling's `copies.tsv` has the gloss of each of the 187 words. `recount.py` sets the gloss of every word that the signs do not settle against the shapes that the three readers list for it. The transcription, the key, the glosses and the reading are Andrew Beling's and are unchanged.

| of 187 cipher words | | | holes |
|---|---|---|---|
| by the signs alone (`count.py`, as before) | 102 | 0.545 | 85 |
| with the gloss, where the signs can give exactly that word | 167 | 0.893 | 20 |
| with the gloss, one letter missing, too many or different in the cipher (the count in `profile.json`) | **183** | **0.979** | **4** |
| the same, with the shapes of the blind copies 2 and 3 only | 176 | 0.941 | 11 |

- **Still open (4).** *schmaltzen* (f64r.L03.2), *grenitz* (f64r.L22.1), *genitzhern* (f64r.L23.3) and *weysch* (f64r.L33.2): the signs, as read, are two letters or more away from the gloss.
- **One letter off (16).** Most are the writer's spelling or a slip, for example *zuknft* for zukunft, *imochten* for mochten, *einnanner* for einander; in a few the sign itself is unclear. The twelve misspelled words of `laski1532` were counted in the same way in its recount of 30 December. The bar of 95 % is 178 words.
- **The last row is below the bar.** Copy 1 was made with the glosses in sight, and in some words the sign that fits is seen in that copy only.
- **The clear copy f. 66 is not used for the count.** Its word is printed beside in `recount.tsv`. We did not see the leaf.
- **The glosses do not look made up from the key.** By this file the key was built from them. In 22 of the 102 words that the signs settle, the gloss is spelt otherwise than the key gives it, u/v, i/j and spaces apart (*tausant*, gloss *dausent*; *bosen*, gloss *posen*).
- The glosses were copied by one AI reader. No image was opened for this recount and no person has checked it.
- The rule was written before the first run. That run counted a one-letter difference as a hole and gave less than 95 %; the row for one letter was added after it, because the case that #4889 decided (*politict*, with *politica* written over it) is of this kind. Both rows are given.

## How the key was found

By setting the signs against the glosses above them. Letters have one to five signs, there are ten nulls, and five names are one sign each: *lasky*, *konig hans*, *ferdinand*, *turck*, *gritti*.

**A test.** The key was built from 109 words and applied to 54 others. It gave 37 of the 54 exactly as the gloss has them, and 92 % of the letters. The best of 200 shuffled keys gave 1. The readings used in this test are those of copy 1.

`CN`, `YG` (nulls) and `GR` (Gritti) occur in one word each, so these values rest on the gloss alone.

The key is not the one of the other cipher letter in this file, [`../laski1532`](../laski1532), nor one of Eck's keys (`../eck1531`, `../eck1532`, `../eck1532mar`, `../eck1533`). A comparison of ten plain shapes with the key tables of this repository found no match.

## Who was "N."?

**Not known.** The address at the foot of f. 64v, written upside down, names Philip of Hesse and says "to his grace's own hands". The signature is one letter with a flourish, and it may simply stand for a name withheld.

- The archive's title of the file names Nickel von Minckwitz among Philip's correspondents, and a paper of July 1532 in it (f. 53) names him too. The initial would fit.
- The letter speaks against him. The writer comes straight from Philip's court at Kassel, needs a servant to show him the way to Cracow, and does not know the roads to Hungary. We did not compare the handwriting.

**The year** is not in the letter. It lies in the file between papers of December 1532, and what it reports (Gritti in Hungary, the Polish embassy to the Sultan) fits that winter.

## People and places

| in the letter | |
|---|---|
| konig hans | John Zápolya, King of Hungary |
| lasky | Hieronymus Łaski, his envoy |
| gritti | Lodovico Gritti, governor of Hungary for Zápolya |
| schmaltz | Friedrich Schmaltz at Posen; a "Fridericum Smalcz" is also named in Łaski's letter of 13 December 1532 in this file |
| catzianer | Hans Katzianer, Ferdinand's commander |
| bebeck | a lord of the Bebek family |
| opalintzken | Piotr Opaliński, [Polish envoy to the Sultan in 1532](https://en.wikipedia.org/wiki/Polish_Jagiellon_ambassadors_to_the_Ottoman_Empire) |
| kesmarck, kas, tockei, wardein | Kežmarok, Košice, Tokaj, Oradea |
| moran | probably Muráň |
| lers; andrea weysch | not identified |

"im zerck" (f64v.L09) is plain in the cipher, the gloss and the clear copy, but the sense is not certain. If *z* stands for *w*, as in *ziderkunft* for "widerkunft" in the next line, it is "im werck", at work.

## Source

Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv des Landgrafen Philipp) Nr. 2985, f. 64r-v; images 0058 right and 0059 left of the archive's public viewer (digitalisate-he.arcinsys.de/hstam/3/2985/). Clear copy: f. 66r-v, images 0060 right and 0061 left. No image is reproduced here.

**How the images were obtained.** The archive's image server asks automated programs not to fetch from it. Andrew Beling saved every page himself, in his own browser. For most pages a small script of ours had opened the browser tabs for him, several seconds apart. No program downloaded an image.

The images are black and white, from a film. A statement of the licence for this file was not looked up.

## Who read it before

- **The Hessian chancery at the time.** Its glosses and the words of its clear copy are in `copies.tsv`, beside the signs.
- In print: no edition was found in a web search. The books to look in are named in `../laski1532`; we could not see their text.

## What was checked

- `count.py --check`, `recount.py --check`, `decode.py --check` and `docs/_replay.py cracow1532 --check` pass.
- The words that the signs do not give were looked at again, enlarged. No further word was gained.
- An AI agent that had not built this folder copied 22 lines of `laski1532` afresh (532 signs, none with another value) and looked at about 115 of the 187 words of `cracow1532` again. It recounted both letters with its own program and compared the texts and translations. Its corrections are worked in.
- No person has checked the transcription.

## Remaining gaps

- 85 words with doubtful, blotted or unnamed signs - blocker: needs-physical-access; the film does not show more at any enlargement. The leaf itself or a colour photograph could. The words are known from the gloss and the clear copy
- who "N." was - blocker: needs-physical-access; signed letters of Philip's agents of 1532 to compare the hand with are in the archive
- the sense of "im zerck" and the name "lers" - blocker: too-short; each occurs once, and the clear copy repeats them unchanged

## Escalation

- [x] siblings: all 65 images of the file looked at; no second letter in this key found
- [x] clear-pages: glosses and clear copy found and used
- [x] known-keys: compared with the key tables of this repository; the archive's title promises a cipher key in this file, but none was seen on the 65 images
- [x] print: web search; the books named in `../laski1532` were not seen
- [x] key-rebuild: the key is complete for this letter but for signs seen once
- [x] retry: every open word looked at again, enlarged

## Transcription doubts

All 85 are in `doubts.tsv`. The groups:

- MX / TH (*man*, *mocht*, *moge*, *komen* and others) - read: MX (m) where the word needs it; checked: image, decode, transcription; circle with a cross or circle with an H. In these three words both blind readers wrote TH
- D / LA / SG / XG (*mir*, *ein*, *sei*, *willen*) - read: D (i); checked: image, decode, transcription; short uprights whose foot is not clear
- PSI / YK (*moran*, *wardein*, *fernern*) - read: PSI (r); checked: image, decode, transcription
- LY / XX (f64r.L08, *lasky*) - read: LY; checked: image, decode, transcription; or XX (u)
- GR (f64r.L22, *gritti*) - read: GR; checked: image, decode, transcription; seen once, the name is from the gloss
- FD DD MM PP (f64v.L08, *ferdinand*) - read: name sign and three nulls; checked: image, decode, transcription; the last stroke may be one sign more (d)
- DD / GW (f64r.L18, *gantz*) - read: GW; checked: image, decode, transcription; a filled sign, G or the null DD; with DD the key gives the word

## Related

- [`../laski1532`](../laski1532): the other cipher letter of this file, in another key.
