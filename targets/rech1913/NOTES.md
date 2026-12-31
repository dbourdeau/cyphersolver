# rech1913: six cipher postcards to the musician Hermann Rech, 1913-1916 (catalogue 11875)

Status: read in part, open avenues. Key recovered from the ciphertext alone. 405 of 423 cipher words sure (95.7%) since 27 Dec 2026, 399 of 424 (94.1%) before (see Third reading). Four cards are read (02, 08, 10, 12); two are read in part (04: 93 of 95, held back by our own rule; 06, damaged: 59 of 70).

## The documents

Pfälzer Musikantenland-Museum, Burg Lichtenberg, inv. 1984-1195, "Postkarten mit Geheimschrift im Dienste 'verschwiegener Liebe' des Hermann Rech, Etschberg". Record, 12 images, CC0: https://global.museum-digital.org/object/3162289. The cards are numbered here after the museum's image order (02, 04 ... 12); odd images are the picture sides. The museum's record gives no key and no reading; the key is in its photographs of the diaries (see The original key).

## The system

Simple substitution, one sign per letter, 20 signs, a dot after each word (`key.tsv`). ch is written with two signs. Two dots above a sign make the umlaut; i and j share a sign. x, q and y do not occur. One system serves all six cards.

## How it was broken

The clearest card (04) was taken for the attack and card 12 set aside before any reading. The first line of card 04 has the word pattern of a salutation, "mein lieber hermann": the addressee is written in clear on the card. That fixes m, e, i, n, l, b, r, h and a; the rest of card 04 gives the other signs. The key was frozen (SHA-256, kept locally), then applied to card 12.

## Measure

Words of 3 letters or more found in a German word list (de_50k, FrequencyWords), against 2,000 shuffled keys:

| Card | Share in list | Best shuffled key |
|---|---|---|
| 12 (held out) | 0.930 of 57 | 0.158 |
| 10 | 0.945 of 91 | 0.154 |
| 02 | 0.892 of 37 | 0.189 |
| 08 | 0.897 of 58 | 0.138 |
| 06 | 0.883 of 60 | 0.267 |

The figures for cards 02, 06, 08 and 10 come from cards transcribed after the key was known. On the first run a bug in the script skipped the line of f in the frozen key; card 12 then scored 0.860. The key file did not change. The table gives the first transcriptions; with the settled ones cards 06 and 08 score 0.867 and 0.914.

## What they say

Luise writes to Hermann Rech, a travelling musician and in 1914 a soldier at Landau: thanks for cards, a letter promised and awaited, photographs, a funeral, a visit. She signs in cipher (Luise) on cards 08 and 10 and in clear (Luis.) on cards 02 and 12. The catalogue calls the writer unnamed: her first name is now known.

## Second reading

A second reader, given only the images and the frozen key, transcribed the six cards again without seeing the first reading. It is the same model as the first reader (Claude Opus 5.6), so the two are not fully independent. The rule for comparing them was fixed and hashed before it started (kept locally).
| Card | Same decoded word | Sure after settling |
|---|---|---|
| 02 | 39 of 40 | 40 of 40 |
| 04 | 82 of 96 | 93 of 96 |
| 06 | 53 of 65 | 54 of 70 |
| 08 | 55 of 58 | 55 of 58 |
| 10 | 97 of 100 | 98 of 100 |
| 12 | 59 of 60 | 59 of 60 |

(On card 06 the 5 destroyed words are not compared.) In all 385 of 419 (91.9%). Every difference was settled by the first reader on the shape of the sign, not the sense: for 16 words the second reader was right, for 5 the first reading stays, for 13 the shape is not plain and the word is a hole. If the 5 are also taken as holes, 394 of 424 (92.9%). On card 04 seven of the 14 differences are words that Luise wrote without a dot between them (wieich, mitnander). The rule asks for 90% of raw agreement before a card is called read, so card 04 stays "read in part". K and W are drawn very alike on card 06; words that hang on that choice are holes.

## Third reading (27 Dec 2026)

Tarruck Wheeler read the same cards separately (issue #3274; he used the same AI model as our readers, and checked his signs again after he had seen our reading). Every word on which his signs and ours differ was taken up by one rule in both directions (`third_reading_rule.md`): an open word becomes sure if he gives it without a mark and with the signs of one of our two readings; a sure word becomes a hole if he marks it or reads another sign, unless the museum's photograph (CC0) shows plainly which is right. The rule was written after the two texts had been compared, so this is a fixed rule, not a blind test.

- Holes that become sure (9): Da, bekomme, war (twice), Litz, grosartig (06); diesmal, folgt (08); gestern (10).
- Sure words that become holes (3): wieder (02; the first sign has the arc of her k), wohl (10; only the hook of the l is written), lieber (06; the r is under the glue).
- One word, not two (04): she writes mitnander without a dot; it is a dialect form and reads as it stands. 95 words, not 96.
- Corrected signs, plain on the photograph: the umlaut strokes of dafür (04), darüber (10) and hätte (06). Card 02 has kust, not küst.
- Not taken: wuste and Grüsen (06), where his signs are neither of ours.

| Card | Before | After |
|---|---|---|
| 02 | 40 of 40 | 39 of 40 |
| 04 | 93 of 96 | 93 of 95 |
| 06 | 54 of 70 | 59 of 70 |
| 08 | 55 of 58 | 57 of 58 |
| 10 | 98 of 100 | 98 of 100 |
| 12 | 59 of 60 | 59 of 60 |
| all | 399 of 424 | **405 of 423** |

`validation.tsv` keeps the signs of 22 Dec 2026.

## Holes (18)

04: weih (weis), verhprochen (versprochen). 12: "iht" (ist?). 10: "bend" (abend), wohl. 08: Hermann (faint). 02: wieder. 06: lieber, "sreiben" (schreiben), "nichtn" (nichts), wusste, Antwort, grüssen, and five words destroyed or not read (estimate; one is probably Hermann, one nicht).

## Prior work

Prior art, 22 Dec 2026: catalogue.json, targets/ and research/ of this repository (main af3a072de33), open pull requests by title and folder, issues by search; Cryptiana (unsolved.htm and the German page, live); Klaus Schmeh's blog, by its search box; one general web search. Not checked: the live DECODE site, and HCPortal (the page did not load for a script). No reading found. Schmeh and Schrödel have published on many encrypted postcards; these cards were not found there.

## A seventh card, 8 December 1913 (found at the write-up, 22 Dec 2026)

Image 144 of the 145 of diary inv. 1984-1049 (https://global.museum-digital.org/object/3114568, CC0). All 145 were looked at; it is the only cipher message seen (the key on the facing page, image 145, was missed then). Kusel, 8 December 1913, to Hermann Rech, 23rd Infantry Regiment, Landau. Read with the frozen key by one AI reader who had the key in hand; no second reading. 68 of 73 cipher words sure; not in the count above. Italics = in clear.

> Mei[n] lieber Hermann. Habe deinen Brief erhalten, herzlichen Dank dafür. Du must aber morchen mit der Karte zufrieden sein. Den Brief schreibe ich dir morchen Abend, dass ich dir gleich alles schreiben kann, was die Etschberger Bursch ge[sp]rochen haben. Die Zeit rükt immer näher heran, wo wir uns bald wiedersehn, denn ich freue mich doch so sehr darauf. Den Mittwoch erhälst du meinen Brief. *Ich wünsche dir* [d]ein liebes Herz *gute Besserung zu deinem Unwohlsein, bei mir geht es noch gut. Es grüßt* und küst dich herzl[ich dein]e Luis.

## The original key (issue #3274, 23 Dec 2026)

Tarruck Wheeler found the alphabet in Hermann Rech's own hand in both diaries: inv. 1984-1049, image 145, on the page facing the seventh card, and inv. 1984-1048, image 21. Under the first he writes that the secret signs are the same for the large and the small alphabet ("Es bleibt sich gleich im großen und kleinen A B C. die Geheimsilben bleiben dieselben"). Checked on both images at the review: his signs agree with `key.tsv` letter for letter except P and Z, where Luise writes the ordinary script letter, and K and W, two looped signs that are drawn alike on the cards too. X is a bar, Q and Y have their own signs; none of the three is used on the cards. The key here was recovered from the cards before the original was known.

## Dates and names corrected (23 Dec 2026)

Pointed out by Andrew Beling (comment on PR #3173, 22 Dec 2026) and Tarruck Wheeler (issue #3274), checked on the images at the review.

- Card 10: postmark Ulmet, 16.1.14, so January and not July 1914; the place is Erdesbach, next to Ulmet.
- Card 04: 13 July 1913, not 1915. The last figure is not clear by itself; the 1911 stamp and the address at the circus Mark, as on card 12 of 1913, speak for 1913. "Spittel", not "Kittel"; "Kätche", not "Käthe".
- Card 12: circus Mark, Dudweiler.
- Card 06: "Litz" is more likely than "Ritz" (the first sign is as tall as an l); counted as read since 27 Dec 2026.
- Tarruck Wheeler reads the postmark of card 02 as 4 March 1916, a month after the written date, and that of card 06 as October 1915. The review could see the 4 and the year 15, not the months.

## Added from issue #5176 (29 Dec 2026)

Sent by Tarruck Wheeler; most of it stood in the comment of 24 December 2026 on issue #3274.

- The heading of the page's "Watch it decipher" and the headers of card 04 said 1915. They now say 1913, with Spittel and Kätche; card 10 now says Erdesbach.
- Hermann Rech was born on 26 September 1891 at Etschberg. He wrote it himself in the diary inv. 1984-1048, image 14 (seen in the review). The museum gives 15 January 1886 for the Hermann Rech of photograph 1984-1370, as the contributor reports (not checked here); that is probably the other man of the name. The diary inv. 1984-1049 calls its owner Hermann Rech II.
- Two more secret alphabets stand in the diary inv. 1984-1049, image 140: `diary_alphabets.md` (seen in the review).
- The notes in the margins: `margin_notes.md`. The corner of card 06 reads "Grus an", not "nun auch" as first sent.

## Remaining gaps

- Card 06, words under the glue scars - blocker: illegible
- Card 08, Hermann in the first line - blocker: illegible; the ink is gone at the a
- Margins of the cards in clear: copied by Tarruck Wheeler (`margin_notes.md`), with doubtful and hidden words; not compared with the photographs here - blocker: workable
- Card of 8 December 1913, words lost at the damaged edge - blocker: illegible; a second, separate reading (issue #3274) gives the same text except "[me]in" for our "[d]ein"

## Transcription doubts

- Card 06, K or W - read: as the shape allows, else a hole; checked: image, decode, transcription (second reader)
- Card 04, "weih", "verhprochen" - read: as written, counted as holes; checked: image, decode, transcription
- Cards 02, 08, 10, 12, words where the two readers differ - read: settled on the shape of the sign, else a hole (see Second reading and Third reading); checked: image, decode, transcription

## Escalation

- [x] siblings: the card of 8 December 1913 found in diary 1984-1049; the 28 images of diary 1984-1048 looked through (the key on image 21 was missed then, see The original key)
- [x] clear-pages: no decipherment on the cards or in the museum's record
- [x] known-keys: the original key stands in both diaries; found after the key was recovered, by Tarruck Wheeler (issue #3274)
- [x] print: no reading found, see Prior work
- [x] key-rebuild: 20 signs, complete for these cards
- [x] retry: second reading

## Statistical validation (22 Dec 2026, at the write-up)

`docs/_validate.py` on the six cards (`validation.tsv`, 1,929 signs, German model): **pass**. Reading -1.824; best random key -5.848; best key fitted to shuffled text -5.025.

## Tools

Claude Opus 5.6 agents run by Brice Dudout. First reader: AI agent. Second, blind reader: AI agent of the same model (see Second reading).

Run: `python3 decode.py key.tsv card12.txt`
