# One cipher in three alchemical volumes, Kassel, about 1610 (4° Ms. chem. 31, 4° Ms. chem. 96 and the cover of 4° Ms. chem. 52)

Status: read in part. All 40 cipher words of 4° Ms. chem. 31 and all 5 of 4° Ms. chem. 96. On the cover of 4° Ms. chem. 52, one word of three is sure, one is damaged and one is spelled out but not explained.
Key state: recovered. 28 signs.

The cover is catalogue 11863. 4° Ms. chem. 31 was not in the catalogue; it was a lead in `research/hunt_2026-12-21/mss_museums/held.json`. Found and solved by Jacob Houtrouw with Claude Opus 5.6 (issues #3422 and #3423, 23 Dec 2026), who also found the same alphabet in 4° Ms. chem. 96 (issue #3652, 24 Dec 2026, 21:51 UTC).

Universitätsbibliothek Kassel. 4° Ms. chem. 31: ORKA images [94](https://orka.bibliothek.uni-kassel.de/viewer/image/1340964087401/94/), [141](https://orka.bibliothek.uni-kassel.de/viewer/image/1340964087401/141/), [142](https://orka.bibliothek.uni-kassel.de/viewer/image/1340964087401/142/) and [151](https://orka.bibliothek.uni-kassel.de/viewer/image/1340964087401/151/). 4° Ms. chem. 52: [cover](https://orka.bibliothek.uni-kassel.de/viewer/image/1541078273008/1/). 4° Ms. chem. 96: ORKA images [278](https://orka.bibliothek.uni-kassel.de/viewer/image/1557131717567/278/), [280](https://orka.bibliothek.uni-kassel.de/viewer/image/1557131717567/280/) and [281](https://orka.bibliothek.uni-kassel.de/viewer/image/1557131717567/281/). The first volume is of the early 17th century and is linked by the library catalogue with Landgrave Moritz of Hessen-Kassel. The writer is not named.

## What the cipher words hide

- F. 45v: the title and the drugs of a recipe "to strengthen manhood".
- F. 69r: the gold in a recipe for drinkable gold.
- F. 69v: how to make oil of vitriol sweet. Clean iron sheets throw the copper down.
- F. 74r: the writer's guess at the solvent in a letter on the philosophers' stone: alum water, or tartarised spirit of wine.
- 4° Ms. chem. 96, pp. 274, 276 and 277: salt of tartar, spirit of wine and gold pyrites, in recipes that start from quicklime.
- Cover of 4° Ms. chem. 52: *Scho[ele]m loechem*, "peace to you" in Hebrew as Ashkenazic Jews say it, and *Arssenuum*.

## The cipher

One sign for one letter, words kept apart. The writer changed a few signs between f. 45v and the later leaves, so `key.tsv` says on which leaf each value holds. Only the circle on a cross has two values: g on f. 45v, m later. The two x-shaped signs of f. 69v differ in the left foot: straight in a, curled in r.

## How it was read

From f. 45v. The words in clear show a list of drugs, and what they are steeped in stands between "mit" and "macirirt": *aqua vitae*. That gave the 19 signs of the page. The key then went unchanged onto the later leaves, which were opened afterwards: of the 134 signs there that f. 45v also has, 131 have the same value, and the three others are all the circle on a cross (as reported; the counts agree with the filed text). Six new signs follow from their words.

The same key, unchanged, gives SCHO...M, LOECHEM and .RSSENUUM on the cover. The first sign of the last word is the a of f. 69v.

4° Ms. chem. 96 was read from its own clear words ("giß darauff einen gerechten Spiritum Vini" stands in clear on p. 277) and then laid beside this key: 31 of its 34 signs are the same, with the same letters. D, p and z have other signs there, once each. Whether the same person wrote the volumes is not known.

## Count

`python decode.py --check`:

| Document | Cipher words | Signs | Read |
|---|---|---|---|
| f. 45v | 14 | 90 | 14 |
| f. 69r | 4 | 18 | 4 |
| f. 69v | 17 | 108 | 17 |
| f. 74r | 5 | 36 | 5 |
| 4° Ms. chem. 96, pp. 274-277 | 5 | 34 | 5 |
| cover of 4° Ms. chem. 52 | 3 | 24 | 1 |

The issue counts *Arssenuum* as read. We do not, because no known word stands there; all nine signs are given by the key. The cover is a label and not a sentence, so it is filed as "not prose".

Statistical test (`docs/_validate.py`, model de-1640s): pass. The key scores -2.518 a letter; 200 random keys average -6.57, and the best key fitted to shuffled signs reaches -3.419.

The maintainers' AI agent read the five pages of 4° Ms. chem. 31 and 52 on the ORKA scans on 23 Dec 2026. The cipher words agree with the transcription. The three pages of 4° Ms. chem. 96 were not compared, because ORKA now shows scripts a bot check.

## Transcription doubts

- F. 45v, *Hirschbrunst*, sign 2 - read: i; checked: image, decode; filled with ink.
- F. 69r, *golt*, sign 2 - read: o; checked: image, decode; a hole touches it.
- F. 74r, *tartarisirten*, sign 10, and *spiritum*, sign 7 - read: i and u; checked: image, decode; blotted, or crossed by a stroke.
- 4° Ms. chem. 96, p. 277, *kisz*, last sign - read: z; checked: image (contributor), decode; run together with the 8 before it.
- 4° Ms. chem. 96, p. 276, *goldtkis*, sign 1 - read: g; checked: image (contributor), decode; the same shape is the writer's sign for antimony.
- Cover, first word, signs 5 to 7 - read: e, l, e; checked: image, decode; rubbed and stained. The third could be o.

## Who read it before

Not in Broszinski's catalogue (Manuscripta chemica in quarto, 2011) beyond the word Geheimschrift, the AI Decipherment Register (HCPortal copy of 23 Dec 2026), the HistoCrypt survey of alchemical ciphers (Lang, Zotov, Piorko 2024), or a web search. Kennedy's preprint (Zenodo, 26 Nov 2026) covers other Kassel volumes. The live DECODE list has two records that name Kassel, neither this manuscript (Tarruck Wheeler, 23 Dec 2026). Not seen: Schmitz and Winkelmann, Pharmazeutische Zeitung 106 (1961), which prints Kassel cipher alphabets A to H. The catalogue notes cipher in 4° Ms. chem. 31 on ff. 45r-46v, 69r-70r and 71r-74r, and says that the script on the cover of 4° Ms. chem. 52 is none of the Schmitz and Winkelmann alphabets.

## Remaining gaps

- Cover, first word: three damaged signs - blocker: illegible; rubbed and stained, no other image known
- Cover, *Arssenuum* - blocker: too-short; letters clear, word not explained, one word with no sentence around it

## Escalation

- [x] siblings: every leaf that the catalogue names for cipher was opened by the contributor. The rest of the volume was not searched page by page. All 393 images of 4° Ms. chem. 96 were paged at small size (contributor).
- [x] clear-pages: the contents list of 4° Ms. chem. 52 in the ORKA manifest was looked through on 23 Dec 2026; no title in it explains *Arssenuum*. The pages themselves were not read for it.
- [x] known-keys: the key of 4° Ms. chem. 31 was put on the cover unchanged; the catalogue says that the script is none of the Schmitz and Winkelmann alphabets
- [x] print: Broszinski 2011 gives no reading; Schmitz and Winkelmann 1961 was not seen
- [n/a] key-rebuild: every sign on the four leaves and the cover has a value
- [x] retry: the damaged signs were looked at again on the scan in the review of #3423; they stay open
- The contributor searched the contents lists of the library's 190 chemical manuscripts for mentions of cipher; that is how 4° Ms. chem. 31 was found.

## Provenance and licence

Jacob Houtrouw (writes as Jake Tschakka) with Claude Opus 5.6. Licence: Jacob Houtrouw's transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issues #3422, #3423 and #3652. This does not cover the library's images; none are in this folder. No person has compared the signs with the images.
