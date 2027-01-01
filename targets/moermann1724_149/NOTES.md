# Vienna, December 1723 and January 1724 (BayHStA, Gesandtschaft Wien 149): the Prince of Lorraine and the Emperor's daughter, in the key of `mirandola1723`, two drafts read in part

Status: in progress; read in part. No page yet: the rest of the volume must first be searched for pages with words written above the numbers. Two whole drafts, 186 cipher words: 154 sure, 15 probable, 15 supplied, 2 open.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 149, *Verschiedene Korrespondenzen Mörmanns*, https://www.gda.bayern.de/mets/70d0d49e-67b0-4255-9914-ac29f168522d. The archive's list dates the volume 1724; the drafts seen run from 16 October 1723 to 6 September 1724.

| Images | Date (in the text) | What |
|---|---|---|
| 111 and 112 | Vienna, 24 December 1723 | whole draft to the Elector, 2 pages, and a postscript in clear |
| 104 to 106 | Vienna, 5 January 1724 | whole draft to the Elector, 5 pages |

**Writer.** The drafts are not signed. In that of 5 January the writer says *kan Moermann noch nit wisen* (805, a value of the sibling folders) where he speaks of himself: he is Franz Hannibal von Mörmann, the Bavarian envoy.

**Is there a clear text of the time?** None above the numbers. The dispatches received in Munich were not seen.

## What they say

An envoy's report of talks, not established facts. Words in {braces} rest on context.

- **24 December.** The Emperor's {confessor} says that lodging the Prince of Lorraine at court, with a German household, is in effect a public declaration that the Emperor means to marry his elder daughter to him. Starhemberg too had not thought that the Emperor would go so far already. Sinzendorff brought it about. What Eugene and an unnamed person (1115) think is not known. The Prince could have stayed for now in [Silesia] or Lorraine.
- **5 January.** Sinzendorff is {very} mortified: the inspection over the Prince went to the {chief court marshal}, Count [Cobenzl]. He will have nothing more to do with the education.
- The cavaliers who are to serve beside Baron Neiberg are not yet named. The Emperor wanted the Prince taught law, but he does not know Latin well enough; his {confessor}, from German Lorraine, must first teach him. The Emperor has ordered care that he should not fall into the ‹675› of women.
- The Marquis de Craon will travel through Munich. The writer doubts that he will raise the matter of the Prince there.

**Who they are (our analysis, not checked in printed works).** The Prince is Francis Stephen of Lorraine and the elder daughter Maria Theresa; *Neiberg* is probably Wilhelm Reinhard von Neipperg.

## A clear draft that agrees

The draft of 18 December 1723 (images 107 and 108), in clear at these places, was looked at after the test. It says that the Emperor has given his *Obristen Hoffmarchal Grafen von Kobenzl* the *inspection* over the Prince, that the German household will have three *Cavaliers*, the first the *Baron von Neuberg*, and that the other two are *annoch nit benambset*. The cipher of 5 January gives *die inspection*, *cowenzze*, *Neiberg*, *zwa cavaliers* and *benambset*. This supports the key and the new value 858. The draft of 8 December names Teschen in Silesia as a place where the Prince had been expected to go, which supports [Silesia].

## Test

Protocol, keys, programs and image strips were hashed before the copies, the copies before the one run (local hashes only). The score is that of a German letter model where two neighbouring numbers meet.

| Test | Numbers with a value | Pairs | Score | Best of 200 shuffled | 200, equal length | |
|---|---|---|---|---|---|---|
| 1. **`mirandola1723` alone**, grades A and B, both drafts | 296 of 391 | 184 | **-2.511** | -3.092 | -3.318 | passed |
| 2. `moermann1726e` without grade D, both drafts | 363 of 391 | 286 | **-2.526** | -3.294 | -3.600 | passed |
| the same, 24 December alone, for information | 91 of 99 | 70 | -2.586 | -3.143 | -3.286 | passed |
| the same, 5 January alone, for information | 272 of 292 | 216 | -2.507 | -3.272 | -3.628 | passed |

The counts include a few dates copied as numbers. None of 5,000 shuffled keys comes near (best -2.988 for test 1). With a French model test 2 gives -2.881.

**Known before the test.** The coordinator had seen small images of all pages, with the clear words around the numbers (Marquis de Craon, the hereditary Prince of Lorraine). No number had been deciphered.

The two copies give a common reading for every cipher number; a few carried a question mark in one of them. The places settled on the image are in `verification/settled-places.tsv`; the coordinator then knew the key.

## Counts

| Draft | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| 24 December 1723 | 55 | 47 | 4 | 3 | 1 | 0.854 | 0.927 |
| 5 January 1724 | 131 | 107 | 11 | 12 | 1 | 0.816 | 0.900 |

"Sure" means that every number has a value of the sibling folders outside grade D and that the word is whole. Shares are cut, not rounded. No name is counted that rests on the context alone.

- **Probable** (grade D): 385 *beichtvatter* (7 times), 433 *cammerherr* (2), 858 *obristhofmarschall*, 1033 *selbem*, 1031 *sehr*, 782 *meinung*, 356 *aller*, 1123 *underthenigst*.
- **Supplied:** listed at the head of each reading. 180 *pi* for 118 *de* and 207 *se* for 232 *we* look like slips of the writer; the numbers are plain on the image.
- **Open:** 1115, a person named beside Eugene, perhaps Trautson; 675, *in die ... der weiber*, perhaps *inclination*.
- **481** has *dieselbe* in the key, but twice the sentence wants a dative, here *demselben*. `moermann1724` met the same with *derselben*. The value is left unchanged.
- **Doubtful sense:** *guete leit zugeben*, taken as "to give good people"; *beichtvatter* is the Emperor's confessor in most places, but the Prince's where Latin is taught.

**Second reader.** Another agent read the settled numbers with the key, without our reading and without the new values (`verification/second_reader.txt`). It found the same names. For 858, 433 and 1033 it proposed *obersthofmarschall*, *cammerer* or *cammerherr*, and *selben*; for 1115 Trautson, with little confidence. After its remarks we left 675 open and counted *das* and *gesandten* as supplied. It counts *bedienen* and *zwa* as sure; we do not.

## Key (`key.tsv`)

The 407 numbers of `moermann1726e` (PR #4033), two of `moermann1724` (PR #4070: 551, 782) and three new ones, 433, 858 and 1033, all five from the context and grade D. The last column but one counts the places in these two drafts. `verification/key-frozen.tsv` is the copy that was hashed.

**Values carried over on 28 December 2026.** 72 is *ss*, grade A (`moermann1725b`, PR #4510); 386 *Buol*, grade B (the same); 558 *frau*, grade A (`moermann1726d`, PR #4433). Only 72 stands here, once, in a word that was already sure, now *wissen*; no count changes.

**29 December 2026.** 102 is *z*, 825 *niemahl* and 857 *obrist Camerer*, all grade B. One person, Brice Dudout, matched the letters written above these numbers to sample letters, without seeing the reading (`moermann1726d/verification/signs-dec29/`; four of five controls right). Only 102 stands here, once, in *Cobenzl*, a word that is supplied in any case; no count changes.

## Prior work

- In this repository: `mirandola1723` (key, PR #3366) and the folders of the same code from 1719 to 1726. A search of files, issues and pull requests found nothing on Wien 149.
- **Not consulted in the contributor's work; searched on 26 Dec 2026, see Escalation, print:** DECODE, Cryptiana, printed works on the Lorraine marriage.

## What remains

- 25 January 1724 (images 113 to 122), long and mostly in cipher, on the same affair.
- Prague, 16 October 1723 (images 123 to 126), mostly in cipher; another draft of the same date starts on image 127.
- Shorter passages on 8 and 18 December 1723, 11 January, 1 August and 6 September 1724.

## Transcription doubts

Taken from the lists of settled places under `verification/`; the key was known when they were settled.

- 70 (105 left, line 1) - read: *r* in *Neiberg*; checked: image, decode; written over another figure.
- 203 (111 right, line 12) - read: *ro* before *khomme*; checked: image, decode; a plain zero, 283 in one copy.

## Remaining gaps

- 1115 (24 December) and 675 (5 January) - blocker: workable; 675 comes back in the draft of 25 January 1724.
- Values given from the context (beichtvatter, cammerherr, obristhofmarschall, selbem and others) - blocker: workable; other letters with words above the numbers may confirm them.
- The other cipher drafts of Wien 149 - blocker: workable; not transcribed, listed under "What remains".
- Dispatches as received in Munich - blocker: needs-physical-access; not seen.
- Printed studies not seen (Rosenlehner 1906, Braubach, Hüttl) - blocker: workable; Rosenlehner used originals received in Munich and may give parts of these texts.

## Escalation

- [x] siblings: the other folders of this code in the Vienna legation, 1719 to 1726.
- [ ] clear-pages: not finished, the volume was seen only in part. the clear draft of 18 December 1723 agrees; the rest of the volume seen only in part, on small images.
- [x] known-keys: the key of `mirandola1723` and its later extensions fit.
- [x] print: 26 Dec 2026. DECODE public search (Mörmann, Moermann, Törring, Gesandtschaft Wien, Max Emanuel, Karl Albrecht and others), Tomokiyo's Cryptiana (German page, Habsburg page, code index; the other pages not one by one) and the AI register of HCPortal: nothing on these letters. Nothing in print was found on these two drafts. Not seen: Rosenlehner's article "München und Wien 1725–1726" (*Forschungen zur Geschichte Bayerns* 14, 1906), Braubach's *Prinz Eugen*, Hüttl's *Max Emanuel*.
- [x] key-rebuild: three values added from the context.
- [ ] retry: open numbers and doubtful clear words not tried again.
