# pera1726: the French embassy at Pera to Prince Rákóczi, 15 July and 21 December 1726: deciphered in part with a key rebuilt from glosses of 1725 and 1727

Status: in progress. Over the two letters 88 of 122 cipher words (0.721) are sure, that is, given by glosses of the time; 16 are probable (104 of 122, 0.852, with them), 11 are guesses from one context, 7 are open.
Under the 80 % of sure words needed for "read in part, open avenues". No write-up page yet.

| Letter | groups | words | sure | probable | guessed once | open |
|---|---|---|---|---|---|---|
| 15 July 1726 (supplement, media 45) | 59 | 28 | 17 | 5 | 5 | 1 |
| 21 December 1726 (media 87-88) | 176 | 94 | 71 (first version 63) | 11 (15) | 6 (8) | 6 (8) |

A Hungarian edition of selected letters between d'Andrezel and Rákóczi exists (Köpeczi, 1984) and **we have not seen it**: these letters, or their clear text, may be in it.

Contributed by Brice Dudout, with Claude agents. No person has checked the figures on the image.

## Document

Centre des Archives diplomatiques de Nantes, 166PO/A/130, "Correspondance avec le prince Ragoczi II, suivie du testament du prince (mars 1726-1736)", media
[87](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/4bf9lnt230jq/43468a90-bebd-4d25-ab51-58f5a6ab5604) and
[88](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/4bf9lnt230jq/cb7ee5df-d057-4f82-abea-b78e32d64672). Embassy copy, headed "A Pera le 21. Xbre 1726 a neuf heures du soir",
with "a M. le prince Ragotzky" beside it. No signature on the two media. The ambassador then was Jean-Baptiste Louis Picon, vicomte d'Andrezel; that he is the writer is supported by the volume's title leaf (media 2, "Correspondance d'Andrezel avec le prince Ragoczi II").
Clear text with three passages in figures, 176 groups, 98 different, from 12 to 534. No decipherment on the leaves.

**Supplement of 15 July 1726** (added on the same day, second version):
[media 45](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/4bf9lnt230jq/17cfe802-8701-4eb6-ab2e-1d56e740e8b0), f. 62, "Suplement a la lettre pour M. le prince Ragotsky du 15 juillet 1726": a few lines of
clear text, then 59 groups, 50 different, with no decipherment on the leaf. In the margin: "N[ot]a qu'il faut mettre les barres marquées sous certains chiffres".

**Draft of 24 January 1727**, media [110](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/4bf9lnt230jq/c226ac38-d1f9-4fed-87da-1b29ed92351c) to
[112](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/4bf9lnt230jq/854dee6d-33bd-48d5-83ff-fe7d403d7802): clear text whose underlined words have the figures written above them (17 runs, 142 groups, 74 different). It is a
source for the key, not a text to decipher. It speaks of Doctor Fonseca, of Baron Vigouroux and of a conversation with the Grand Vizier.

The images were read in the archive's viewer, page by page, in Brice Dudout's browser; they are not reproduced.

## What it says

Baron Vigouroux leaves for Rákóczi's residence in spite of a bad shoulder. Rákóczi may (question?) him on Doctor Fonseca and M. de Bonnac. He should write a word to the Grand Vizier to put him
on his guard against what may come to him from "their" side. As people seem to want to make the writer suspect the loyalty of M. Le Noir, first dragoman, he would like to know where he
stands, through someone he could trust, and to have the Grand Vizier told of it by Rákóczi himself. See `reading.md` and `translation.md`.

The supplement of 15 July: a letter of Shah Tahmasp sent on to the Porte, by which "this prince" seems to ask for peace on a condition about the intervention of the Muscovites; Mustafa Effendi is to work on that principle.
The preposition before "l'intervention" (317) is not read, so **we cannot say whether the condition is with or without them**. See `reading-1726-07-15.md`.

## Key

`key.tsv`, 187 numbers: syllables, letters, common words, names and titles, several numbers for one value (s: 180, 229; e: 50, 59; a: 10, 19); no order seen.

- **gloss** (169): the 151 of 1725 described here, and 18 from the draft of 24 January 1727 (media 110-112 of 166PO/A/130, `controls/gloses-1727.tsv`; 12 numbers are new, 6 had been drawn from context). As before the cut of
  words into groups is ours. In the first version: from clear text written above the figures at the time, in 166PO/A/129 (April 1725 - February 1726), media 64, 93, 94, 107, 108. On media 64 the gloss is group by group; on the
  others it is word by word and the cut into groups is ours.
- **context, repeated** (6): 218 tre, 357 sieur, 239 t, 255 même; 377 soit ("qu'il soit en garde" in December, "que ce soit" in July); 416 prince, and with a bar "princ" in "principe".
- **context, once** (12): 395 na, 44 garde, 407 sou, 299 ns, 215 premier, 484 loi, 95 mi; in the July supplement 442 demande, 236 paix, 128 ter, 115 mu, 415 ni.
- **open** (7, one use each): 61, 245, 276, 286, 391, 445; 317 in July.
- **What the glosses of 1727 did to our guesses**: 383 fo, 393 fu, 85 me and 374 in are confirmed; 412 is "do", not "doc" ("do-c-te-u-r"), and 259 is "x", not "ex" ("me x-p-li-que-r"): the words we had read stand. 55, open before, is
  "liberté". The other 11 guesses are not tested by these pages.

- `controls/cle_finale_2.py` builds `key.tsv` and both decryptions and counts the words; `cle_finale.py`, `mots.tsv` belong to the first version. `controls/mesure_1727.py` tests the key of commit 3221f12ee8b, not the present one.

### The bar under some numbers (inference)

A short bar seems to say: take only the beginning of the word. Cases where the same number is seen with and without it: 112 has a bar in "com-mun" (1725) and "com-mun-s" (1727) and none where the sense wants
"comme" (July and December 1726); 416 has none in "ce prince" and one in "princ-i-pe". The other barred numbers agree with it but do not test it: 128 ter, 473 fre in "fre-re", 218 tre, 378 vou, 407 sou, 101 an, 122 con. Two of these four
values of 112 and both values of 416 are read from the sense, so this is a proposal, not a rule shown. In 1725 two more
numbers are marked, 413 (fait) and 475 (nouvele, in "renouveler"); the first does not show a shortened word, and our copy of 1725 does not say which uses are marked.

## Tests

First version (tests 1 and 2), then second version (tests 3 and 4).

Plan hashed before any calculation (`controls/PREREG.md`, in French; hashes in `controls/`), but local only: nothing was posted in the freeze registry. Before the plan was written we had seen the target and
media 64, and had noticed that both have 437 454 39 144 186 ("sur le chapi(tre)"): the idea that the cipher is the same was not blind.

1. **Key on a held-out page, once: pass.** Key frozen on media 64, 93 and 94 (98 numbers), then media 107 opened. 76 of its 106 aligned groups are covered; letters agreeing 0.955; best of 200 shuffled keys
   0.315. Pass mark: 0.85 and best control + 0.30. The three errors come from one line of media 94 that we had cut wrongly ("stipulé | par le traité"); it was corrected after the measure.
2. **Same cipher, by the letter of the plan: not passed.** Letter-trigram score of the decoded stretches of this letter against 5,000 shuffled keys: p = 0.0132, mark 0.001. The score is per letter over a short text
   and shuffled keys that repeat common syllables do well on it. The mark was not changed.

What supports the same cipher besides test 2: the sentences in `reading.md`; and a clear draft of 25 December 1726 in the same volume (media 89-90), which
hopes that Rákóczi will be informed, on the baron's return to him, "de tout ce qui regarde le docteur Fonseca" and a Sr d'Alion. This draft was found after the first decode had given
"... du [412]cteur [383]nseca", and it supports 412 = doc and 383 = fo; for this reason "docteur" and "Fonseca" were counted as probable in the first version. The glosses of 1727 now give both words (412 = do, 383 = fo).

Not planned, reported only: the key frozen for test 1, applied to media 108, agrees with all 110 covered groups (best of 200 shuffled keys 0.303). We cut that gloss into groups knowing the key.

Second version, plan hashed before the figures were copied closely and before any calculation (`controls/PREREG-2.md`; hash local only). We had already seen the four pages at small size and recognised "des Moscovites" and
"Le Docteur Fonseca", so the idea that the cipher is the same was not blind; the key tested was the published one.

3. **Published key against the draft of 1727, never used for it: pass.** 151 glossed values of 1725; 113 of the 141 aligned groups are covered and all 113 agree (1.000); best of 200 shuffled keys 0.323. We cut the words into groups
   knowing the key, which flatters this figure; the 6 runs (of 17) in which every group is covered also agree in full. One group (media 112, "altesse") is hidden by a pen stroke and was left out.
4. **Same cipher for the July supplement, by the letter of the plan: not passed.** Letter-trigram score against 5,000 shuffled keys: p = 0.0030, mark 0.001. 59 groups, 9 without a value at that time. The mark was not changed.
   What supports the reading is the sentence itself, with "Moscovites" (6 groups) and "effendi" (5) given by glosses alone.

## Transcription doubts

- The July supplement and the draft of 1727 were copied by one AI reader, who knew the key, from small captures (media 45: 360 x 534 pixels for the frame). **No blind second copy was made**, of the figures or of the clear text, and nobody has checked them
  on a full-size image. No figure of media 45 looked doubtful at six times enlargement. In 1727: 412 (media 110) and 413 (media 111) are crossed by letters; the 16th group of "a l'augmentation du Tain de son altesse" is 180 or 184.

- none open in the figures of the target: a second AI reader, who did not see the first copy or the decode, gave the same 176 groups. Several 7s have lost their tail in the scan (27, 377, 87, 357, 437, 267, 172, 77);
  both readers read them as 7. 351 (media 87) has a damaged first figure. Both copies were made from the same captures of the viewer (page about 600 to 1,000 pixels high), so a fault of the captures would escape both.
- the glosses of 1725 were copied the same way; the two copies give the same figures. The name above 478 on media 64 ("cudirling"/"endirling") is uncertain and not used here.

## Prior work

- Köpeczi Béla (ed.), *D'Andrezel vicomte és Rákóczi levelezése*, Vaja, 1984: selected letters in Hungarian, known to us only from the notes of Ferenc Tóth, *Lymbus* 2024. Not seen. Köpeczi, *A bujdosó Rákóczi*, 1991: not seen.
- Köpeczi (ed.), *II. Rákóczi Ferenc válogatott levelei*, 1958 (online, machine-read text searched): no mention of d'Andrezel, Fonseca or Vigouroux.
- This repository (targets, catalogue, leads, pull requests): nothing on 166PO/A/129 or 130 besides this target. The volume 166PO/A/131 is listed there as "Table du chiffre du marquis de Villeneuve" (ambassador after d'Andrezel): not compared.
- Tomokiyo, Cryptiana: no page title on Rákóczi, d'Andrezel or Constantinople in the 1720s. DECODE: not searched. An article on Daniel de Fonseca (*O Eranistis*) refused access.

## Remaining gaps

- 7 open numbers and 12 values from one context: blocker open-codes. 166PO/A/130 has now been paged through in full on small views (no other figures seen; a short run may have been missed); 166PO/A/129 has not.
- Full-size views of media 45 and 110-112, for a second copy by another reader; the leaf after media 45, for the end of "plénipo".
- Köpeczi 1984: to be consulted in a library (needs-physical-access).

## Escalation

- Siblings: five glossed pages of 166PO/A/129 used; media 61-63, 65, 66, 92 and 95-105 of that volume and 89-90 of 166PO/A/130 seen, no other figures noticed (95-105 as thumbnails only).
- Clear pages: media 65-66 of 166PO/A/129 are the "Explication du chiffre" of Rákóczi's letter of 2 November 1725; its figures were not found, so nothing was drawn from it.
- 166PO/A/130, media 27 (April 1726), is marked "le tout en chiffre" but has only clear text: its ciphered form was not found.
- Not tried: the rest of 166PO/A/129, d'Andrezel's despatches to the court, the Villeneuve table in 166PO/A/131.
