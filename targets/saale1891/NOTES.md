# Itzi to Luise: thirteen number notices in Saale-Zeitung, Halle, 24 January to 30 April 1891

Status: read (30 Dec 2026). 90 of 97 cipher words (92.8%) are exactly what the key gives; 457 cipher numbers in 13 notices. The floor for short texts is used for 5 of the 13 notices (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5589](https://github.com/dbourdeau/cyphersolver/issues/5589), CC BY 4.0.

## The notices

Saale-Zeitung (Halle an der Saale); Universitäts- und Landesbibliothek Sachsen-Anhalt, Halle.

| Date | Page | Cipher words | Exactly as the key gives | Holes | Cipher numbers |
|---|---|---|---|---|---|
| 24 January 1891 | 3 | 10 | 10 | 0 | 46 |
| 28 January 1891 | 3 | 8 | 6 | 2 (floor) | 36 |
| 29 January 1891 | 3 | 10 | 10 | 0 | 46 |
| 11 February 1891 | 3 | 6 | 5 | 1 (floor) | 35 |
| 14 February 1891 | 3 | 4 | 4 | 0 | 26 |
| 18 February 1891 | 3 | 5 | 3 | 2 (floor) | 31 |
| 19 February 1891 | 3 | 9 | 8 | 1 (floor) | 35 |
| 20 February 1891 | 3 | 5 | 5 | 0 | 17 |
| 28 February 1891 | 3 | 4 | 4 | 0 | 16 |
| 7 March 1891 | 3 | 10 | 10 | 0 | 43 |
| 12 April 1891 | 3 | 6 | 5 | 1 (floor) | 24 |
| 17 April 1891 | 3 | 8 | 8 | 0 | 44 |
| 30 April 1891 | 3 | 12 | 12 | 0 | 58 |

## How the cipher works

Each number stands for one letter. The numbers 1 to 12 are dealt out from k to both sides (k 1, i 2, l 3, h 4, m 5, g 6, n 7, f 8, o 9, e 10, p 11, d 12); from 13 on the order is mixed (t w a z r u s c v b). q, x and y do not occur. The full table is in `key.tsv`. ä, ö and ü are written ae, oe and ue.

## How the key was found

The contributor found the notices by a machine search of German newspaper text and solved them from the numbers alone. For the review the key was looked for again: `derive_key.py` does not read the contributor's key. It tries simulated annealing over all one-to-one alphabets, with nothing given but the word divisions, and scores the text with the German letter model of `lang/`. Its output:

```
key.tsv: 40 starts, 97 words
   -1263.3   18 starts  100.0% of signs as in the key  
            liebes herze brief liegt postl unter k g sofort abholen luise komm nicht so saet und bestelle essel liebes herze brief liegt postl unter k g sofort ab
   -1670.0    3 starts   79.1% of signs as in the key  1=c(key k) 11=k(key p) 12=h(key d) 14=p(key w) 20=n(key c) 4=d(key h) 5=w(key m) 7=m(key n)
            liebes derze brief liegt kostl umter c g sofort abdolem luise coww mindt so saet umh bestelle essel liebes derze brief liegt kostl umter c g sofort ab
   -1678.2    6 starts   80.4% of signs as in the key  1=c(key k) 12=z(key d) 16=k(key z) 20=l(key c) 3=h(key l) 4=d(key h)
            hiebes derke brief hiegt posth unter c g sofort abdohen huise comm nildt so saet unz bestehhe esseh hiebes derke brief hiegt posth unter c g sofort ab
```

`docs/_validate.py`: verdict pass.

## What was happening

Itzi writes to Luise, whom he also calls Lise, Herze and Schnumpel. Letters wait for her at the post office under K. G.; two notices name a Wednesday, one of them the Walhalla; he asks if she is better, scolds her for coming late, waits in vain in the Steinstrasse, and at last asks what she really means by him. No later notice was found (contributor, who looked through 1890 to 1892).

Outside support:

- 11 and 18 February 1891, the days of the two notices about a Wednesday, were Wednesdays.
- The Walhalla was a variety theatre in Halle and the Grosse Steinstrasse is a street there (contributor).

## Transcription doubts

- The letter w is printed as 17 (r) three times in February, as a plain "w." on 17 April and as 14 on 30 April; 14 occurs nowhere else; read: w; checked: image, decode, transcription (by the contributor, on two copies; the review could not open the scan).

## Verification

- The image server of the library (opendata2.uni-halle.de) gave error 502 at every try on 30 December 2026, so the review could not compare the numbers with the scan.
- Images: https://opendata2.uni-halle.de/iiif-imgsrv/8324c57f-1d97-4c7d-bec0-f2413aad305a/!2!10!35!01!103501209971763394700241237535193280501/5880,4760,1360,460/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/e3e8d42f-8823-4b64-ad9f-7fca9b42dd87/!2!52!51!87!52518729896385488784062446551371307950/5680,6930,1380,400/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/7a568b00-308b-4778-b0ca-261fdc486420/!2!94!33!36!94333649169163607944251137379274524098/5920,5680,1380,480/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/e91959e4-6598-4efc-a1a9-34350e987999/!2!67!05!54!67055454658334518957571337160938886241/5800,3380,1360,420/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/fc335718-de71-4fdf-bdbd-1186f4498fa2/!2!11!48!93!114893406776842594674517252252313925979/5800,4560,1340,400/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/41f501c1-82ea-42b8-bebe-048d33c495c1/!2!51!06!35!5106356285450498568823238732623090943/5760,5420,1380,400/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/08d4c2b3-8760-4c17-8976-7c6e4c72db30/!2!69!09!33!69093331757627786104795245527955655071/4500,7640,1380,420/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/57fdbcbe-7244-474f-9de6-85d9a8cb2b60/!2!11!60!90!116090147256770344838794851202639829416/5880,6980,1360,360/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/4fbaba3d-ec01-4f94-bebd-3cda9382e822/!2!17!13!81!17138104553899320885372900758519412898/5740,8840,1360,500/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/4a5f76b6-dfb4-4325-bb45-a3f66ccdfb2f/!2!16!07!89!160789600098371949843645873656375350753/5680,4800,1360,560/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/ecf42d8e-6844-4941-bd0f-18ef459ff55d/!2!94!17!66!94176644576792275909361107877862699221/5780,2120,1400,460/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/c34906b5-a74c-4e37-bf79-d5fe22c8f18a/!2!14!57!85!145785217780718104760419479632713285573/4660,9720,1360,520/full/0/default.jpg ; https://opendata2.uni-halle.de/iiif-imgsrv/c6005948-0fb2-4ae7-a8d8-271dc8518dbc/!2!87!77!39!87773944100407702027298943198885155298/5880,4240,1400,620/full/0/default.jpg
- `python decode.py --check`: 90 of 97 words, no unmarked difference. `docs/_replay.py saale1891 --check` reproduces.
- Not checked: no person has compared the reading with the scans, and no reader of German has reviewed it.
- Earlier readings: The contributor found no reading in the paper, on Klaus Schmeh's blog or by web search (30 December 2026). The review searched this repository and the web briefly and found none.

## Remaining gaps

- s[p]aet (28 January and 12 April), Mitt[w]och (11 February), Mitt[w]oc[h] and [W]alhall[a] (18 February), Bi[ll]et (19 February): 6 words: **blocker `needs-physical-access`**: wrong or missing numbers, copied alike twice by the contributor.
- Essel (28 January 1891): 1 word: **blocker `too-short`**: the key gives essel; a slip for Essen (food) or a name.

## Escalation

- Siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- Key: complete for every letter that occurs. The open words are slips in print or have no outside help, so no further step is left.
