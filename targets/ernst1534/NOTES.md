# Duke Ernst of Brunswick-Lüneburg to Landgrave Philip of Hesse, Celle, 24 April 1534, and an undated slip: words in cipher

Status: read since 30 December 2026: 48 of 48 cipher words with the notes of the time. By the image alone it is in part (42 of 48 cipher words, 0.875); 47 of 48 (0.979) when a doubtful sign is settled by the sentence. **Every cipher word was read at the time:** the solution is written above the signs, and the key sheet lies in the same file.

30 December 2026: state set to read by the rule of issue #4889 (words written over the cipher at the time, or given by a clear copy of the same message, count).

New are the key sheet in usable form, the transcription and the translation. The file is online; catalogue 1625 says that the key in Nr. 1491 is not.

## What it says

In the spring of 1534 Philip of Hesse was arming to win Württemberg back for Duke Ulrich. At the same time the Bishop of Münster was besieging the Anabaptists in his city. Ernst, a Lutheran prince like Philip, was watching the camp there.

**The letter of 24 April, in Ernst's own hand:**

- He asks how Philip's affairs stand, and what horsemen and foot soldiers he and Württemberg have.
- He sends him an experienced captain, Cordt Pennynck, and a nobleman, Christoffer Fuchs.
- He will send **money** at the time he wrote of before.
- **He asks Philip to have his chancellor given a copy of "my cipher"**, so that the chancellor can write him the news.
- He has heard that the Margrave has recalled horsemen who had wanted to serve Philip.

**The slip, undated, in a clerk's hand:**

- Ernst's spies before Münster report that *Schenck Jörg* has been in the camp with much money, and that the soldiers there are well paid.
- Philip will no doubt have been assured that these soldiers will not be used against him, but a good watch does no harm: *gelt vermag vil*, "money can do much".
- Ernst will keep an eye on Duke Heinrich of Brunswick.

On 13 May Philip's councillors at Kassel reported the same news to him, in another cipher: [`../kassel1534`](../kassel1534).

## The cipher

The key sheet is marked on the back, in a hand of the time, "Ziffern herzog Ernst zu Lunenburgk": Duke Ernst's cipher.

Each letter has one sign: figures (`11` b, `16` h, `19` s), letters with a bar (`y-` r, `V-` m) and simple marks (`X` e, `A` a). Strokes or dots part the signs. A few people and things have a sign of their own: three equal small letters, or `W` for the Bishop of Bremen and two joined rings for money.

| sign | meaning on the sheet |
|---|---|
| aaa, bbb, ccc | the Duke of Guelders; "h. E." of Brunswick; the Bishop of Münster |
| eee, fff, ooo | "h. h." of Brunswick; the regent in Brabant; the Margrave |
| qqq, rrr | horsemen; foot soldiers |

*hessen* is written in the cipher at the foot of the sheet, as an example. "h. E." is probably Ernst himself or Duke Erich; the sheet has only the initial. "h. h." is Duke Heinrich, as the note on the slip says.

## The count

| of 48 cipher words | | |
|---|---|---|
| every sign is settled on the image, and the key gives the word | **42** | **0.875** |
| a sign is doubtful, and only one of the possible shapes makes sense | 5 | |
| together | **47** | **0.979** |
| known only from the note of the time | 1 | |

- **The writing is unclear in six words.** They are kept in the reading and the translation, and marked: `[?word]` for a doubtful sign, `[word]` where the signs do not settle the word. `doubts.tsv` lists for each the shapes that the image allows and what each would give.
- The one word is the sign for Duke Heinrich on the slip. Its three small letters are filled with ink. The two readers who could see the note read *e*, the one who could not read *r* (soldiers).
- With the values shuffled 1000 times, no key gives more than 6 of the 42 words (`count.py`).

**Three copies.** Copies 1 and 2 were made with the notes in sight. For copy 3 each word was cut out, the note covered and the words put in random order; the reader saw neither the key nor any German text. All three are in `copies.tsv`; `decode.py` settles them by a fixed rule. Two words on which the copies agree were moved to doubtful after a check on the image (`judged.tsv`).

In l. 8 of the slip the sign is *knechte*, foot soldiers, while the note above it says "reuter". The reading follows the sign, and the sentence speaks of the soldiers just named.

## 30 Dec 2026: counted with the notes above the cipher

The rule given in PR #4889 (29 Dec 2026): a cipher word counts as read when a clear text of the time gives it, written over the cipher or in a clear copy of the same message. All six open words are on the slip, and each has a note above its own signs. The count by the key alone stays beside the new one.

| | cipher words | key alone | + notes above | read now |
|---|---|---|---|---|
| 24 April | 12 | 12 (1.000) | 0 | 12 |
| slip | 36 | 30 (0.833) | 6 | 36 |
| **all** | 48 | **42 (0.875)** | 6 | **48** |

How the six notes agree with the reading, and the running total:

| | words | total of 48 |
|---|---|---|
| same spelling | *bedancken, abspannen* | 44 (0.917) |
| doubled s, or b for p | *buchsenmeister* ("buchssenmeister"), *gepraucht* ("gebraucht") | 46 (0.958) |
| uf- for auf-, h for ch | *aufsechen* ("ufsehen") | 47 (0.979) |
| shortened | *h. h. von braunschweig* ("h. heinrich") | 48 (1.000) |

- 95 percent needs 46 words, so the first two rows only just reach it.
- The key alone settles the word *aufsechen* two lines further down, and the note there has "uf sehen": the same two differences.
- "h. heinrich" leaves out the house. The key sheet gives the sign *eee* to "h. h." of Brunswick. The reader who could not see the note read *rrr* (soldiers) here, so this word rests on the note.
- The notes are not always right: in l. 8 "reuter" stands above the settled sign for *knechte* (see above).
- The sense of the sentence adds nothing to this count, unlike the 47 above.
- `recount_2026-12-30.py` checks the six places against `doubts.tsv`, `copies.tsv` and `reading.md` and prints the counts. The key, the transcription and the reading are unchanged; the six words keep their marks. The notes are taken as the folder has them: no image was opened for the recount, and no person has checked them.
- The folder's `fraction_read` (0.875) stays the count by the key alone.

## Who wrote the slip?

It has no name, signature or date; it ends "Dat. ut in literis", dated as in the letter. It uses Ernst's key and addresses a "dear brother-in-law", as Ernst's letter does. That it comes from his chancery is likely, but not stated. The Kassel letter of 13 May 1534 has the same news, so the slip is probably from about that time. The archive's description puts Ernst's "scouts in the camp before Münster" under May to August, and the loan of two gunners under April.

## People

| in the letters | |
|---|---|
| schenck ierg | probably [Georg Schenck von Toutenburg](https://en.wikipedia.org/wiki/Georg_Schenck_van_Toutenburg), the Emperor's stadtholder in Friesland. The Kassel letter says that "the Burgundians" had him in the camp. The identification is ours |
| cordt pennynck | the archive's description calls him captain Kurt Penning |
| cristoffer vuecks | Christoph Fuchs in the archive's description |
| Johans feyll | Johann Feige, chancellor of Hesse. We go by the office: "your chancellor" |
| kunych cristyern | King Christian II |
| marckgraf | not named further |

## Source

Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv des Landgrafen Philipp) Nr. 1491: key sheet image 0003, the note on its back image 0004; letter images 0015 and 0016; slip image 0029, right half. The archive's viewer is at digitalisate-he.arcinsys.de/hstam/3/1491/. **Andrew Beling saved the 77 images by hand;** no program fetched them. No image is reproduced here. They are black and white, from a film. A statement of the licence for this file was not looked up.

The [archive's description](https://arcinsys.hessen.de/arcinsys/showArchivalDescriptionDetails.action?archivalDescriptionId=148810) (Arcinsys) names the key ("Chiffernschlüssel") and the agreement to exchange messages in cipher. It mentions no decipherment.

## Who read it before

- **The receiving side in 1534,** probably the Hessian chancery. Its notes are in `copies.tsv`, beside the signs.
- **In print:** nothing found in four web searches. Not seen: K.-H. Kirchhoff, "Die Belagerung und Eroberung Münsters 1534/35", *Westfälische Zeitschrift* 112 (1962), which could cite the file (the site with the article did not answer), and C. A. Cornelius's edition of reports on the Münster Anabaptists (1853).

## What was checked

- `count.py --check`, `decode.py --check` and `docs/_replay.py ernst1534 --check` pass.
- An AI agent that had built none of this compared the key sheet and every cipher word with the images, listed the doubtful signs, and checked the content. Its corrections are worked in.
- All 77 images were gone through twice for further cipher. The first pass, by an AI agent, missed image 22 and the key sheet, so every written page was looked at again, enlarged. No other cipher was found; a single word in cipher inside a clear page could still have been overlooked.
- No person has checked the transcription.

## Remaining gaps

- 6 words with a doubtful sign - blocker: needs-physical-access; ink-filled or crossed signs. The film shows no more at any enlargement; the leaf or a colour photograph could. The words are known from the notes of the time
- who wrote the slip, and its date - blocker: needs-physical-access; it is an enclosure, and the letter it went with is not marked

## Escalation

- [x] siblings: all 77 images of the file looked at; the cipher is on images 15, 16, 21, 22 and 29, the key on 3
- [x] clear-pages: no clear copy; the notes above the signs are used
- [x] known-keys: the key sheet in the file is the key
- [x] print: web search and the archive's description; see above
- [x] key-rebuild: the key is complete
- [x] retry: every doubtful word looked at again, enlarged

## Transcription doubts

All six are in `doubts.tsv`.

- 8 / 18 (image29.L9.1 *gepraucht*, L18.1 *abspannen*) - read: 8 (p); checked: image, decode, transcription; the stroke before the 8 is a separating mark or a 1
- N3 / E3 (image29.L9.3 *aufsechen*) - read: N3 (n); checked: image, decode, transcription; closed low on the right
- 16 / 19 (image29.L15.2 *buchsenmeister*) - read: 16 (h); checked: image, decode, transcription; a stroke of the note runs through it
- DX / X and N3 / E3 (image29.L16.2 *bedancken*) - read: X N3 (en); checked: image, decode, transcription; run together at the page edge
- eee / rrr (image29.L12.1, Duke Heinrich) - read: not settled; checked: image, decode, transcription; *rrr* would give "we will keep watch on the soldiers", which also makes sense. The note of the time has the duke

## Related

- [`../kassel1534`](../kassel1534): the other cipher of this file, in another key.
