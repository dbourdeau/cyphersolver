# George Davis, American consul at Tripoli, to the Secretary of State, 1806-1810: journal and letters partly in code (NARA, M466 roll 2)

Status: read in part, open avenues. 851 of 878 code words (96.9%). The texts of 1808, 1809 and 1810 are read; the seven letters of 1806-07 are at 91.5%. The 95% bar is applied to each year. Taken alone, the journal sent with No. 8 (21 September to 24 October 1808, 0684R-0687R) has 35 of 40 words, 87.5%. With the Department's own decipherments as the only source it is 842 (95.9%). All 257 film frames of Davis's papers were looked at.
Key state: rebuilt from decipherments of the time. No key sheet is known.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

| text | code words | deciphered on the page at the time | read here with those values | read from letters enclosed in clear | holes | read |
|---|---|---|---|---|---|---|
| 1806-07, seven letters | 117 | 73 | 34 | 0 | 10 | 107 (91.5%), read in part |
| 1808, journal and letters | 351 | 286 | 57 | 1 | 7 | 344 (98.0%), read |
| 1809, journal and letters | 384 | 310 | 64 | 0 | 10 | 374 (97.4%), read |
| 1810, journal and letters | 26 | 7 | 11 | 8 | 0 | 26 (100%), read |
| all | 878 | 676 | 166 | 9 | 27 | 851 (96.9%) |

**Most of it was read at the time.** Clerks wrote the words over the numbers on most pages. We read 175 words on pages or lines they left bare: 141 of 1808-1810, and 34 of 1806-07 that the Madison Papers also decode. The 141 are 51 different words, and 38 of them are *the* or *consul*. What is new here: those 141 words, a table of 395 of the code's numbers (`key.tsv`), and the finding that the code follows the alphabet.

Davis kept a journal and sent extracts with his letters. Only a few words on a page are in code. The readings give every coded place with the clear words around it, not the whole journal.

## How the cipher works
A code book of about 1,600 numbers. A number is a word, a syllable or a letter; numbers joined by a hyphen make one word, but Davis often leaves the hyphen out (see `## Conventions`). After a word, `//` or a small *s* makes a plural and `x` a past tense. *The* is 1006, *of* 1215, *consul* 81.

| code | 1006 | 1498-1460-1551-803 | 232-849 | 415 | 936-557// |
|---|---|---|---|---|---|
| key | the | si-ci-li-an | govern-ment | truce | sub-ject-s |

**The book follows the alphabet, in blocks.** From 800 up, the numbers of one first letter stand together and in order: 1351-1387 are *rd, re, red, reg, rel, res, ri, rit, ry*; 1403-1441 are *pal, par, pass, pay, pe, pec, per, ple, ply, po, por, port, pos, pre, pro*. The blocks themselves are out of order: r, t, p, b, s, i, l, a, f. Below 800 stand mostly longer words, in smaller blocks, sometimes counted backwards: 58 *governor*, 61 *foreign*, 66 *England*, 67 *Emperor*, 68 *eighteen*, 70 *disaffect*, 81 *consul*. In `tests.txt`, 282 of 369 values fall between the values of the two neighbouring numbers; with the values shuffled the best of 10,000 is 152.

This order did two things. It showed that three of our first guesses from the sense were wrong (194 *Spain*, 721 *found*, 95 *as*), and it left few words possible for a number with no decipherment.

**Which code is it?** We found no other text in it. Its values do not agree with any State Department table in this repository (`compare_codes.txt`: at most 2 equal values, at most 5 under any shift), and Code No. 16, which Eaton at Tunis and Lear at Algiers used (`pinckney1793`), agrees in none of 135 shared numbers. The Madison Papers say "The code has not been identified". [1] A letter gives a hint. On 4 August 1809 Davis writes to Tobias Lear at Algiers: "as you inform me that you are not in possession of the Cypher for this Consulate I have adopted the mode which was observed in our correspondence during my residence at Tunis" (0761R-0762L). He says only that Lear lacked it; that the code was made for the consulate at Tripoli alone is our inference. Davis had it before he got there: he uses it at Gibraltar on 10 September 1806 (0551L). The words in it are almost all in the printed list of about 1,600 words and syllables that several other State Department codes of the time number in their own order. [2]

Two leads on where it came from and how long it was used, both from letters in clear: in August 1803 Lear acknowledged two sets of ciphers, one for himself and one for James Cathcart; in December 1812 Lear gave R. B. Jones, consul at Tripoli, a new cipher (Lear, 16 December, M23 roll 10, frame 349R; Jones, 26 December, M466 roll 3, frames 17R-18L). So letters from Tripoli after 1812 may not use this one.

## What was happening
The war between the United States and Tripoli ended in June 1805. An American force had marched on Derne with Hamet Caramanli, the exiled elder brother of the ruling pasha, Yusuf (Davis: "the Bashaw"). Article 3 of the treaty promised Hamet his wife and children. The American negotiator, Tobias Lear, signed a paper the next day that let Yusuf keep them for four years, and did not tell his government. George Davis was appointed consul in June 1806, waited at Leghorn for a ship, and landed in May 1807. He was shown the paper, and refused to accept it. [3] In his letter of 2 June he writes in code what the minister Dghies did for him and what money he had offered. The family sailed on 13 October 1807 (0626).

- **September 1806.** At Gibraltar Davis writes in code that the Emperor of Morocco has asked a merchant named Hamet whether the United States could supply timber for a frigate.
- **March 1808.** On the 6th the Bashaw had Sidi Amour Keptia seized, "a man of considerable fortune and influence, suspected of being attached to the interests of the exile". The entry for the 7th is one line: "Amour was strangled last evening", the first three words in code (0646R). On 18 February 1809 his brother Abdallah was shot on entering his house, by a servant of the Bashaw (0738L, in clear).
- **1808.** Tripoli lived partly on yearly payments from the smaller sea powers. Davis reports in code on the Swedish, Danish, Portuguese, Spanish, Dutch and English consuls: who is threatened, who is late, who is losing favour. From August the cruisers had orders to take "Imperials" (Austrian ships). On 26 November the Bashaw told Davis of a revolt at Bengasa (0695R). In January the province of Derne too had "imbibed the disaffected spirit" (0711R).
- **January 1809.** Yusuf asked Davis's advice. Davis suggested giving Hamet "the government and revenues of the province of Derne". On 14 January Yusuf agreed, for Hamet and his heirs. He also wanted the United States to guarantee Hamet's conduct; Davis gave "a decided negative" (0709R, in clear). Hamet left Malta for Derne on 3 May (0745R).
- **May 1809.** The consul of Portugal refused passports for the cruisers. The Bashaw ordered him "seized and confined and his flag-staff to be cut". Davis got a delay of 24 hours, and the next day the consul "consented to give passports and everything was amicably settled" (0750L). The minister Dghies fell, "thro' the imprudence of his oracle the French consul".
- **August to October 1809.** The British governor of Malta, Sir Alexander Ball [4], carried proposals for a truce between Sicily and Tripoli. The Bashaw asked Davis to dictate the answer (17 August, 0767R). On 10 September letters from the Bashaw's own consul reported the governor's "surprize and displeasure" at the refusal, with a request for blank passports at two hundred dollars each; the Bashaw sent "a very severe rebuke" (0777R). On 10 October he asked Davis to dictate another answer, about a detained English vessel (0778L).
- **February 1810.** Yusuf put guards on the door of the Danish consul until he consented to pay (0792R). Davis protested; the English and French consuls did not.

The Danish payment shows why Davis used code: he lived among the people he was writing about. At home these were the years of the Embargo (22 December 1807 to 1 March 1809), when American ships were kept from foreign trade [5]; the coded words do not mention it.

[1] *The Papers of James Madison, Secretary of State Series*, vol. 14, pp. 224-227, letter of 2 June 1807, https://founders.archives.gov/documents/Madison/02-14-02-0205. [2] R. E. Weber, *United States Diplomatic Codes and Ciphers, 1775-1938* (1979), codes WE016 to WE028; compared by us with our own copies of his tables, which are not included. [3] H. Miller, *Treaties and Other International Acts*, vol. 2 (1931), notes on the treaty of 4 June 1805, https://avalon.law.yale.edu/19th_century/bar1805n.asp. [4] https://en.wikipedia.org/wiki/Alexander_Ball. [5] https://en.wikipedia.org/wiki/Embargo_Act_of_1807. [6] Text on the Internet Archive. [7] https://founders.archives.gov/documents/Madison/99-01-02-3968. All read 22 Dec 2026. The rest is from Davis's own journal and letters on the film.

## Who read it before
- **The Department of State, at the time.** 676 of the 878 words have the word written over them, in pencil in June 1807, early 1808 and late 1809, in ink otherwise. `alignment.tsv` gives each one. The Madison Papers name the hand of 10 September 1806: Jacob Wagner, chief clerk of the Department. They do not name the hand of 2 June 1807. That the others are Department clerks too is our inference.
- **The editors of *The Papers of James Madison*** print the letters of 10 September 1806 (vol. 12, pp. 290-291), 15 November 1806 (vol. 13, p. 44), 2 June (vol. 14, pp. 224-227), 3 June (pp. 228-230), 2 July (pp. 321-322) and 13 September 1807 (pp. 657-658). They decode them from the clerks' words and from "a partially reconstructed key". They read "exiled Bashaw" (0552R). We read *exiled*, but the two numbers after it, 996 and 985, have no value; by the order of the book they should fall between *y* and *that*. They mark *aid, assist, against* and *afraid* as doubtful and leave *secretly* and the sum in cloth open. *Secretly* and *against* have a decipherment in the later letters. Founders Online gives the letters to 31 January 1809 in an early form, with the clerks' words put in silently; it does not give the journal.
- **American State Papers**, Foreign Relations, vol. 2, pp. 724-725, prints the letter of 2 June 1807 (so Miller [3]; we have not seen these pages).

- **Hamet's return to Derne was already known.** G. W. Allen, *Our Navy and the Barbary Corsairs* (1905), p. 265: "through the influence of Consul Davis, Hamet was appointed by the pasha to the government of Derne" [6]. Davis's letter of 31 January 1809, which sets out the plan, is on Founders Online with the clerks' words put in [7]. What we have not found in print is the day-by-day account in the journal, 9 to 24 January 1809 (0711R-0713L), and the clerks had deciphered nearly all of that.

We found no print of the coded parts of the journal, or of any letter after January 1809. We looked in Founders Online and in this repository and its open pull requests. Not searched: the modern literature on the Caramanlis. As far as we know the *Naval Documents* on the Barbary wars stop at 1807.

## Documents
National Archives microfilm M466, *Despatches from United States Consuls in Tripoli*, roll 2, https://catalog.archives.gov (NAID 211288115). Names such as 0712L are the film frame and the left or right page. Davis's papers are frames 0548 to 0804. We looked at all 257. Code stands on 55 of them, all in Davis's own journal extracts and letters: the counted words on 51, bare second copies on the other four (0589, 0590, 0591 and 0770). The other 202 are in clear: Davis's other letters and duplicates (Norfolk, July 1806; Leghorn, November 1806 to March 1807; Malta, April 1807; Tripoli, 1807-1810), his exchange with Hamet and with the minister Dghies in English, French and Italian, Lear's paper of 5 June 1805 on Hamet's family (0576R-0577L), Hamet's letter to the President of 5 August 1805 in Italian and Arabic, with his account of the march on Derne (0698-0700), papers of John Payne's mission to Malta in 1809 (between 0715 and 0743), and blanks and title frames.

**A line missed at first.** Our first pass over the film left out the coded line of 7 March 1808 at the foot of 0646R. We then looked at the foot of every frame, went through the coded frames a second time, and compared the archive's machine-made text with our numbers frame by frame. That second pass took in 52 frames, the 51 with counted words and 0770. It left out 0589-0591; we looked at those three afterwards, whole frames, foot included. Nothing else was missing. That text has about four in five of the code numbers, so it is a check, not a proof.

The letter of 10 September 1809 is there twice: 0772R with the clerk's words, 0770R bare (the triplicate, dated the 11th). Only 0772R is counted (`second_copy_0770R.tsv`). 0589-0591 is a bare second copy of the letter of 2 June 1807 (0573-0575), not counted. Copied from the image and compared by script, its 126 numbers are the same as in the first copy.

## Values and where they come from
`key.tsv`, column *source*:
- **G**, 371 numbers: written over the number at the time. Where a word is cut into its numbers is our work, so that every number has one value everywhere. 180 of the 371 stand under a decipherment only once, and for 129 of these the cut is ours: those values rest on one place. *Exiled* (0552R) is read with one of them: 1547 = *led*, from "strangled" (934-807-1547, *str-ang-led*, 0646R). 934, 807 and 1547 are each deciphered at this one place only.
- **E**, one number: 1253 = *dan*, in *Danish* (eight times) and *Dane*. On 2 February 1810 Davis notes "Wrote an official letter to the 1253-620 81" and "Received an official letter from" him. Both letters are enclosed in clear: one "A Mons.r le Consul General de Sa Majesté Danoise" (0790), the other from J. C. Meldal, consul of Denmark (0789R). 620 is *ish* in *Swedish*.
- **P**, seven numbers: *aid, sist, afr, many, three, four, turn*, as the Madison Papers read them. They fit the order of the book. Counted as holes.
- **O**, sixteen numbers: placed by us from the order of the book and the sense. Counted as holes. The weakest is 60, *fourteen* ("fourteen hundred dollars in cloth"); *forty* would also fit.

Two numbers have no value: 996 and 985 (0552R).

## Tests
`tests.py` (output in `tests.txt`):
- **Leave a text out.** Of the 677 words with the clerks' reading (one of them a slip), 410 can be read with values from the other years only: 402 come out as the clerks wrote them. The other 8 are spelling (*Bengaza*), *of* for our *for*, and *revenue* for *revenues*. With shuffled values at most 21 of them come out right.
- **The bare copy.** On 0770R, 13 of 15 words read as on 0772R without using 0772R; the other two hold a number found only there.
- **New pages.** We fixed the table before we saw frames 0551, 0710, 0748, 0749, 0788 and 0789. Of the 19 words deciphered there, 13 used only numbers we had, and all 13 agreed (once with *of* for our *for*). The other six gave new numbers. 67 *Emperor* stands between 66 *England* and 68 *eighteen* in a block that runs backwards; 706, 886, 1020, 737, 678 and 1401 also fall where the alphabet puts them; 105 *the United States* and 797 *cam* do not show it. The line of 7 March 1808 was read later with the finished table: *Amour* and *was* used only numbers we had, and both agreed; 934, 807 and 1547 in *strangled* were new, and each rests on this one place. 934 *str* stands between 932 *sti* and 935 *su*, and 1547 *led* between 1544 *lea* and 1551 *li*, as the alphabet asks. 807 *ang* follows 803 *an* and 806 *and*, but the next number, 809 *am*, is out of order.

- **Letter statistics** (`docs/_validate.py`): underdetermined. The reading scores -2.146 per letter and random keys -2.958 on average, but a key fitted to shuffled text reaches -2.140. With 372 values for 1,342 numbers this test cannot decide. The reading rests on the clerks' words.

`count_words.py --check` and `decrypt.py --check` rebuild the counts and the raw output; `docs/_replay.py davis1808 --check` finds every difference between key and reading marked.

## Conventions
Clear words are in `{ }`. The words are what the key gives, so *sacrafice* is Davis's spelling. Hyphens are partly ours. Davis writes some words with them, some without, and some with only a part (1445-1492 831, *ba-sh-aw*, 0573R). Where he has none we supplied them, from the clerks' words or the sense. On 0552R (1282-853-574, 1195-1501-1547) and in the line of 7 March 1808 on 0646R (809-886, 934-807-1547) none is on the page. The number of code words depends on this. Capitals, punctuation and apostrophes are ours, *i* also stands for *J* in "Sir A. J. Ball", and *al-ll* is *all*. The clerks write "consul of Portugal"; the number is 1600, *for* everywhere else, and we keep *for*. `[ ]` marks a hole: a placed value, a slip of the writer, or `[...]` no value.

## Slips of the writer, counted as holes
| frame | written | meant | what the page shows |
|---|---|---|---|
| 0595L | 1153-1045, *he-turn* | 1353-1045, *return* | 1153 clear; the Madison Papers note the same |
| 0750L | 1267-584-1487, *dis-gra-self* | 1267-584-1457, *disgrace* | 1487 clear; the clerk wrote "in dis gra self" |

## Second copy (issue #4047, 25 Dec 2026)

The first 40 code numbers of the roll (0551L, 8; 0552R, 10; 0573R, 22), with the clerks' words, were copied again before this folder was opened. 36 of 40 numbers agree, all 22 on 0573R among them. The four others: 67 on 0551L (87 in the new copy, blotted; 67 stands), 1006 on 0552R (last figure left unread), 1501 on 0552R (1561, taken by the author as a misreading), and the second 1190 on 0551L (1196; see Transcription doubts). The clerks' words agree at all 30 numbers that have one. All 38 numbers with a value belong to class G, so this does not test the values from the order of the book.

Copy and check: Team CIARA, with Claude Opus 5.5. No person took part. The rest of 0573R, 0574, 0575 and the years 1808 to 1810 were not copied again.

## Transcription doubts
Every code word was copied from the image. A second AI reader copied the 26 half-pages with words left bare, without the key or any notes: 602 of 603 numbers agree. The line of 7 March 1808 was added after that; a second AI reader, who already knew the figures, copied it from the image and has the same. The rest of the pages have the clerks' words, and the tests above show that numbers and words fit.
- 351 (0696L) - read: 351; checked: image, decoded text, transcription; the first figure is blotted and the second reader has 251. The clerk wrote "against". 351 is clear on 0593R, where it stands before "all powers", and falls between 347 *British* and 357 *appear*; 251 falls between *hundred* and *French*.
- 67 (0551L) - read: 67; checked: image, decoded text; the first figure is blotted at the top, 87 is possible. Only 67 fits the order for "Emperor".
- 1190, second time (0551L, over a blotted word) - read: 1190; checked: image, decoded text, transcription; the last figure has a stroke rising at the left and may be a 6 (issue #4047; seen again by the maintainers' AI agent, not settled). The clerk wrote "Hamet", which wants 1190 *et*; 1196 is *c*. If it is a 6, it is a slip of the writer and one more hole (850 of 878).
- 1434 (0574L) - read: 1434; checked: image, decoded text, transcription; the last figure is lost in the fold. It is clear on the second copy (0590L). *Pos* in "opposing".
- 95 (0712L) - read: 95; checked: image, decoded text, transcription; the 5 is under a blot, 93 is possible. The word is a hole anyway.
- 996 (0552R) - read: 996; checked: image, decoded text (no value either way), transcription; 990 is possible. The ink shows through on the back (0553L), and there the last figure has the open form of the 6 in 1006.
- 807 (0646R) - read: 807; checked: image, decoded text, transcription; the middle figure is blotted, 867 is possible. 807 follows 803 *an* and 806 *and*, as *ang* should; 809 *am* is itself out of order. 867 would stand among words in *m* (853 *mi*, 869 *mu*).
- 1401 (0789L) - read: 1401; checked: image, decoded text; the 1 runs into the tail of the clerk's *p*. The word is *camp*.
- 761 (0575L) - read: 761; checked: image, decoded text; 716 is *ces* everywhere else, so probably two figures changed places. The second copy (0591L) has 761 too. "expences".

## Remaining gaps
- 1806-07: 10 words, in the letters of 15 November 1806 and 3 June, 2 July and 13 September 1807. Blocker: needs-physical-access. Davis's own letter books of 1804-1808 are in the New-York Historical Society (George Davis Letterbooks); the Madison Papers cite them, and print "exiled Bashaw" there. They would settle nearly all ten. We found no scan.
- 1808-1809: 16 words on single numbers without a decipherment, and one slip. Six are in one sentence of 13 January 1809 (0712L): "The English pretensions for His Excellency's recent captures [are] a[ban]doned excepting for the [last] and that is [claim]ed [because] the property was in[sure]d at Malta". Blocker: no-key-material. The key sheet, another copy of the journal for January 1809 with a decipherment, or later letters from the consulate in the same code would settle them. One of them, *[bla]nk* (0760R, 18 July 1809), may stand in clear in a copy we have not seen: Gilder Lehrman Collection GLC02794.147. Davis writes "blank passports" in clear in a like case on 10 September 1809 (0777R); that supports *bla*, but it does not decipher the number.

## Open avenues
- **A copy of the journal for 20 June to 1 August 1809**, in the Tobias Lear papers: Gilder Lehrman Collection GLC02794.147, https://www.americanhistory.amdigital.co.uk/Documents/Details/Extracts-from-George-Davis--journal-of-activities-as-American-Consul-in-Tripoli/GLC02794.147 (subscription). Not seen by us. Davis sent Lear extracts on 4 August 1809, when Lear did not have this code, so we expect clear text or another cipher. It should hold the entries of 14 and 18 July (0760R): 13 bare words, one of them a hole. It would test our readings.
- **Davis's letter books**, New-York Historical Society, for the letters of 1806-07.

## Escalation
- [x] siblings: all 257 frames of Davis's papers were looked at.
- [x] clear-pages: the enclosures in clear beside the coded pages were read; two of them give *Danish*.
- [x] print: see `## Who read it before`.
- [x] known-keys: compared with the tables in this repository and with Weber's.
- [x] key-rebuild: from 676 deciphered words; every open number then tried against its place in the alphabet.
- [x] retry: every hole tried again with the last table.

## Tools and models
AI agents under Andrew Beling's direction (Claude Opus 5.6) copied, read, counted and wrote. No person has checked the images or the reading.

## Provenance and licence
Images: National Archives and Records Administration, M466 roll 2, public domain; not included here. Transcription, key and notes: Andrew Beling (ajbeling), with AI agents.
