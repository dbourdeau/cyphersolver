# Vienna, January-March 1720 and June 1725 (BayHStA, Gesandtschaft Wien 138, 151 and 152): the key of `mirandola1723` tested on syllables written at the time, completed from them, and used on three letters without them

Status: in progress; read in part. No page yet: the rest of the volume must first be searched for pages with words written above the numbers. The key published in `targets/mirandola1723` (PR #3366), unchanged, gives the syllable written above the number at the time in **888 of 909 places** (0.976). These syllables add 75 numbers and correct 3. The key so completed was then tested on rescripts of autumn 1725 with syllables (Wien 152): **368 of 388** (0.948). Three drafts of 2, 6 and 9 March 1720, which have no syllables above the numbers, are then read in part: 286 of 344 cipher words are sure, 51 rest on a value given from the context, 7 are supplied or corrected.

Contributed by Brice Dudout, with Claude agents. The key of #3366 is his work with Claude agents too. No person has checked the copies against the images.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München. German drafts of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann, to the Elector Max Emanuel, and letters from Munich "ex commissione" of the Elector.

| Volume, images | Date | What | State |
|---|---|---|---|
| Wien 138, 008-010, 015-022, 045-047, 103-104 | Jan-March 1720 | drafts and letters with syllables above most numbers | already known in clear; used for the test and the key |
| Wien 138, 030-032 left | 2 March 1720 | draft, no syllables | read in part |
| Wien 138, 032 right-035 left | 6 March 1720 | draft, no syllables | read in part |
| Wien 138, 035 right-037 left | 9 March 1720 | draft, no syllables | read in part |
| Wien 138, 017 right, 103 right, 105 left | 1720 | pages partly without syllables | decoded, not read |
| Wien 151, 078-092 | 6 June 1725 | draft mostly in clear, 94 scattered numbers | decoded; sentences with cipher given |
| Wien 152, 081, 093, 109, 116-117 | 3 Oct, 26 Sept, 16 Sept and 18 Oct 1725 (dates pencilled later, months abbreviated in the letters) | rescripts of Max Emanuel to Mörmann, syllables above the numbers | already known in clear; used for the second test and the key |
| Wien 151, 111-112 | autumn 1725 | postscripts, 13 numbers | decoded |

Finding aid: Wien 138, "Die Billigung der Nachfolge Maria Theresias durch die niederösterreichischen Stände", 1720; Wien 151, "Korrespondenz Mörmanns", 1724-1725.

**Is there a clear text of the time?** None was seen for the three March drafts or for the 1725 draft. Looked at: Wien 138 images 001-140 and samples of 145-285, Wien 151 images 061-125, on reduced images, and one image in four of Wien 152 (contact sheets), whose dated pieces are of September to November 1725. The rescripts of Wien 152 that were opened (images 073-074, 077-078, 081, 092-093, 108-109, 116-117) do not repeat the draft of 6 June. The dispatches as received in Munich are filed elsewhere (the finding aid points to the "Kasten schwarz" series) and are not online; they may carry a decipherment. So: no clear text known here, not "never read".

## What the three letters say

- **2 March 1720.** The Emperor's {confessor} told Mörmann of talk that a prince from Portugal would be brought to Vienna, educated there and married to the eldest princess (Maria Theresa, then two years old; the letter does not name her). A prince of Lorraine is spoken of too and seems more likely. The Empress is to go to Carlsbad in {May}. If no son comes, the succession is to be {regulated} and the {lands} made to accept it; they would swear to the prince who marries her.
- **6 March 1720.** The {Hungarian} Estates were asked to declare the Archduchess hereditary princess. They answered that they could not, not knowing how the Emperor's other {Estates} stood. The report of a pregnancy is not confirmed by the governess. Many of the {Estates} in {Hungary} seem {well} disposed to the Elector and his house: to be weighed with the greatest caution.
- **9 March 1720.** The assembled {Estates} are to receive {renunciations} and the like; then the same is to be tried in {Hungary}. A prince of Lorraine is nearer to the imperial crown than one of Portugal. Austria, {Hungary} and Bavaria would have to think of the neighbourhood "from the Lech to Eger".

The subject agrees with the archive's title for the volume. The {words} in braces rest on values given here from the context. The key words of the story, *{confessor}*, *{Hungary}*, *{Estates}*, are among them: each fits every place where its number occurs (6, 11 and 9), but none has a syllable or word above it.

## Test

Protocol, copying rule and programs were hashed before the copies were opened; the copies were hashed before any program read them (`verification/GEL-0.txt`, `GEL-1.txt`). Local hashes, no outside time stamp. Each measure was run once.

| | Result | Best of the controls | Required |
|---|---|---|---|
| 1. Published key against the syllables of 1720 | **888 of 909** (0.976) | 0.059 (200 shuffled keys) | 0.80, 60 places |
| 2. Key rebuilt from the syllables only, on images 010 and 047 kept out | **237 of 242** (0.979) | 0.083 (200) | 0.80, 60 places |
| 4. Key completed from the syllables of 1720, frozen, against the syllables of 1725 (Wien 152) | **368 of 388** (0.948) | 0.067 (200) | 0.80, 60 places |
| 3a. Wien 138 without syllables: score of the published key on 390 pairs of neighbours | **-2.468** | -3.117 (5,000) | above every control, 40 pairs |
| 3b. Wien 151: the same on 30 pairs | **-2.559** | -2.672 (5,000); -2.577 with values of equal length | the same, 25 pairs |

- Of the 21 misses of measure 1, 12 are number 137: *he* above the number, *te* in the key (grade B there).
- In measure 2, 27 of 31 places have a number that the published key lacks (0.871; best control 0.161). No bar was set for this figure.
- Measure 4 was added later, under a second protocol (`PROTOCOLE-2.md`, `GEL-3.txt`), written before any image of Wien 152 was opened here. The two copies of Wien 152 agree on all 447 numbers; 399 places have the same syllable in both. Most of the 20 misses are spellings (*dz* for *das*) or endings. **Of the 28 values given from the context, only one occurs there with a syllable: 853 *ohne*, confirmed.** The other 27 stay untested.
- **Measure 3b passes by a thin margin.** It rests on 30 pairs, and it counted dates and sums as numbers, as the program does not tell them apart.
- Without a criterion: the alphabet of `moermann1698` gives 0 of 135 and the key of Madrid 1698 gives 0 of 204.

`MESURE.txt` prints rounded figures; the shares above are cut, not rounded.

Agreement of the two blind copies: 477 numbers of 480 and 479 (2 and 9 March), 243 of 252 and 245 (6 March), 108 of 108 and 109 (Wien 151), 1,318 of 1,327 and 1,324 (pages with syllables).

**Known before the protocol:** the coordinator had seen the published key, #3779 and #3790, all pages on reduced images and seven images of Wien 138 and one of Wien 151 enlarged. The two images kept out were not among these. The copyists had seen none of this. Several of them noted that some pale syllables were read with the help of their neighbours, so the syllables are not fully free of context.

## Key (`key.tsv`)

272 numbers: 156 from #3366 (116 of them confirmed here by a syllable of the time), 78 with a value written above the number at the time, 75 new and 3 corrections (A: at least two places, B: one place, C: the copies differ in the spelling or are in doubt), 11 with a value written above it in 1725 (Wien 152: 81, 108, 162, 216, 763 *Littich*, 853, 864, 873 *Pabst*, 1038, 1050, 1112), and 27 from the context and the alphabetical order (D, no test).

- **Corrections to #3366:** 137 *he* (was *te*), 281 *es* (was *besonds*), 357 *anderer* (was *ande*).
- **Guesses of ours in #3779 and #3790 now confirmed by syllables of the time:** 35, 57, 63, 67, 71, 132, 137, 281, 282, 287, 301, 303, 428, 475, 508, 588, 718, 725, 727, 1061, 1173.
- **Contradicted:** 1165 is written *was*, not *wie*.
- **Open conflicts:** 686 is *Kayserin* on image 104 right, but another word stands above it on 104 left. 1166 is written *wegen*, pale and doubtful, where the draft of 1725 wants *wie*. 107 is *bi* in the key and once *ve* above the number.
- **The knot is an 8**, as decided in #3790. Here the sheet numbers of the 1725 draft run 2 to 7 and then a knot.

## Readings

In `reading/`, words in bold are in cipher. Counted by words (`verification/COMPTES.txt`), every probable or supplied word being a hole:

| Letter | Cipher words | Sure | Probable | Supplied or corrected | Share sure | With the probable ones |
|---|---|---|---|---|---|---|
| 2 March | 116 | 100 | 13 | 3 | 0.862 | 0.974 |
| 6 March | 118 | 91 | 25 | 2 | 0.771 | 0.983 |
| 9 March | 110 | 95 | 13 | 2 | 0.863 | 0.981 |
| together | 344 | 286 | 51 | 7 | 0.831 | 0.979 |

By numbers, the three letters have 709: 652 take a value from #3366 or from a syllable of the time, 57 a value of grade D, none is without value. In Wien 151, of 94 numbers, 62 take a value from #3366 or from a syllable of the time, 9 are grade D and 23 are open. One number that stands for "Ihro Kays. M." counts as three words.

"Sure" means that the value does not come from the context. It does not mean that a person checked the figure on the image.

**Counted again on 28 December 2026: 286 of 344 cipher words sure (0.831), before 282 (0.819).** Words of the time in Wien 156 (`moermann1725b`, `torring1726`) settle two values that rested on the context here: 72 is *ss*, not *s* (grade A: six places for, one against), and 267 is *at* (grade B). Four words leave the braces: *succession* twice, *declaration*, *renuntiationen*. *Vicariat*, in the sentences of Wien 151, also needs 265 and stays in braces. By numbers, four of the 57 places of grade D in the letters, and three of the nine in Wien 151, were 72 or 267. The table shows the new count; the first one stays in `verification/COMPTES.txt`. Frozen key and tests are unchanged. The count of the whole code is in `moermann1726c/verification/whole-code/`.

## Transcription doubts

- 111 (032 left, line 12) - read: 111 *ca*; checked: image, decode; "princess" is wanted after "the Emperor's eldest". Supplied in the reading.
- 131 (035 left, line 15) - read: 17 131 57 220 56, *g-ge-s-te-r*; checked: image, decode; *gröster* is wanted. Supplied.
- 281 (032 right, line 6) - read: *di-s-es succession*; checked: image, decode, both copies; *diser* is wanted.
- 587 (Wien 151, 081 left) - read: 587, a general in #3790; checked: both copies, decode, image not looked at again; 582 *gestorben* is wanted. Supplied.
- 272 (105 left, line 2) - read: 272; checked: image, decode; 277 *en* is wanted.
- The first clear word of 030 right, line 9 - read: "sonnb" and "hanns" in the copies, perhaps "samb"; checked: image, decode of the cipher beside it; open.
- 22 places settled after the measures (`verification/settled-places.tsv`) - read: as in the transcription; checked: image, decode; by the coordinator, who then knew the key.

## Images

Taken from the archive's own viewer at full size, 60 images, one at a time and at least 20 seconds apart, under a declared research name; every request was served. The archive's terms of use (CC0 or Public Domain Mark; cite archive and shelfmark) say nothing on automation. No image is copied here. METS: [Wien 138](https://www.gda.bayern.de/mets/fca2786b-a1eb-49b4-a33f-5951736f4779), [Wien 151](https://www.gda.bayern.de/mets/35dcd321-9c09-4e28-87f7-908607fb888a), [Wien 152](https://www.gda.bayern.de/mets/1cfa14eb-46c9-48d3-850a-3d918b44b007).

## Prior art (25 Dec 2026)

Searched: this repository, its catalogue and leads, pull requests and issues, open and closed (Mörmann, Gesandtschaft Wien, 138, 151, 152): nothing on these volumes. Two web searches: archive finding aids only. **Not consulted in the contributor's work; searched on 26 Dec 2026, see Escalation, print:** DECODE, Cryptiana, printed editions and studies of the Pragmatic Sanction.

## Remaining gaps

- 25 values of grade D (Hungarn, Landstände, Beichtvatter ...) - blocker: workable; more pages of Wien 138 with syllables above the numbers may confirm them.
- Persons 1082, 1083 and 386, court 1065, and 827 - blocker: open-codes; none of them occurs in the rescripts of Wien 152 copied here.
- The rest of Wien 138 (images 038-044, 049-057, 069-102, 106-285), among it a long letter of 6 April 1720 - blocker: workable; not transcribed.
- The clear text of the 1725 draft around the copied lines - blocker: workable; not transcribed.
- The dispatches as received in Munich - blocker: needs-physical-access; not online.
- Printed studies not seen (Rosenlehner 1906, Braubach, Hüttl) - blocker: workable; Rosenlehner used originals received in Munich and may give parts of these texts.

## Escalation

- [x] siblings: same code as `mirandola1723` (1723) and, in open pull requests, `moermann1723` and `moermann1720`.
- [ ] clear-pages: not finished, the volume was seen only in part. syllables of the time on images 008-010, 015-022, 045-047 and 103-104 of Wien 138 and on five of Wien 152, all copied twice.
- [x] known-keys: `mirandola1723` fits; `moermann1698` and Madrid 1698 do not.
- [x] print: 26 Dec 2026. DECODE public search (Mörmann, Moermann, Törring, Gesandtschaft Wien, Max Emanuel, Karl Albrecht and others), Tomokiyo's Cryptiana (German page, Habsburg page, code index; the other pages not one by one) and the AI register of HCPortal: nothing on these letters. For 1720 nothing in print was found. Not seen: Rosenlehner's article "München und Wien 1725–1726" (*Forschungen zur Geschichte Bayerns* 14, 1906), Braubach's *Prinz Eugen*, Hüttl's *Max Emanuel*.
- [x] key-rebuild: from the syllables, tested on two images kept out and on Wien 152.
- [ ] retry: a second pass on the clear words in doubt.

## Files

`transcription/` (settled from two copies; hashed in `GEL-2.txt` before the final decoding, but the coordinator had already decoded the copies when settling the doubtful places), `decryption/` (unedited output of the key), `key.tsv`, `reading/` (German and English), `verification/` (protocol and copying rule in French, hashes, two blind copies of every page, settled places, programs, results). The programs expect the copies in `copies/` and need the letter model text (*Simplicissimus*, Project Gutenberg 55171), which is not included.
