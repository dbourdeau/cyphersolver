# Coenraad van Beuningen to Johan de Witt, 2 December 1653 (Nationaal Archief 3.01.17, inv. 2011)

Status: read in part (contributed by Chen-Yu Chu, issue #1206, recorded 5 Dec 2026). 438 of 464 cipher words over thirty-nine letters (94.4%), 31 of them read

30 December 2026: the letters of 22 February 1653 (25 of 27) and 20 March 1654 (12 of 13) set to read by the short-text floor: at most 2 holes in a text under 40 cipher words.

Three lines of number cipher in a letter of Coenraad van Beuningen, Dutch envoy in Sweden, to Johan de Witt, Uppsala,
2 December 1653, with two short comparison passages from letters of 18 October and 16 December 1653. The reading, the
table and the transcription are the contributor's; the review rebuilt the decode from them (`decode.py`) and did not
see an image.

## The document

- **Shelfmark.** Nationaal Archief (The Hague), Archief Johan de Witt, 3.01.17, inv. 2011. Main passage: digital image
  0058 (2 Dec 1653, Uppsala). Comparison passages: image 0041 (18 Oct 1653, Stockholm) and image 0063 (16 Dec 1653,
  Uppsala). The letters are printed in *Brieven geschreven ende gewisselt tusschen den heer Johan de Witt ... en de
  gevolmaghtigden van den staedt der Vereenighde Nederlanden*, deel 5 (1725), pp. 277, 251 and 282 (archive.org
  `brievengeschreve05witt`); the edition prints runs of dots where the manuscript is in cipher, so it carries no
  plaintext of the cipher words.
- **Images.** Not seen in the review: `nationaalarchief.nl` and `archive.org` refused the connection from the review
  environment (HTTP 403 through the proxy). Everything below about the images is the contributor's statement.
- **Language and subject.** Dutch; the letter discusses negotiations with Poland and the likely reaction in Sweden.

## The system and the key

Number groups for single letters (several homophones for the vowels and the common consonants), colons between
enciphered words, and a few three-digit groups for whole words (113 Nederlandt, 127 Denemarcken, 134 Sweden, 144
Polen, 157 Engeland, 170 Vranckrijck). `key.tsv` has 57 groups with their tier:

- **earlier table**: values set from the interlinear readings of letters of 1653 in inv. 2010 (the contributor's
  "earlier table", 19 of the 30 positions of the 2 Dec passage);
- **other letters**: values taken from glosses in the 31 May 1653 postscript (144 = Polen, matched with p. 160 of the
  edition; 49 = r from "contract"), the 4 Oct 1653 letter (Bibliotheecq, cabinet, onlustich, was) and an earlier letter
  (36 = m from "commodi"): 7 of the 30 positions;
- **proposed**: 4, 5, 20, 21, 32, 46, 55, 57, 58, proposed by the contributor in these passages; 4 of the 30 positions
  of the 2 Dec passage (4, 55, 57, 58). Each is fixed by the word it stands in, so it cannot test the reading.

The contributor also notes that 22 in "onlustich" aligns with c where the earlier table gives g, and that the u/v value
of 57 is a normalization of a French loanword.

## Reading

`decode.py` rebuilds the three passages from `key.tsv` and `transcription.txt` (`decode_output.txt`):

| Passage | Groups | Decode |
|---|---|---|
| 2 Dec, image 0058, line 1 | `4,34,33,27,7,37,11,29,15: 35,17,52: 144:` | alliancie met Polen |
| 2 Dec, line 2 | `13,7,52: 48,63,11,31:` | dat Rijck |
| 2 Dec, line 3 | `39,55,57,17,49,52,58,49,15: {soude by} 134:` | ouverture {soude by} Sweden |
| 18 Oct, image 0041 | `37,27,15,52: 16,17,37: 9,17,46,55,6,18,36: {tot} 5,20,21,7,29,48,17,50` | niet een bequaem {tot} affaires |
| 16 Dec, image 0063 (manuscript) | `144 ... 50,15,17,49: 46,54,7,34,63,11,32: 52,17: 22,7,17,38:` | Polen ... seer qvalijck te gaen |
| 16 Dec (1725 edition) | the same, 54 as in the manuscript | Polen ... seer qvalijck te gaen |

Contributor's reading (his spelling, lightly regularized): "De handelinge van eenige [alliancie met Polen] is seer
bedenkelyck, sonderlinge in desen tydt. [Dat Rijck] is in quaedt postuur tegenwoordigh, ende de minste [?ouverture]
soude by [Sweden] byster qualyck opgenomen werden"; in English, negotiating any alliance with Poland calls for great
caution; that kingdom is in a poor position, and the slightest overture would be received very badly by Sweden. The
18 Oct phrase is "no one fit for public business"; the 16 Dec phrase is "seer qualijck te gaen" (going very badly).
The text around the cipher is the contributor's restoration from the edition; it was not checked here.

**Counts.** The 2 Dec passage has 30 groups (checked by `decode.py`: 19 earlier table, 7 other letters, 4 proposed) and 7
cipher words: *alliancie, met, Polen, dat, Rijck, ouverture, Sweden*. Under the 19 Nov rule five are sure (every value from
a gloss or a word code); *alliancie* (4) and *ouverture* (55, 57, 58) contain proposed values and count as probable.
5 of 7 = 71.4%, so the class is **read in part**, below the 95% bar. The comparison passages are not counted.

**Spelling of qualijck.** The manuscript's second group is 54 (v), as in the edition, on the full-size scan (issue #1907,
two AI readers; the contributor first read it as 59 (w)); with the table the literal form is *qv-*. The contributor takes
it for *qu-* (55/58 = u); the last group is read 32 in the manuscript with 82 possible. Not decided here.

## Letter of 10 May 1653, Stockholm (inv. 2010, view 33): added 25 Dec 2026

A fourth passage, read with `key.tsv` **unchanged**. Contributed by Brice Dudout with Claude agents.

**The letter is in print.** *Brieven ... Johan de Witt ... en de gevolmaghtigden*, deel 5 (1725), p. 141, prints most of the
passage in clear without marking it as cipher (archive.org `brievengeschreve05witt`, OCR text; the page image was not
seen). What the print reads at the place:

> welcke sy van hier souden konnen trecken. Want 't geen ick aengaende de saeken van Denemarcken, ende het beswaerlyck
> ende langhsaem inkomen van de Schattingen op den Ryksdag geconsenteert overgeschreven hebbe, is volkomen seeker.

(OCR errors corrected by eye.) The manuscript has 71 cipher groups here (`transcription.txt`, `decode_output.txt`):

| Groups | Table gives | Reading | 1725 print |
|---|---|---|---|
| 26 | waertoe ?il en macht onbreeckt | waertoe {w}il en macht onbreeckt | **absent** |
| 15 | schaersheijt, gelt | schaersheyt van gelt | **saeken van Denemarcken** |
| 30 | rijxdagh, geconsenteert, geschreven | the same | Ryksdag, geconsenteert, overgeschreven |

With the print around it: *... souden konnen trecken, waertoe wil en macht onbreeckt. Want 't geen ick aengaende de
schaersheyt van gelt ende het beswaerlyck ende lancksaem inkomen vande schattinge op de rijxdagh geconsenteert heb
geschreven, is volkomen seecker.* In English: ... could draw from here, for which both the will and the means are lacking.
What I have written about the shortage of money and the difficult, slow collection of the taxes granted at the Diet is
entirely certain.

**Counts.** 10 cipher words: 7 sure (*en, macht, onbreeckt, gelt, rijxdagh, geconsenteert, geschreven*), 3 probable, none unread: 7 of 10 = 70%,
with the 3 probable words counted as holes. Under the read bar, so this letter counts as decoded, not read. No group of the seven sure words has a proposed value.
- **Full-size scan (25 Dec 2026, AI review for the maintainers, not a person).** The copies were made from a 2000 px view. On the archive's
  5000 px image the 4 of the blotted fourth group shows through the blot, so it is 49 (r), and the group first read 33 in *onbreeckt* is 31 (k)
  with its comma run into the figure. The unchanged table then gives *onbreeckt*; the count was 6 of 10 before.
- *waertoe*: still not a sure word: its second group is 5 = a, a value the table marks as proposed (from *affaires*, 18 Oct).
- *wil*: 60 is clear on the scan but not in the table (59 is w); the value is not added to `key.tsv`.
- *schaersheyt*: uses 4 = a, a value the table marks as proposed. This word is an occurrence outside the passages from
  which 4 was proposed.

**What checks the table.** The three words of the last row (30 groups) agree with the clear words printed in 1725. The
contributor's issue does not cite p. 141. No shuffled-key control and no held-out protocol were run.

**Method.** Two AI agents transcribed crops of a 2000 px view without the key, the edition or each other's copy. Both
found 71 groups. They differed on 13/17 (line 1) and 48/28 (line 4), settled by a third look at an enlargement (17, 48).
No person checked the image. Images are not committed.

**Prior art checked (25 Dec 2026).** This repository (targets, ledger, issues and pull requests searched for Beuningen,
Witt and the date): nothing on this letter found. Not consulted: Fruin and Japikse, *Brieven van/aan Johan de Witt*
(1906-1922); DECODE.

## Two letters of January 1654 (vol. V pp. 291 and 294): added 25 Dec 2026

Found by warrofua, with Anthropic Claude (issue #3756, CC BY 4.0 by the statement in issues #3719 and #3726), in the edition of 1725, which prints the
numbers bare. Read with `key.tsv` **unchanged**. The numbers were compared with the page images in the review: no difference.

| Letter | Groups | Table gives | Reading |
|---|---|---|---|
| Uppsala, 9 January 1654, p. 291 | `7,33,34,28,7,37,52,27,15 {met} 144` | alliantie {met} Polen | the same |
| Uppsala, 16 January 1654, p. 294 | `5,34,33,28,8,38,12,29,19,36,15,52,144` | alli?ncie met Polen | alli[a]ncie met Polen |

> Ick kan niet naelaeten te seggen, dat ick met bekommernisse ben over 't handelen van **alliantie** met **Polen** in desen tydt, dat Ryck is tegenwoordig
> soo gesteldt ende gelegen, dat ick niet weet, wat voordeel met het selve is te doen

I cannot but say that I am uneasy about treating of an **alliance** with **Poland** at this time; that kingdom is now in such a state that I do not know what
advantage there is in it.

> Ick verneem gaerne, dat omtrent de **alli[a]ncie met Polen** langhsaem gegaen wordt

I am glad to hear that they are going slowly about the **alliance with Poland**.

**Counts.** 9 January: 2 of 2 cipher words, every value from a gloss. 16 January: 2 of 3; *alli[a]ncie* has 5 = a, a proposed value, and 8, which is not in the
table (8 = a would fit beside 6 and 7). *alliantie* of 9 January is an independent support for *alliancie* of 2 December.

**The same table in print.** Issue #3730 quotes a table which R. Fruin printed in 1906 (Brieven van Johan de Witt I, p. 72) for the letters between De Witt and Beverningk.
It has the same value for every one of the 51 letter numbers of `key.tsv`, the proposed ones included, and gives 1-8 = a and 60 = w (targets/beverningk1653). We have not
seen Fruin's page. If it is confirmed, the values marked "proposed" here have a source and the counts of all the letters can be raised.

## Supplement of 25 December 2026: 13 letters from `3.01.17 inv. 2` (1653), `inv. 2012` (20 March 1654), and `inv. 1531` (Nanningh Keyser, 25 January 1653)

Thirteen bare-on-manuscript letters in this same 1653–1654 cipher (133 of 156 bare cipher words read strictly from the key, 85.3%; 117 strictly new vs print) cover secret Anglo-Dutch peace channels through Doolman (`1653-03-17b`, `04-07`, `04-14`), Beverningk's report of Cromwell being offered either the crown or a perpetual dictatorship and Spain's offer to Parliament to break with the Republic (`1653-07-22`), Polish alliance talks (`1653-11-18`, `1654-03-20`), naval shortages and fleet orders (`1653-08-19`, `09-02`), Vice-Admiral Hendrick Gerritsoon (`1653-03-17a`), and Nanningh Keyser's Baltic naval-stores blockade before the Elbe (`1653-01-25`, *de elue*). Contributed by Craig Vander Galien with AI agents. Craig Vander Galien checked eleven disputed signs by eye, blind, with four hidden control signs. The rest of the figures and readings were checked only by AI models (internal). All existing files in this folder by Chen-Yu Chu, Andrew Beling, Brice Dudout, and warrofua remain untouched; new files live in [supplement_2026-12-25/](supplement_2026-12-25/README.md).

- **Proposed values anchored by direct glosses (`supplement_2026-12-25/key_1653_1654.tsv`):** Contemporary glosses in `inv. 2010–2012`, Boreel `1832:0027R–0030L`, Keyser `1530:0011R–0019R`, and De Witt `2:0077R` confirm `4, 5, 8, 20, 21, 32, 46, 55, 57, 58, 60` plus `285 = Ambassadeur` (4×), `289 = Resident / minister` (5×), and `190 = de Coninck van Spagnien` (1× single gloss on `1530:0019R`). Five values (`46, 58, 60, 289, 190`) were added from contemporary glosses after the bare `inv. 2` passages were seen (`46, 58, 60` were already in Fruin 1906 p. 72).
- **Counts across the 13 letters (`133/156`, 85.3%):** Five complete (`100%`): `1653-01-25` (Nanningh Keyser, `2/2`, corroborated bare on `1.01.02 inv. 8464:0200R`), `1653-03-17b` (`7/7`), `1653-08-19` (`3/3`), `1653-11-18` (`8/8`, 3 strictly new), `1653-03-17a` (`12/12`, lifted from `10/12` after blind eye check confirmed `w08` ends in `33` and `w10` has `26`). Eight partial: `1654-03-20` (`12/13`, `133` open), `1653-04-14` (`24/28`), `1653-04-07` (`27/32`, `w25 = rhitmr` confirmed uncancelled by blind eye check), `1653-03-31` (`5/6`, `inv. 2:0094R–0095R`), `1653-02-16` (`4/5`), `1653-09-02` (`13/17`, open `321–334`), `1653-03-24` (`4/6`), and `1653-07-22` (`12/17`, lifted from `11/17` after blind eye check confirmed `w12` ends in `19` -> *nieuwe*).
- **Clear-copy audit & checks:** No clear copy found in digitized `1.01.02 inv. 8464, 8478, 8474, 8472, 8483, 8484, 8487, 11890`; `3.01.04.01 inv. 1377, 2999`, `1.10.110 inv. 64–65`, and `1.01.02 inv. 12589.71, 12586.41, 12586.38, 7174–7175, 7249, 11121` not checkable online. `docs/_replay.py beuningen1653 --check` reproduces all 13 supplement letters (`0` unmarked); `docs/_validate.py beuningen1653 --write` passes (`714` read tokens).

## Nineteen letters of Keyser and Van Beuningen, 1652-1653: added 26 Dec 2026

Contributed by ajbeling with AI agents. Nanningh Keyser wrote from Copenhagen (15 letters), Coenraad van Beuningen from Stockholm (4), during the first war with England. The cipher is the one of this folder. Files: `keyser_1652_1653/`.

**249 of 250 cipher words are read (99.6%)**, every number from the key; 234 (93.6%) from one copy of the letter alone, 15 with a doubtful figure that a second copy or the original settles (`doubts.tsv`). The one open code is **109**, in "stift van 109" (12 December 1652). It stands between 108 *Lubeck* and 110 *Hamburch*, so it may be *Bremen*, a bishopric then in Swedish hands. That is a guess and is not counted.

| Date | Writer | Copy transcribed | Read | With a gloss of the time |
|---|---|---|---:|---:|
| September-October 1652 | Van Beuningen, Stockholm | 1.01.02 inv. 8478 scan 32 | 8/8 | 0 |
| autumn 1652 | Van Beuningen, Stockholm | 1.01.02 inv. 8478 scan 34 | 16/16 | 0 |
| 19 October 1652 | Keyser, Copenhagen | 1.01.02 inv. 8464 scan 94 | 25/25 | 25 |
| 26 October 1652 | Van Beuningen, Stockholm | 1.01.02 inv. 8478 scan 58 | 21/21 | 0 |
| 7 December 1652 | Keyser, Copenhagen | 1.01.02 inv. 8464 scans 158-159 | 9/9 | 8 |
| 12 December 1652 | Keyser, Copenhagen | 1.01.02 inv. 8464 scan 162 | 34/35 | 0 |
| 21 December 1652 | Keyser, Copenhagen | 1.01.02 inv. 8464 scan 170 | 34/34 | 0 |
| 23 December 1652 | Keyser, Copenhagen | 1.01.02 inv. 8464 scan 175 | 8/8 | 0 |
| 4 January 1653 | Van Beuningen, Stockholm | 1.01.02 inv. 8478 scans 82-83 | 11/11 | 0 |
| 23 January 1653 | Keyser, Copenhagen | 1.01.02 inv. 8464 scan 199 | 4/4 | 0 |
| 25 January 1653 | Keyser, Copenhagen | 1.01.02 inv. 8464 scan 200 | 5/5 | 5 |
| 30 January 1653 | Keyser, Copenhagen | 1.01.02 inv. 8464 scan 201 | 2/2 | 0 |
| 1 February 1653 | Keyser, Copenhagen | 1.01.02 inv. 8464 scans 202-203 | 10/10 | 9 |
| 6 February 1653 | Keyser, Copenhagen | 1.01.02 inv. 8464 scan 205 | 1/1 | 0 |
| 8 February 1653 | Keyser, Copenhagen | 1.01.02 inv. 8464 scans 212-213 | 24/24 | 23 |
| 16 August 1653 | Keyser, Copenhagen | 3.01.17 inv. 1531 scan 38 right | 4/4 | 0 |
| 23 August 1653 (date of the parallel letter) | Keyser, Copenhagen | 1.01.02 inv. 8475 scans 31-32 | 5/5 | 0 |
| 30 August 1653 | Keyser, Copenhagen | 1.01.02 inv. 8474 scan 27 | 17/17 | 17 |
| 4 October 1653 | Keyser, Copenhagen | 1.01.02 inv. 8474 scan 59 | 11/11 | 11 |

- **What was known at the time.** Seven of the letters have glosses in one of their copies, over 98 of the 250 words. For these this is a confirmed transcription. The other twelve have no gloss that we know of; their 149 words (148 read) are read here for the first time as far as we know.
- **The edition of 1725.** *Brieven ... Johan de Witt*, deel 5 prints the letters to and from De Witt; ten of the twelve are addressed to others, and two of Keyser (23 December 1652, 30 January 1653) have no address noted. Van Beuningen's four: the two undated letters address the States General (*u Ho: Mo:*), and the register (inv. 8478 scan 58) says that the letter of 26 October 1652 went to the States General and the States of Holland, and to Amsterdam without the passage in cipher. His letters to De Witt of 5, 12, 19 and 26 October 1652 (3.01.17 inv. 2009 scans 11-18) and 4 January 1653 (inv. 2010 scan 1) are other letters, in another cipher, and do not have these passages; in the first he says that he had not written since he left German soil. Keyser's six of 12, 21 and 23 December 1652, 23 and 30 January and 6 February 1653: Early Modern Letters Online (Oxford) lists no letter from him to De Witt before 11 May 1653. Keyser's two of 16 and 23 August 1653 are addressed to the States, but it lists a letter to De Witt of each date, printed on pp. 359-360 and 364-365. The page images (Google Books, opened 26 December 2026) show two other letters, private ones to De Witt, printed without a gap or dots; neither has our passages.
- **Key.** The letters and most codes are Craig Vander Galien's table `supplement_2026-12-25/key_1653_1654.tsv` unchanged, which extends Chen-Yu Chu's; R. Fruin printed the alphabet in 1906. **13 word codes are added** (`key_additions.tsv`), each from a gloss of the time: 97, 108, 110, 117, 128, 129, 131, 132, 133, 137, 138, 140, 163. 133 is *de Sont* in Denmark; it stays open in the letter of 20 March 1654, where it does not fit.
- **135 in one place.** On 25 January 1653 the original has 135 with the gloss *Sweden*; the code otherwise means the Queen of Sweden. The reading follows the gloss. Apart from this and spelling, the key gives what the glosses give.
- **The first paragraph of 25 January 1653** (*de Elve*, 2 words) is in the supplement already and is not counted again.
- **A new passage** turned up in 3.01.17 inv. 1531 scan 38 right, 16 August 1653: *ordinaris wech van Fehril*. We take Fehril for Fair Isle, north of Scotland. The same volume, scan 40 right, dates the text of inv. 8475 scan 31 to 23 August 1653.
- **Checks.** Every passage was copied by two AI agents, the second without the first copy or the key; differences were settled on the image or a second copy. No person has checked the images. `python3 targets/beuningen1653/keyser_1652_1653/decode.py` rebuilds the decode and the counts.
- **Counts of the folder.** 16 of 22, 133 of 156 and 249 of 250: together 398 of 428 (93.0%).

## The six words with proposed values, recounted 27 Dec 2026

By Brice Dudout, with AI agents. Six words of the first four letters were holes because they hold a letter value that `key.tsv` marks
as proposed or does not have: *alliancie* and *ouverture* (2 December 1653), *waertoe, wil* and *schaersheyt* (10 May 1653),
*alliancie* (16 January 1654). Craig Vander Galien's table of 25 December gives a direct gloss of the time for each of these values
(4, 5, 8, 55, 57, 58, 60), found in other letters. With them the key gives the six words, with no letter supplied.
`recount_2026-12-27/decode_glossed.py` uses the glossed values only; `output.txt` shows the words and the gloss behind each value.

- **Counts.** The four letters: 16 to **22 of 22**. The folder: 22 + 133 + 249 = **404 of 428 (94.4%)**; 95% needs 407.
- 58 and 60 rest on one gloss each (Keyser, inv. 1530 scan 15; Boreel, inv. 1832 scan 27). We did not look at the glosses again: this
  recount trusts the supplement. The counts in the sections above are those of their dates.
- `key.tsv`, `decode_output.txt` and the state and grade of each letter are left as they are; the state is for the maintainers.
- **What is left:** 24 words: most are hidden in a fold of the volume; the others are a blot, two slips of the pen and the codes without a known value (see Remaining gaps).
- **Fruin's page was not found.** We looked on archive.org on 27 December 2026 for *Brieven van Johan de Witt* I (1906), where p. 72 prints
  the alphabet. The only item with this title (`brievenvanjohand00witt`) is Japikse's selection of 1919, which has no table; the two
  volumes of *Werken* dated 1906 and 1907 are other works.


## Three passages of 1653-1654 on Christina's resignation of the crown: added 28 Dec 2026

By Brice Dudout, with Claude agents. Three passages in number cipher without a gloss in these copies, read with the table of this folder
(`supplement_2026-12-25/key_1653_1654.tsv`, Craig Vander Galien's, which extends Chen-Yu Chu's) **unchanged**; we add no value to it. Files in
[states_holland_1653_1654/](states_holland_1653_1654/): `transcription.txt`, `decode.py`, `decryption.txt`, `reading.md`. We reproduce no image: shelfmark and view only.

| Letter | Shelfmark | Numbers | Words sure | State we propose |
|---|---|---:|---:|---|
| Stockholm, 22 February 1653, "Mijn Heer" | 3.01.17 inv. 2007, view 23 right | 142 | 25 of 27 (92.6%; 24 before 30 December 2026) | read |
| Uppsala, 9 January 1654, States of Holland | 3.01.17 inv. 2008, view 13 left | 21 | 5 of 5 | read |
| undated, received 11 February 1654, States of Holland | 3.01.17 inv. 2008, view 28 right | 22 | 4 of 4 | read |

- **Reading.** In 1653 the Queen says that nothing in the Dutch state is secret, that she could show Van Beuningen a copy of his most secret letters, and that he is
  suborning her admirals and naval officers. In January 1654 she means to convoke the estates of the realm or their chief members to resign the crown (*om de croon te
  resigneren*); in February the councillors are summoned about the *resignatie van haer croon*.
- **Count.** 33 of 36 words sure (91.7%). The three not counted: *zeeofficiren* (65 = z has only its place in the alphabet), *haee* for *haer* (the figure is a clear 18),
  *ken* where the sentence asks for *kent*. With 65 admitted as in the usual count of this folder, 25 of 27 for 1653.
- **Test.** The rule and the scoring script were fixed and hashed before the run, and none of the three passages was used to build the table. Sure words: 33 of 36 against a bar
  of 85%. Share of letter words found in a Dutch word list that takes nothing from this folder: 0.800; the best of 400 shuffled tables (200 with values shuffled, 200 with
  whole letter blocks shuffled) 0.343; margin 0.457, bar 0.30. Test passed.
- **Limits.** The criterion of sure words is not blind: we had seen the table and the images before we wrote the rule, and we judged ourselves whether a word fits.
  No person has checked the images. The second copy of the numbers was made by an agent without the key; no number differs, but it is one more AI reading. The clear
  text around the cipher was read quickly. The 1653 letter is read in part only.
- **Not consulted:** the 1725 *Brieven* (vol. V), Fruin and Japikse, DECODE, the States General registers (1.01.02), where a second copy with a gloss may exist. We found no
  reading of these passages in this repository, its pull requests or its issues (by name, shelfmark and date).
- **The folder's count.** With the 36 words, 404 of 428 becomes 437 of 464 (94.2%), counted as in the sections above (sure words only); 95% needs 441. `key.tsv`, the state
  and the grade of each letter are for the maintainers.

### 30 December 2026: *zeeofficiren* counted in the letter of 22 February 1653

We had left *zeeofficiren* (65,15,18,39,20,21,27,11,27,48,17,38) out of the count because 65 = z has no gloss. The folder already counts the same two values elsewhere:
65 in *oost zee* (`40,50,52; 65,15,16`, Van Beuningen from Stockholm, 26 October 1652) and 66 in *zont* (`66,39,37,52`, 4 January 1653), both in
`keyser_1652_1653/`. We count it here in the same way.

| count of the letter of 22 February 1653 | words |
|---|---|
| only values with a gloss of the time | 24 of 27 (88.9%) |
| with 65 = z, as in the rest of the folder | **25 of 27** (92.6%) |

- Two holes stay: *haee* (a clear 18 where *haer* needs 48) and *ken* (for *kent*). The sense gives them, not the numbers.
- The value 65 = z rests on the order of the alphabet after 64 = y and on these two words in the same correspondence. No gloss of it is known, and no clear copy of this letter.
- The folder's count goes from 437 to 438 of 464 (94.4%). `decode.py` in `states_holland_1653_1654/` still prints the strict count.

## Prior art

None found by the contributor in this repository's ledger, leads or the public issues and PRs; other Van Beuningen
material is `targets/beuningen1676` (1676, another key) and a 1657 letter to De Witt in another repository
(NoAutopilot/cipher-lab PR 11), neither of which this key was taken from. DECODE, Cryptiana, Lasry and the edition were
not searched in the review. The letter is in no catalogue entry or lead of this repository (searched by shelfmark and name on main of 5 Dec 2026).

## Remaining gaps

- 16 Dec qualijck: the last group 32 or 82 - blocker: illegible; 59/54 settled as 54 (issue #1907)
- The rest of inv. 2011 and the fourth run of dots on p. 277 of the edition: any further cipher beyond the three lines was not transcribed - blocker: no-key-material; the contributor claims only the passages listed

- Supplement 1653 letters: 16 fold/gutter-obscured words, 1 ink blot (uogel[BLOT]ang), and 2 scribal slips (aenbiediege, rhitmr) - blocker: illegible; physically obscured in the binding gutter of 3.01.17 inv. 2, blotted, or written with an uncancelled scribal slip
- Keyser, 12 December 1652: 109 - blocker: no-key-material; perhaps Bremen; no gloss in 3.01.17 inv. 1531 scans 6-77, inv. 1529-1530 or the registers seen; one glossed letter with 109 would settle it
- Keyser, 21 December 1652: 286 in inv. 8464, 226 in the second copy (inv. 8465 scan 204) - blocker: needs-physical-access; 286 *Ambassadeurs* has a gloss and suits the sentence, 226 has no value; the original letter was not found
- Supplement open codes 133 (1654-03-20) and 321, 322, 323, 334 (1653-09-02) - blocker: open-codes; no contemporary gloss found (Keyser's Denmark-theater 133 = de Sont does not fit plural 'kunnen')

## Escalation

- [x] siblings: the contributor built the key from the glossed letters of inv. 2010 and 2011 (31 May, 4 Oct 1653 and an earlier letter); 2 Dec has no gloss
- [x] clear-pages: no clear copy of the cipher words; the 1725 edition prints dots at the cipher places
- [x] known-keys: no published key of this series found by the contributor; `targets/beuningen1676` is another decade and was not applied
- [x] print: the 1725 edition gives the clear text around the cipher (dots at the cipher places); one web search of 5 Dec 2026 (Van Beuningen, De Witt, 1653, decipherment, Tomokiyo) found nothing; DECODE, the Cryptiana pages and Lasry's list were not opened (blocked from the review environment)
- [x] key-rebuild: the earlier table and the extensions are the contributor's rebuild from the interlinear readings
- [n/a] retry: no group of the three passages is unread; a held-out test on a glossed 1653 passage not used for the table (frozen first, `tools/holdout`) has not been made, and the table was extended after the passages were read

## Transcription doubts

Source of the checks: the contributor only (issue #1206); no image was seen in the review. Issue #1907 read the three passages on the full-size scans (AI agents; no person checked the images).

- 34 (2 Dec, line 1, second group) - read: 34 (l); checked: image (contributor, by the crop alone), decode; the first reading differed, the contributor settled it on the crop
- 39 (2 Dec, line 3, first group) - read: 39 (o); checked: image (contributor), decode; settled on the crop alone
- 54 (16 Dec, second word) - read: 54; checked: image (issue #1907, two AI readers), print, decode; the contributor read 59. In this hand a closed bowl on 4 looks like 9 (the reporter misread 34 as 39 and 134 as 139 for that reason)
- 32 or 82 (16 Dec, last group of the second word) - read: 32; checked: image (contributor), decode; the handwritten shape may be 82, the print has 32
- 57 (2 Dec, line 3) - read: v (u/v); checked: image (contributor), decode; the value is a normalization of ouverture and not a settled homophone

- `37` (`1653-04-07` w29, `2:0107R` L08) - read: `37` (`n` in `naeste`); checked: image, decode, transcription; Round 3 2x zoom confirmed descender of `7` matching adjacent `7,17` and `37`, correcting earlier `34` (`laeste`).
- `48,25,26,52,35,48` (`1653-04-07` w25, `2:0107R` L05) - read: unread hole `[...]` (`rhitmr`); checked: image, decode, transcription; blind eye check by Craig Vander Galien confirmed `25` is not crossed out, so held unread as a scribal slip.
- `33` and `26` (`1653-03-17a` w08 & w10, `2:0077L`) - read: `33` (`l` in `uiceadmirael`) and `26` (`i` in `viceadmirael`); checked: image, decode, transcription; blind eye check by Craig Vander Galien confirmed `w08` ends in `33` and `w10` has `26` (with hidden control `26` right), bringing `1653-03-17a` to `12/12`.
- `19` (`1653-07-22` w12, `2:0284L` L18) - read: `19` (`e` in `nieuwe`); checked: image, decode, transcription; blind eye check by Craig Vander Galien confirmed the fold-edge final figure is `19`, bringing `1653-07-22` to `12/17`.
- `18` (`1653-02-16` w02, `2:0054R`) - read: unread hole `[...]` (`aenbiediege`); checked: image, decode, transcription; 3600 px crop and internal blind check confirmed literal `18` (`e`) for `38` (`n`), held unread as scribal slip.
- `285` (`1654-03-20` w05, `2012:0025L`) - read: `285` (`Ambassadeur`); checked: image, decode, transcription; confirmed `285:` (`sure`) by internal blind reader (`VC07`) and independently glossed across Van Beuningen (`2010:0011R`) and Boreel (`1832:0030L`).
- `190` (`1653-07-22` w14, `2:0284L`) - read: `190` (`de Coninck van Spagnien`); checked: image, decode, transcription; single direct contemporary gloss on Keyser `1530:0019R` (flagged openly as single-gloss nomenclator).
- `17,33,[crossed-out],56,16` (`1653-01-25` w02, Nanningh Keyser, `1531:0019R` L6–7) - read: `17, 33, 56, 16` (`elue`); checked: image, decode, transcription; `1531:0019R` has a struck-out smudge at the end of line 6 between `33,` and `56,16;`, and the parallel States General witness `1.01.02 inv. 8464:0200R` L17 writes `13,19; 17,33,56,16;` cleanly with zero smudge, confirmed by internal blind check (Gemini 4 Carbon).
- Keyser letters of 1652-1653 (15 words) - read: as in `keyser_1652_1653/transcription.txt`; checked: image, decode, transcription (second copy or original); evidence: listed one by one in `keyser_1652_1653/doubts.tsv`
- 131 (12 December 1652, `8464:0162R` L8) - read: 131; checked: image, decode, transcription (second copy); evidence: inv. 8465 scan 197 has a clear 131; the third figure has a foot and no cross-bar

## Files

- `transcription.txt`: the cipher groups of the three passages, as given in the issue.
- `key.tsv`: group, value, tier, basis.
- `decode.py`, `decode_output.txt`: the mechanical decode and the tier counts.
- `profile.json`: the fixed-field record.
- `states_holland_1653_1654/`: three passages of 1653-1654 (transcription, decode, decryption, reading).
