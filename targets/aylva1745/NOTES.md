# Tjeerd van Aylva, Dutch minister in Germany, 1745 and 1747: eleven letters and one draft in cipher

Status: read. **All twelve could be read in The Hague at the time.** The office of the griffier (secretary) of the States General left a clear copy, a clear draft or the words
written above the numbers for every one of them. The code book survives too, and the readings here are made from it.

30 December 2026: the letter of 20 March 1747 set to read by the rule of issue #4889 (words given by a clear copy of the same message count). 77 of 78 words.

**Result.** Tjeerd van Aylva travelled to the courts of western and southern Germany for the Dutch Republic. These are the passages he put in cipher for the griffier, Fagel, and one that Fagel had put in cipher, probably for Van Aylva:

| document | numbers | words read | what it says |
|---|---|---|---|
| Bonn, 5 Feb 1745 | 131 | 76 of 77 (0.987) | What the Elector of Cologne wants from the coming imperial election: satisfaction for his nephew, the Elector of Bavaria |
| Bonn, 26 Feb 1745 | 539 | 234 of 241 (0.971) | A minister at Bonn is said to have sold the Elector's right to the bridge at Neuwied for a thousand pistoles and a gold snuffbox |
| Bonn, 1 Mar 1745 | 319 | 163 of 164 (0.994) | A letter from Holland says Britain will leave the Continent if the Republic does not declare war on France |
| Bamberg, 2 July 1745 | 694 | 414 of 418 (0.990) | A secret plan to unite the Swabian and Franconian Circles was betrayed to France; the Bishop of Bamberg is suspected |
| Bayreuth, 21 July 1745 | 191 | 94 of 97 (0.969) | Why Bayreuth hates the King of Prussia |
| Fagel's draft, probably to Van Aylva, autumn 1745 | 73 | 53 of 53 (1.000) | The rising in Britain makes German princes doubt whether the Maritime Powers will help |
| Munich, 26 Jan 1747 | 448 | 233 of 238 (0.979) | A princess tells him of a French plan to marry Prince Xavier of Saxony into France and make him King of Poland |
| Munich, 2 Feb 1747 | 66 | 37 of 37 (1.000) | France and Prussia are behind it, and Count Brühl favours it |
| Munich, 9 Feb 1747 | 30 | 23 of 25 (0.920, short text) | Saxony is discontented with Prussia and could be won back |
| Munich, 23 Feb 1747 | 94 | 43 of 44 (0.977) | How the British envoy tries to get himself sent round the German courts; a quarrel between Cologne and Liège |
| Munich, 20 Mar 1747 | 142 | 77 of 78 (0.987) with the clear copy; 70 by the numbers alone | Which powers would take which bishoprics if the peace secularised them |
| Munich, 11 June 1747 | 931 | 511 of 522 (0.979) | The Empress's secret advice to Maria Antonia of Bavaria before she leaves for Dresden |
| **all twelve** | **3658** | **1958 of 1994 (0.982)**; 1951 (0.978) by the numbers alone | |

Seven of these words have one wrong figure, corrected by the README's rule for one-digit slips. **From the book alone it is 1944 words (0.975)**; the letter of 21 July 1745 is then 92 of 97 (0.948), just under the bar.
146 of the words given by the book hold a sign that is not plain on the image (see The count).

The letter of 9 February 1747 has only 25 words in cipher and 2 holes, so the README's floor for texts under 40 words is used. The letter of 20 March 1747 stays under the bar because the paper is damaged.

## How the cipher works

A numbered code. **Which figure of the number is struck through says which series it belongs to**, so 264 can mean five things:

| written | series | here |
|---|---|---|
| 264 | p | words from A |
| 264, first figure struck (`/264`) | a | |
| 264, second figure struck (`2/64`) | b | |
| 264, third figure struck (`26/4`) | c | the last words, then courts, persons and places in Germany |
| 264 with a bar above (`~264`; once also with a stroke, `~/547`) | d | other countries, persons there, numerals |

- The words run alphabetically through the series; one number may stand for a whole phrase (*het Hof van Weenen*).
- **1 to 200 without a mark are letters and small syllables, in four tables.** The signs 25, 50, 75 and 100 say which table is in use.
- A small clear letter after a number is an ending: 433e *betaald-e*.

Worked line, 2 February 1747, line 2 of scan 15 right (table 50 in use):

    8/67  ~136        50     27 75/1       4/93         700  71/1            77 7
    van   Vrankryck  {50}    en Pruissen   gesamentlyk  de   koning van Polen  w-i

    ... van Vrankryck en Pruissen gesamentlyk. De koning van Polen wi[l] ...  (the l is the first number of the next line)

## The code book

**Nationaal Archief, The Hague, 1.10.29 (Fagel papers), [inv. 1236](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/1236).** The label on the cover (scan 1) reads: "Cijffer voor Den Heer van Aylva gaende als haer Ho: Mo:
Minister na verscheide Hoven in Duijtsland 1744", and beside it: "Nota. dit Cyffer dient ook voor den Heer Grave van Wassenaer Twickelo, Minister aen 't Hof van Ceurft: van Ceulen."

| what | scans |
|---|---|
| words, A to Z | 3 right to 16 left |
| courts, persons, places, countries | 16 right to 21 |
| later additions | 22 left |
| letter tables 100, 75, 25 and 50 | 23, 24, 25, 26 right |

`key.tsv` has **only the 1118 numbers that occur here** (with the other shapes that a doubtful sign could have, and the numbers meant in slips.tsv). For the rest see the scans. Abbreviations are written out in `value`; the form in the book stands beside it.

## What was happening

- **The mission.** The label of the book says it: minister of the States General to various courts in Germany, 1744. His own letters show him at Bonn in February 1745, Bamberg and Bayreuth in July, and Munich from January to June 1747. On 7 March 1747 he was chosen *grietman*
  (district governor) of Wonseradeel in Friesland, and by then he had been away for more than two years (letter of 20 March 1747).
- **The imperial election.** The Emperor Charles VII, a Bavarian, died in January 1745. By the [Peace of Füssen](https://en.wikipedia.org/wiki/Treaty_of_F%C3%BCssen) (22 April 1745) Bavaria left the French side, and [on 13 September 1745](https://en.wikipedia.org/wiki/1745_imperial_election)
  Francis Stephen, the husband of Maria Theresa, was elected. The letters from Bonn were written between the death and the election: the Elector of Cologne, Clemens August, had a vote and was a Bavarian prince himself.
- **The Circles.** The Dutch and the British wanted the Swabian and Franconian Circles (regional unions of the Empire) to arm together. The letter of 2 July 1745 tells how the Duke of Württemberg's secret draft for this reached the French minister at Stuttgart.
- **The two marriages.** On 30 May 1747 two marriage contracts were made at Dresden between Bavaria and Saxony: Maria Antonia of Bavaria with the Electoral Prince [Friedrich Christian](https://dynastische-ehevertraege.online.uni-marburg.de/en/vertraege/384.html), and Maria Anna of Saxony with
  the Elector [Maximilian III Joseph](https://dynastische-ehevertraege.online.uni-marburg.de/en/vertraege/385.html). Maria Antonia was [married by proxy in Munich on 13 June](https://en.wikipedia.org/wiki/Frederick_Christian,_Elector_of_Saxony), two days after the last letter. She is the princess of the letters of 26 January and
  11 June 1747. The letters do not name her; the identification rests on "Princesse van Beyeren" and the Saxon marriage.
- The marriage of the Dauphin with the princess of Saxony, which the Empress blames for the Queen's French leanings, had taken place on [9 February 1747](https://en.wikipedia.org/wiki/Maria_Josepha_of_Saxony,_Dauphine_of_France).
- *Burrish* is [Onslow Burrish](https://en.wikipedia.org/wiki/Onslow_Burrish), British minister to Bavaria and other German courts. *Xavier* is a younger son of the King of Poland.

**The date of Fagel's draft.** It has none; a later pencil note says "(1745) Maart?". March is too early. The draft calls Maria Theresa Empress (after 13 September 1745), speaks of the rebellion in Britain (from August 1745), and has her not yet reconciled with Prussia (peace of Dresden, 25 December 1745).
So it is from the autumn of 1745. **That it was meant for Van Aylva is probable, not certain.** It lies among Van Aylva's letters and says that how things stand "at the other courts" will be best known to the reader. A small note between the lines on scan 32 left, not copied into the reading because its end is not legible, is about "troupes die overgenoomen" could be, the business in which a letter from The Hague of 2 March 1745 on scan 9 right, with the same form of address, answers a letter of the 19th of the month before; Van Aylva's letter of 19 February is in the folder. But the book also served Van Wassenaer Twickelo at Cologne, and the draft speaks of the court of Cologne and advises against asking for a recall, which Van Wassenaer had done by July 1745 (letter of 21 July).

## The count

`count.py` counts a word as read when every number has a value and the values joined give the word. A phrase with one number is one word. A word that the numbers do not give stands in brackets in the reading, from the clear copy, and counts as a hole.

| | words | read | from the book alone | every sign plain on the image | 500 shuffled books, best |
|---|---|---|---|---|---|
| 5 Feb 1745 | 77 | 76 | 76 (0.987) | 64 (0.831) | 4 |
| 26 Feb 1745 | 241 | 234 | 232 (0.963) | 215 (0.892) | 19 |
| 1 Mar 1745 | 164 | 163 | 163 (0.994) | 147 (0.896) | 10 |
| 2 July 1745 | 418 | 414 | 412 (0.986) | 386 (0.923) | 16 |
| 21 July 1745 | 97 | 94 | 92 (0.948) | 83 (0.856) | 7 |
| Fagel's draft | 53 | 53 | 53 (1.000) | 45 (0.849) | 4 |
| 26 Jan 1747 | 238 | 233 | 233 (0.979) | 221 (0.929) | 16 |
| 2 Feb 1747 | 37 | 37 | 37 (1.000) | 33 (0.892) | 4 |
| 9 Feb 1747 | 25 | 23 | 23 (0.920) | 22 (0.880) | 3 |
| 23 Feb 1747 | 44 | 43 | 43 (0.977) | 36 (0.818) | 5 |
| 20 Mar 1747 | 78 | 70 | 70 (0.897) | 60 (0.769) | 8 |
| 11 June 1747 | 522 | 511 | 510 (0.977) | 486 (0.931) | 26 |
| **all** | **1994** | **1951 (0.978)** | **1944 (0.975)** | **1798 (0.902)** | |

**The signs that are not plain.** The strokes are thin, and in 147 places the image allows two shapes (or the two copies differ). All are in `doubts.tsv` with both shapes. The one that makes sense was used, and the word counts as read. The column "every sign plain" is the count without these words.

## Slips of the writer

**One figure wrong inside a spelled word, corrected and counted** (`slips.tsv`; all seven are plain on the image): *onvoldoende*, *beyde* (26 February 1745), *Sweynfurt*, *beschaaven* (2 July), *geconfisqueert*, *gedestineert* (21 July), *confidente* (11 June 1747).

**Left open.** What was meant is known from the clear copy.

- **The stroke left out**, so that the number falls in series p. This is the commonest slip: 442 *binnen* for /442 *interest*; 540 for 5/40 *secretaris*; 743 for 7/43 *te*; 912 for /912 *onderling*; 940 for /940 *ook*; 636 for /636 *my*; 578 for 5/78 *sy*; 483 for 4/83 *sal*;
  309 for 30/9 *vrundschap*; 745 for 7/45 *te* (twice); 520 *commandeeren* for *schryven*; 943 for 94/3 *Augsburg*.
- **The stroke on the wrong figure:** 3/07 for 30/7 *vrund*, 54/5 for /545 *liever*, /64 for 6/4 *gepasseert*.
- **A wrong whole-word number:** 657 *dan* for *dat*, 645 *daer na* for *dag* (655), /275 for /257 *heeft*, 834 for 835 *een*, /889 for /989 *over*, 836 *een* where the clear copy has "(met) een (te declareeren)", 262 for 282 *alles*, 597 for 593 *constant*, 253 *afbreuk* for *geantwoord* (353),
  73/5 for 53/5 *worden*, 341 for 321 *als*, 2/28 *provisie* for *te*, ~587 *sestiende* for *sestien*, /298 *hoe* for *het selve*, /692 *na dat* for *dat van*.
- **80/7** (23 February 1747) has no word in the book; "van den" is written above it.
- **Letters missing or wrong:** *proponeerde* (written with a last *d*), *gemaal* (without *l*), *onderwerpen* (*q* for *e*), *p* for *de* (70 for 700), *y* for *en*, and a stray *h* in the letter of 26 January 1747.
- Letters left out where the word is still counted, because it stands as written: *snufdoos*, *abdy*.

## Where the letters differ from the clear copies

The office changed words, and sometimes the sense. The readings keep what the cipher has.

- **2 February 1747: the cipher has *de Grave van Bruhl* (72/1), the clear copy "de Paltz" (the Palatinate, 77/2).** The office probably misread the number. It was Saxony's own first minister who favoured the French plan.
- **11 June 1747: the princess was betrothed *eergisteren*, "the day before yesterday"; the clear copy has "eerlang", which gives no day.** So the betrothal was on 9 June.
- **11 June 1747: Von Zech, who was bribed, was also minister *van den Hertog van Wurtenberg*.** The clear copy leaves the Duke out.
- 2 July 1745: the French troops under Ségur came back *uyt Beyeren*; the clear copy has "uit Bohemen".
- 26 February 1745: the corruption had to be *bekennen* (owned); the clear copy has "erkennen". Smaller differences of this kind are not listed.

## Source

Nationaal Archief, The Hague, 1.10.29: [inv. 3912](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3912) (letters of 1745) and [inv. 3952](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3952) (1747). The scans are open, and their data files mark them as public domain. No images are included here.
The leaves were photographed in the order in which they lie, so the pages of a letter do not follow each other.

| document | the letter, in reading order | clear text of the time |
|---|---|---|
| 5 Feb 1745 | 3912: 3R, 4L | 4R |
| 26 Feb 1745 | 3912: 11R, 12L, 14R | 13L to 14L |
| 1 Mar 1745 | 3912: 15R, 16L | 16R, 17L |
| 2 July 1745 | 3912: 50R, 51L, 55R, 56L; slip 53R | 51R to 53L |
| 21 July 1745 | 3912: 56R, 57L, 61R, 62L, 57R, 58L, 60R; postscript 61L | 58R |
| Fagel's draft | 3912: 29R (cipher) | 28R, 29L, 31R, 32L, 30R (draft) |
| 26 Jan 1747 | 3952: 5R, 6L, 6R, 7L, 9R, 10L | 7R, 8L |
| 2 Feb 1747 | 3952: 15R, 16L, 18R | 16R |
| 9 Feb 1747 | 3952: 25R, 26L, 28R, 29L, 26R, 27L, 27R | above the numbers |
| 23 Feb 1747 | 3952: 33R, 34L, 32R, 33L, 31R, 32L | above the numbers |
| 20 Mar 1747 | 3952: 43R, 44L, 46R, 47L, 44R, 45L | 48R, 49L, 47R, 48L, 49R |
| 11 June 1747 | 3952: 62R to 65L, 73R to 75R; postscript 76L | 65R, 66L, 72R, 73L, 66R; second copy 68R to 71L |

The postscript on scan 61 left has no date; that it belongs to the letter from Bayreuth is taken from what it says.

The folder of 1746 (inv. 3923) is not scanned: the archive withholds it because of its condition.

## Who read it before

- **The office of the griffier at the time**: every text, as shown above. The `*_clear_copy.txt` files have these texts.
- No printed edition was found in a short web search. The literature was not searched systematically.

## What was checked

- The ten longer texts were transcribed twice from the images by AI readers, separately, without the book or the clear copies. Where they differ, both shapes are given.
- The places of February 1747 were transcribed once, from cuttings without the words above the numbers, and the copy was frozen by checksum before it was decoded (a local record, without an outside time stamp). **Two bars above numbers (~367, ~422) lay outside the cuttings and were added afterwards from the full image, when the words above were known.** Both are listed as doubtful.
- One sign was changed after the count: in the letter of 2 July 1745, line 11 of scan 51 left, both readers wrote 101 (the letter *x*). A thin stroke runs through the 0, fainter than its neighbours; as 1/01 it is *plaatse*, which the sentence needs. It is listed as doubtful.
- Every slip of the kind "stroke left out" was looked at again, enlarged. No stroke was found at the others.
- `decode.py --check`, `count.py --check` and `python docs/_replay.py aylva1745 --check` pass.
- A separate AI check, which had not built this folder: 425 numbers copied afresh from the images before the transcriptions were opened. 409 agreed; 4 more were places already listed as doubtful, 11 were its own errors on a second look, and 1 (12/9, 1 March 1745) was added to the doubtful signs. It compared 194 entries of `key.tsv` with the book (no error) and made the count again with its own program (same totals).
- A second separate AI check compared the words in clear, the clear copies and the translations of nine texts with the images; the first check had done three. What they found is corrected here. The second office copy of 11 June 1747 (68R to 71L) was not compared.
- In the letter of 1 March 1745 the words "den Heer" before the first number are struck out in the letter and are left out of the reading.
- No person has checked the transcription or the readings.

## Remaining gaps

- 37 words with a slip that the one-digit rule does not cover, or a wrong whole-word number (listed above) - blocker: open-codes; the numbers are plain on the images and the book is legible there, so what was meant can only be taken from the clear copy
- 1 number without a word in the book, 80/7 - blocker: open-codes; the place is empty in inv. 1236, and the copy that Van Aylva carried is not known
- 5 words of 20 March 1747 lost or broken by the damaged paper (*verzekert wierde*, *het Hof van Beyeren*, *bisdommen*, *Freysingen*) - blocker: illegible; the numbers are gone, and only the letter to the Grand Pensionary, if it exists, could give them
- the letters of 1746 (inv. 3923) - blocker: needs-physical-access; the archive withholds the folder because of the condition of the paper and has no scans of it

## Escalation

- [x] siblings: all letters of Van Aylva in inv. 3912 and 3952 paged through; every one with cipher is here
- [x] clear-pages: the clear text of each found and transcribed
- [x] known-keys: the book is inv. 1236
- [x] print: short web search only; no edition found
- [x] key-rebuild: not needed, the book survives
- [x] retry: every open word looked at again on the image

## Transcription doubts

All 147 are in `doubts.tsv`. Those that matter most:

- 1/01 (3912-0051L line 11) - read: 1/01; checked: image, decode, transcription (or 101; *plaatse*)
- ~367 (3952-0034L, B9) - read: ~367; checked: image, decode, transcription (bar added after the words above were known; *haer Hoog Mogende*)
- ~422 (3952-0033L, B22) - read: ~422; checked: image, decode, transcription (the same; *Hage*)
- 34 (3952-0007L line 9) - read: 34; checked: image, decode, transcription (or /34, *U Furste Doorl*: a long thin stroke runs into the top of the 3; *en*)
- /182 (3952-0033L, B19) - read: /182; checked: image, decode, transcription (or /782, *November*; *Graef van*)
- 60/1 (3952-0029L, A8) - read: 60/1; checked: image, decode, transcription (or 60/7; *het Ryck*)
- 82/5 (3952-0046R line 5) - read: 82/5; checked: image, decode, transcription (or 82/8, *Bisschop van Luyck*; *Saltzburg*)

## Related

- `../deswart1748`, `../goslinga1730`, `../fagel1724`: other correspondence of the same office, each with its own book.
