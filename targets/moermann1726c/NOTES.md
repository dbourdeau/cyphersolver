# Vienna, 24 April 1726 (BayHStA, Gesandtschaft Wien 159): a long Bavarian draft on the alliance of Hanover, read in part with the key of `torring1726` and `moermann1726`

Status: **read in part**. A key frozen before any image of this volume was opened scores -2.598 on 1,619 pairs of neighbouring numbers (best of 200 shuffled keys -3.457). Sheets 2 to 19 of the draft and two loose pages give 1,239 cipher words: 1,131 sure (0.912), 81 probable, 23 supplied, 4 open.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. This folder follows `moermann1726b` (PR #4009, images 019-054 of the same volume), which holds sheet 1 of this draft. The key comes from `torring1726` (PR #3991) and `moermann1726` (PR #3996), and through them from `moermann1725b` (#3970), `moermann1725` (#3965), `moermann1720b` (#3960) and `mirandola1723` (#3366).

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 159 (1726), https://www.gda.bayern.de/mets/90b53500-0b44-4781-8ef7-62ac95d5d5f5. Draft of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann, to the Elector Karl Albrecht, in German, numbers and clear text mixed.

| Images | Date | What | State |
|---|---|---|---|
| 055 left-090 right | 24 April 1726 (cover, image 052) | report, sheets 2 to 19 | read in part |
| 115 | none | two loose pages, same hand and matter | read in part |

**The draft is not complete here.** Sheet 1 (images 053 right-054) is in `moermann1726b`; its last words, "acces zu dem hannoverischen", join the first word here, "tractat". The end lies after image 090 and was not at hand. Image 115 may belong to it; that is not established. Everything on images 055-090 and 115 was copied.

**Is there a clear text of the time?** None on these images: no words above the numbers, no decipherment. The dispatch received in Munich is filed elsewhere and may carry one.

## What the draft says

This is what an envoy reports of talks, with rumours, not established facts. Words in {braces} rest on context.

Mörmann goes through ten Bavarian articles for joining the alliance of Hanover with the English minister Saint-Saphorin and the {French} ambassador.

1. **Peace treaties.** Bavaria wants the later ones named too. Both answer: only Westphalia. The accession must be made pure and simple, with separate written assurances.
2. **Religion.** Saint-Saphorin finds no word of it in the treaty of Hanover. He proposes that the envoys of Bavaria and {Electoral} Hanover at {Regensburg} work together, and holds out the crown of the Empire should the Emperor die without sons.
3. **No war against the Emperor.** Both say Bavaria would then draw subsidies and give nothing.
4. **Two millions and subsidies.** Too high; England pays none in time of peace.
5. **Help and a place of retreat.** Mörmann recalls how Bavaria was lost in the last war. In reply Saint-Saphorin counts the allies: {Brandenburg}, {Brunswick}, France, England.
6. **No peace without full restitution.** No objection in principle.
7. **Another land for the Elector, named now.** Never heard of. Saint-Saphorin speaks of taking Naples and Sicily from the Emperor.
8. **{Command} of the {troops}**, 9. **Bavaria's Spanish claims**, 10. **guarantee of rights**, where Saint-Saphorin brings up the affair of Jülich and Berg.

By the way: a Countess "Badiani" (probably Batthyány, our inference) says the ambassador spoils his standing by receiving Saint-Saphorin every evening.

## Test

Protocol, frozen key and programs were hashed before any image was opened (`verification/GEL-0.txt`), the choice of pages before any copy (`GEL-0b.txt`), the copies before any program scored them (`GEL-1.txt`). Local hashes, no outside time stamp. The score is a letter model at the joins of two neighbouring numbers; the values of grade D are left out of the key.

| German model | Pairs | Score | Best of 200 shuffled | 200, equal length | Best of 5,000 |
|---|---|---|---|---|---|
| 1. first pages, images 055 left-056 left | 138 | **-2.467** | -3.308 | -3.421 | -3.067 |
| 2. the whole report | 1,619 | **-2.598** | -3.457 | -3.648 | -3.306 |
| 2. image 115 | 46 | **-2.185** | -2.975 | -3.082 | -2.867 |

Required: above every one of the 200 and of the 200 of equal length, with 100 pairs for test 1 and 40 for a piece. For information, each of the six lots of the report also passes alone (-2.446 to -2.858).

**With a French model** the pages also beat the shuffled keys, but score much lower (-2.909, -2.957 and -2.944). The clear words are German.

The two blind copies agree on 2,335 numbers; 2,237 of them have a value outside grade D. 75 places were settled by the coordinator, who then knew the key (`verification/settled-places.tsv`); some rest on the sense, and say so. Most of them are on images 085-090 and 115, where copy B often left out one loop of the knot. Two numbers were split or missed by both copies (1023 on image 071 right, 11 on image 090 left).

**Departures from the plan.** Most strips were read once by each copyist. Two copyists also opened the general work instructions of the project; these hold nothing on the document. A few clear marginal words were corrected on the image in the readings only, not in the transcription.

## Key (`key.tsv`)

395 numbers: 384 frozen, 11 new. **All 11 come from the context (grade D, no test).**

- 505 *gegen*: the drafter struck out *ge-ge-n* and wrote 505 above it.
- 1023 *Rhein*: three places, "am [1023] in Niderland", "gegen dem [1023] funffzig tausent Mann"; next to 1022 *Regensburg*.
- 1133 *völlig*: found separately in `moermann1726b`, in another sentence, before the two folders were compared.
- 427 *chur*, 436 *commando*, 827 *negociren*, 1008 *Rath*: each fits its sentence and its place in the order of the code.
- 717 *Kaiser Leopold*, 1176 *Wolfenbüttel*, 403 *Brandenburg*, 405 *Braunschweig*: names taken in part from outside history (the campaign of Hanover against Wolfenbüttel in 1702; the allies of 1725). These are the weakest.

**1125 is *umb*, not *von*.** `moermann1726b` proposed this change; here "[1125]-so-n-s-t" gives *umbsonst*. It is put in grade D.

**356 stands seven times where *ad* is meant** ("[356] articulum quartum"). Its value in the key is *aller*, itself a guess. The readings give *[Ad]* and count it as supplied.

**Open:** 1175 (twice, a small prince with troops), 9 (twice; perhaps without meaning), 90 (once, for 70 *r* in *marchieren*).

## Readings

In `reading/`, words in bold are in cipher. Every probable, supplied or open word is counted as a hole (`verification/COMPTES.txt`); shares are cut, not rounded.

| Piece | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| 24 April | 1184 | 1080 | 78 | 22 | 4 | 0.912 | 0.978 |
| image 115 | 55 | 51 | 3 | 1 | 0 | 0.927 | 0.981 |
| together | 1239 | 1131 | 81 | 23 | 4 | 0.912 | 0.978 |

"Sure" means that every number of the word has a value published or written above it at the time, in a volume of the same code. It does not mean that a person has checked it. The clear words are less certain than the numbers. The English translation summarises some long passages without cipher and says where.

## Prior work

- In this repository: the folders above. Nothing else on Wien 159 was found in the files, pull requests or issues.
- Web: one search, nothing on this report. A book, *Der Staatsmann* (ISBN 9783205157632), has notes that cite reports of Mörmann of 1726. It was not consulted. It may rest on the dispatches received in Munich, so some of this may already be known to historians.
- **Not consulted:** DECODE, Cryptiana, other printed works on the Bavarian legation.

## What remains

The images after 090, for the end of the report and the place of image 115.
