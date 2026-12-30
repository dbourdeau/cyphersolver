# Dukes Ernst and Franz of Brunswick-Lüneburg to Elector John Frederick of Saxony and Landgrave Philip of Hesse, Celle, 14 and 16 April 1539: words in cipher

Status: read since 30 December 2026: 140 of 140 cipher words with the notes of the time. By the image alone it is in part (128 of 140 cipher words, 0.914); 138 of 140 (0.986) when a doubtful figure is settled by the sentence. **All but one of the cipher words were read at the time:** the solution is written above the signs. The one without a note, *zuziehen* on image 14 right, has a note in three other places.

30 December 2026: state set to read by the rule of issue #4889 (words written over the cipher at the time, or given by a clear copy of the same message, count).

New are the key, the transcription of both letters in full, and the translation. No key sheet for this cipher is in the file.

## What it says

Background, not from the letters: the Emperor's side and the Protestants were negotiating at Frankfurt, and signed a [truce there on 19 April 1539](https://en.wikipedia.org/wiki/Treaty_of_Frankfurt_(1539)), three days after the second letter. Words in italics are in cipher.

**14 April, from Duke Ernst:**

- Two bands of soldiers have eaten his country bare. The day before, part of them moved off towards the land of Duke Erich. He would rather bear the damage than see unrest begin in the Empire over it.
- If it does not come to the *main war*, he thinks that the *soldiers* could be dealt with by the *men* of the country, with the *captains of horse of these lands* to *join* them.
- More than *a thousand soldiers* are gathered at *Bremen*.
- Wolter Meßmacher, their colonel, had to swear to name them a lord within ten days. The time runs out on Thursday.
- A knight sends word that Jorg von Ravensburg is the real colonel, Meßmacher only his lieutenant, and that he knows of *24,000 guilders* to *give* the *soldiers*. The *soldiers* commonly say that **the *Emperor* is *their lord***.
- One of the *Emperor's captains, Ebert von Weidebrug,* was met at Langwedel, chased from Verden by men of *Friedrich von Bülow*. He says that he *knows* all the *plans* of the *soldiers*, but that it is *not fitting* to *disclose* them yet. Ernst is having him sounded out.

A slip proposes *Brunswick* or another town as the place for the horsemen to gather. It asks whether they may also be used if another prince wants to strike the soldiers in his own land.

**16 April, from Dukes Ernst and Franz:**

- The withdrawal was a feint. The soldiers are back, have taken Walsrode, and spoil what they cannot carry off.
- The common report is that the *Emperor* is the *soldiers' lord*, and that they are only *waiting* for *the outcome at Frankfurt*.
- The *Bishop of Bremen* had one *band gathered* in his *land* through his *councillor Friedrich Bülow*, and let the other *join it*. The Protestant estates should demand damages from him, and turn to his *chapter, knighthood and estates*, who are *against him* in this.

A slip in clear adds that the soldiers' lord may be named "tomorrow, Thursday", and that it might be wise if the princes had stayed together a few days longer. Another reports that three more companies are to join the soldiers.

This is what the dukes wrote. Whether the Emperor was in fact behind the soldiers is not something that the letters can show.

## The cipher

Each letter is a number from 2 to 40, with dots between the figures and a gap between the words:

| 3 | 4 | 2 | 5 | 6 | 8 | 9 | 7 | 10 | 12 | 14 | 13 | 15 | 17 | 18 | 20 | 30 | 22 | 23 | 26 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | b | c | d | e | f | g | h | i | k | l | m | n | o | p | r | s | t | u, v | w | z |

The numbers mostly rise with the alphabet. The exceptions are 2 (c), 7 (h), 13 (m) and 30 (s). q, x and y do not occur.

Seven signs stand for whole words: *knechte* (soldiers, 13 times), *reutter* (horsemen), *keiser* (the Emperor), *christliche stende* (the Protestant estates), *tausent*, *zuziehen* (join, march to) and *bischof zu bremen*. They have no case endings. The reading prints one form for each.

## The count

| of 140 cipher words | 14 April | its slip | 16 April | all | |
|---|---|---|---|---|---|
| every sign is settled on the image, and the key gives the word | 58 | 20 | 50 | **128** | **0.914** |
| a figure is doubtful, and only one of the possible shapes makes sense | 5 | 1 | 4 | 10 | |
| together | 63 | 21 | 54 | **138** | **0.986** |
| known only from the note of the time | 1 | 0 | 1 | 2 | |
| all | 64 | 21 | 55 | 140 | |

- **The writing is unclear in eleven words**, one figure in each. They are kept in the reading and the translation, and marked: `[?word]` for a doubtful figure, `[word]` where the signs do not settle the word. `doubts.tsv` lists for each the shapes that the image allows and what each would give.
- The two words: in *vier* (four) the last figure was read as 29 by the reader who could not see the note; 29 has no letter. The sign for the *Bishop of Bremen* is plain but occurs once, and its meaning rests on the note, "der Bisch. zu Bremen".
- *zuziehen* has a note in three of its four places. The notes are cramped; the word is likely, and it fits all four sentences.
- With the values shuffled 1000 times, no key gives more than 19 of the 128 words, and 1.1 on average (`count.py`). The 19 come from two word signs that fall right by chance: *knechte* occurs 13 times, *keiser* and *christliche stende* 6 times each.

**The copies.** Two readers copied all 140 words. Both had the notes in sight; the second had not seen the first copy or the key. They agree on every figure. The only difference was one missing dot: 27 for 2.7 in *abschidt*, image 19 left, l. 11. The second reader called twelve figures doubtful. Each was then cut out alone and shown, among twelve clear ones, to a third reader who saw no note, no key and no German. That reader gave the twelve clear ones as we have them (`control_figures.tsv`), and one doubtful one, the 13 in *umb*. `decode.py` settles the rest by a fixed rule. The third reader saw only these 24 figures, not the whole text.

## 30 Dec 2026: counted with the notes above the cipher

The rule given in PR #4889 (29 Dec 2026): a cipher word counts as read when a clear text of the time gives it, written over the cipher or in a clear copy of the same message. All twelve open words have such a note above their own signs. The count by the key alone stays beside the new one.

| | cipher words | key alone | + notes above | read now |
|---|---|---|---|---|
| 14 April | 64 | 58 (0.906) | 6 | 64 |
| its slip | 21 | 20 (0.952) | 1 | 21 |
| 16 April | 55 | 50 (0.909) | 5 | 55 |
| **all** | 140 | **128 (0.914)** | 12 | **140** |

- **Same spelling as the reading (7):** *wol, vier, anschlege, ander, landt, inen, hern*. With these alone the count is 135 of 140 (0.964).
- **Another spelling (4):** *hilf* ("hilff"), *haubtman* ("hauptman"), *her* ("herr"), and *haptleuten* ("haupt- leuten"), where the writer left out a u.
- **Shortened (1):** *bischof zu bremen* ("der Bisch. zu Bremen").
- The sense of the sentence adds nothing to this count, unlike the 138 above.
- The key was itself built from these notes, so they are not a second, independent witness to it.
- `recount_2026-12-30.py` checks the list against `doubts.tsv`, `copies.tsv` and `reading.md` and prints the counts. The key, the transcription and the reading are unchanged; the twelve words keep their marks. The notes are taken as the two AI copies have them: no image was opened for the recount, and no person has checked them.
- The folder's `fraction_read` (0.914) stays the count by the key alone.

## How the key was found

By setting the figures against the notes above them.

**A test.** The number values were built again from the first letter and its slip alone, and the second letter read with them (`holdout.py`). All 21 values come out as in the key. Of the 45 number words of the second letter, 34 are exactly the clerk's note, and 10 differ only in spelling (*hilf* for "hilff", *abschidt* for "abschied"). In one the note itself is not clear (*man*, image 19 right, l. 6). This is a check of the finished table, not a test fixed in advance.

The key is not that of 1534 (Duke Ernst's earlier cipher, in Nr. 1491) and not the one he sent Philip in 1540: [`../ernst1540`](../ernst1540).

## Slips of the writer

*haptleuten* (image 15 left, l. 14) lacks a u, and *ritmeiter* (image 15 right, l. 2) an s. The reading keeps them. A struck figure stands inside *wisse* (image 16 right, l. 5) and another inside *beschlosten* (image 19 right, l. 6); they are left out.

## People and places

| in the letters | |
|---|---|
| hertzog Erich | Duke Erich I of Brunswick-Calenberg |
| bischof zu bremen | Christoph of Brunswick-Wolfenbüttel, Archbishop of Bremen; brother of Duke Heinrich |
| Graff zur Hoia | the Count of Hoya, vassal of the dukes |
| friderichen von bilow | Friedrich von Bülow, councillor of the archbishop by the letter. "beschlosten man" is probably *Schlossgesessener*, a vassal with a castle |
| Wolter Meßmacher or von Deventer; Jorg von Ravenßpurg; Berndt von Milow(?); Cordt Pfenning; ebert von weidebrug | not looked up |

## Source

Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv des Landgrafen Philipp) Nr. 1495, images 0013 to 0020. In order: 13 right, 14, 15 left, 16 right for 14 April, with the slip on 15 right in another hand; 18 right, 19, 20 left for 16 April, with a slip in clear on 20 right. A further slip in clear is on 21 right. It lies behind the one on 20 right and probably also belongs to 16 April; that is not marked. The address of 14 April is on 17 left, to Elector Hans Friedrich and Landgrave Philip, "Cito cito". No address leaf was found for 16 April; it uses the same form of address and refers to "our last letter". The dates are "montags" and "mitwoch post Quasi modo geniti" 1539.

The archive's viewer is at digitalisate-he.arcinsys.de/hstam/3/1495/. **Andrew Beling saved the images by hand;** no program fetched them. No image is reproduced here. They are black and white, from a film. A statement of the licence for this file was not looked up.

## Who read it before

- **The receiving side in 1539.** The notes are in `copies.tsv`, beside the figures.
- **In print:** nothing found in five web searches. Not seen: H.-J. Behr, "Garden und Vergardung", *Westfälische Zeitschrift*, which treats the bands near Bremen in 1539 and could cite the file; the *Politische Correspondenz der Stadt Straßburg*, vol. 2; and Küch's printed inventory of the archive.

## What was checked

- `count.py --check`, `decode.py --check` and `docs/_replay.py ernst1539 --check` pass.
- An AI agent that had built none of this compared all 140 cipher words (710 signs) and every line of the clear text with the images. It found no wrong figure and no missing cipher word. It corrected several statements in these notes, one word of the clear text and one note of the time, and asked for the slip on image 21. Its own test, the reverse of `holdout.py`, gave all 21 values from the second letter alone.
- No person has checked the transcription.

## Remaining gaps

- 11 words with one doubtful figure each - blocker: needs-physical-access; blotted figures, or figures crossed by the notes. The film shows no more at any enlargement; the leaf or a colour photograph could
- the sign for the *Bishop of Bremen* - blocker: too-short; it occurs once
- a few words of the ordinary writing, marked (?) - blocker: needs-physical-access; the strokes run together on the film
- two or three words struck out by the writer (image 14 left, l. 11 and 12) - blocker: illegible; inked over

## Escalation

- [x] siblings: all pages of Nr. 1495, 1454 and 1170 looked at; no other letter in this key
- [x] clear-pages: no clear copy; the notes above the figures are used
- [x] known-keys: compared with the keys of 1534 and 1540 in the same series
- [x] print: web search; see above
- [x] key-rebuild: done from the notes
- [x] retry: every doubtful figure looked at again, enlarged and alone

## Transcription doubts

All twelve places are in `doubts.tsv`; the twelfth is the sign for the Bishop of Bremen, which is plain but occurs once.

## Related

- [`../ernst1540`](../ernst1540): the cipher that Duke Ernst sent to Philip in October 1540, in the same file.
- Catalogue 563 and 1625 concern the same archive series. 563 names Nr. 1495 only as the place of a key.
