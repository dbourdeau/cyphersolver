# Marcellus de Swart at St Petersburg and Moscow, 1747 to 1751: nine letters and two resolutions in one numbered code

Status: read, except the passage of 24 July 1749, which is read in part. **All eleven were already deciphered at the time**: a clear copy of each was kept in The Hague. The code book itself survives as well, and
the readings here are made from it.

**Result.** Marcellus de Swart was the Dutch envoy in Russia. He and the government in The Hague wrote to each other in this code:

| document | in cipher | words read | what it says |
|---|---|---|---|
| De Swart, 26 December 1747 | 553 groups | 378 of 381 (0.992) | He presses the Chancellor to let the Russian auxiliary corps march at once. The Chancellor wants the Dutch ratification and the march money first |
| States General, 24 May 1748 | 925 | 454 of 474 (0.958) | He is to give the Empress Elizabeth the preliminary articles of peace and ask her to press Vienna to accede |
| De Swart, 4 June 1748 | 340 | 213 of 219 (0.973) | The peace is unwelcome in St Petersburg because it guarantees Prussia's possessions. Russia will not join in that guarantee and blames Britain |
| De Swart, 1 October 1748 | 543 | 362 of 370 (0.978) | Who pays for moving the sick of the Russian corps, and for straw for its horses. The convention, he says, promises chopped straw as fodder and nothing more |
| De Swart, Moscow, 27 March 1749 (added 26 Dec 2026) | 336 | 228 of 235 (0.970) | Russia asks Saxony to acknowledge the casus foederis and send the 8,000 men of the alliance if Sweden restores royal sovereignty when its king dies. De Swart expects little from Dresden |
| De Swart, Moscow, 24 July 1749, passage (added 26 Dec 2026) | 128 | 97 of about 110 (0.88), **read in part** | The Russian letters of recall are aimed at Livonian and Estonian subjects in French, Swedish and Prussian service. He will ask express leave for the officers in Dutch service |
| De Swart, 21 February 1750 | 746 | 522 of 529 (0.987) | Vienna and Dresden support Russia's proposal to Sweden, but Dresden avoids the guarantee of the Swedish succession. Both are annoyed that Denmark was told first |
| De Swart, 4 April 1750 (O.S. 24 March) (added 29 Dec 2026) | 1115 | 823 of 845 (0.974) | Bernes and Guy Dickens hand over Britain's accession papers; De Swart lobbies Bestuzhev, discusses Dutch accession terms (8,000 men or warships, or reciprocal cash), and Saxony refuses a French subsidy treaty |
| De Swart, 18 April 1750 (O.S. 7 April) (added 29 Dec 2026) | 813 | 545 of 553 (0.986) | Bestuzhev circulates Sweden's Vienna proposal to the Foreign Affairs College; Britain replies to Prussia's warning; Empress Elizabeth approves snubbing and dismissing the Prussian envoy in retaliation for Gross's treatment in Berlin |
| States General, 6 July 1750 | 234 | 155 of 157 (0.987) | He is to plead for the release of the Duke of Courland, whom Russia held |
| De Swart, 2 February 1751 (added 29 Dec 2026) | 1135 | 665 of 692 (0.961) | Empress Elizabeth reprimands the Grand Duchess (future Catherine II) for opposing the Holstein-Oldenburg exchange, telling her she was brought to bear children, not govern; the Grand Duke (future Peter III) signs full powers for Pechlin and obsesses over Oldenburg fortification plans |
| **all eleven** | **6868** | **4442 of about 4565 (0.973)** | |

Six of these words (all in the older eight documents) have one wrong figure, corrected by the README's rule for one-digit slips. Without them it is 4436 words (0.974 of the 4556 words on the images; 0.972 of about 4565), and every document except 24 July 1749 still passes 0.95. No figure is corrected in the three 1750-1751 letters added on 29 December 2026. The 24 July 1749 passage has 101 words on the image, 97 of them read; about nine more are lost with the head of a leaf and count as holes. `count.py` counts only the words on the images (4442 of 4556 = 0.975).

## How the cipher works

A number stands for a word, a phrase, a letter or a syllable. The clerk looked words up in an alphabetical book and spelled the rest.

- **Four series of words.** Numbers up to 999, with no mark, a bar above (written `-` here), a circumflex (`^`) or a small ring (`o`). The mark makes another number: 243 is not 243-.
  The words run from *accord* (201) through the series to the letter Z; names, months, numerals and titles follow in the ring series.
- **1 to 200 without a mark are letters and small syllables, in four tables.** A sign tells which table is in use: 125 (A), 154 (B), 25 (C) and 54 (D).
- A small clear letter after a number is an ending: 852s *jaar-s*.

Worked line, 21 February 1750, line 5 of scan 2 right (table B is in use for the numbers up to 200):

    392^    660  144-   7 33 32 55 133   403-        502-       621  144-   405^ 822            275  574^
    seggen  de   haere  r-o-o-m-s        Keyserlyke  Majesteit  dat  haere  sentiment + en (1)  al   te

    ... seggende Haere Rooms Keyserlyke Majesteit, dat haere sentimenten al te [suiver syn]
    (1) 822 is "employeren" in the book; 825 to 828 are all "en". A clerk's slip.

## The code book

**Nationaal Archief, The Hague, 1.10.29 (Fagel papers), inv. 1267**, catalogued as "Cijffers, ongebruikt" (ciphers, unused). The volume holds several ciphers.
This one is:

| what | scans |
|---|---|
| words 201 to 938o | 2 to 15 |
| letter table C (headed 25) | 20 right |
| letter table A | 21 right |
| letter table B (headed 154) | 22 right |
| letter table D (headed 54) | 38 right |

`key_book.tsv` is our copy: 4489 numbers, with the word written out, the spelling of the book and the scan.

- **It is the book of these letters.** A table had first been rebuilt from the letters and their clear copies (`key.tsv`), before the book was found. 1196 numbers stand in both, and
  1119 have the same word by a strict comparison. The other 77 are nearly all another form or spelling (*gefourneert*, *gefurneert*) or a clerk's slip. Books with the
  words shuffled inside each series agree at 43 at most (100 trials). `python targets/deswart1748/count.py --test` lists all of them.
- **Not legible in the book:** 209 to 212, 215 to 222, 225, 997^ to 999^, 1o, 5o, 13o to 15o, 21o, 22o; letters A 20, 24 and 55, C 10, D 1 and 51. The paper is worn, faded or torn there. For these a value from
  another letter is used where there is one, never a value from the letter being counted.
- 135o has no word in our copy of the book.
- **Date.** The marbled cover on scan 37, next to letter table D, has the label "Cijffer voor de Heer De Dieu, Extraordinaris Envoyé na het hof van Syne Keyserlyke Majesteit van Geheel
  Rusland. 1729." The book names Slingelandt as Pensionary (585o) and Fenelon as French ambassador (628o), which suits that time. So this is probably the cipher made in 1729 for Daniel de Dieu's
  mission to Russia, used again from 1747. That the cover belongs to these sheets is an inference.

## What was happening

- The Dutch Republic and Britain stood against France in the War of the Austrian Succession. By a convention for the supply of troops a Russian corps of 37,000 men reached the Rhineland in February 1748
  ([Treaty of Aix-la-Chapelle](https://en.wikipedia.org/wiki/Treaty_of_Aix-la-Chapelle_%281748%29), which names only Britain; the letter of 26 December 1747 shows that the Republic had to ratify too). That letter is about the start of the march.
- France, Britain and the Republic signed preliminary articles on 30 April 1748. They guaranteed Silesia to Prussia (same page). De Swart was told to present them in Russia, and his letter of 4 June 1748 reports how they were taken.
- The Chancellor is [Alexey Bestuzhev-Ryumin](https://en.wikipedia.org/wiki/Alexey_Bestuzhev-Ryumin), grand chancellor since 1744.
- The letter of 27 March 1749 reports a Russian memorandum to Saxony on the Swedish succession. Russia feared that at the death of King Frederick I the party allied with France and Prussia would restore royal sovereignty, against the oath of the successor Adolf Frederick; Russia asked its allies, Saxony among them, to declare the casus foederis. *Funke* is the Saxon legation counsellor in Russia, as the letter says. The clear copy leaves out the words *op de frontieren in Finland* that the cipher has. Background: [Frederick I of Sweden](https://en.wikipedia.org/wiki/Frederick_I_of_Sweden) (died 1751) and [Adolf Frederick](https://en.wikipedia.org/wiki/Adolf_Frederick,_King_of_Sweden), successor since 1743; the Russian position is De Swart's report.
- The letter of 24 July 1749 is about the Russian letters of recall (*avocatorien*) for subjects in foreign service, and the officers from Livonia and Estonia in Dutch service; a note of Bestuzhev of 16 September 1749 in the same folder (scan 19, in clear French) grants the seven officers leave to stay.
- The letter of February 1750 is about a Russian proposal for a convention with Sweden. *Panin* is [Nikita Panin](https://en.wikipedia.org/wiki/Nikita_Ivanovich_Panin), Russian minister at Stockholm from 1748. *Bernes* is the envoy of Vienna at St Petersburg, as the letter itself shows.
- The letter of 4 April 1750 (dated O.S. 24 March / N.S. 4 April on the signed second bifolium, with its two cipher bifolia bound out of order in `inv. 4080` as scans 31 right–32 left and 18 right–19 left) reports the conference where the envoys of Vienna and London (Bernes and Melchior Guy Dickens) presented Britain's papers for acceding to the 1746 Austro-Russian alliance. At their request De Swart lobbies Chancellor Bestuzhev — remarking *"pour lui enfariner la gueule"* ("to butter him up") that prompt conclusion will incline the next British Parliament toward future subsidies for Russia — while Bestuzhev refuses a separate British declaration on the secret articles (fearing Britain would show it to Frederick II of Prussia) and rejects obligations over Hanover without reciprocity, then sounds out De Swart on Dutch accession terms modelled on Russia's treaty with Saxony (8,000 men or warships against Russia's 12,000, or a cash commutation — which De Swart counters should be reciprocal in cash). Two complete contemporary clear copies stand beside it; the primary copy strikes through De Swart's candid remark *"en daer tegen valt in der daed oock niet veel te seggen"* ("and indeed not much can be said against that"), which the cipher and the second clear copy preserve intact.
- The letter of 18 April 1750 (dated O.S. 7 / N.S. 18 April) reports three developments: Bestuzhev has sent Count Tessin's letter to Count Barck (communicated confidentially by Vienna) into the public College of Foreign Affairs to build applause for Sweden's mediation proposal; British envoy Guy Dickens has received Prussia's declaration in London (warning Frederick II will aid Sweden if Russia attacks) and George II's reply; and in utmost secrecy De Swart reports that Empress Elizabeth has approved granting Easter audience to the newly arrived Saxon envoy while keeping the Prussian envoy waiting and preparing to dismiss him in retaliation for the poor treatment of Russian envoy Gross in Berlin (delayed a month or two so Gross can first be recalled). De Swart warns that St Petersburg is pushing matters too far and will not desist *"tot dat men eens op de vingeren krygt"* ("until they once get rapped on the knuckles").
- The letter of 2 February 1751 reports a sharp court clash at St Petersburg over the long-running negotiation to exchange Grand Duke Peter's Duchy of Holstein-Gottorp for Denmark's Counties of Oldenburg and Delmenhorst. Empress Elizabeth has her Mistress of the Household reprimand Grand Duchess Catherine (the future [Catherine the Great](https://en.wikipedia.org/wiki/Catherine_the_Great)) for encouraging the Grand Duke's obstinacy on behalf of Prussia and Sweden — telling her she was brought to Russia only to bear children with her husband, of which nothing had been seen in seven years, and not to imagine she would govern there. Catherine keeps to her chamber in tears of fury, while Grand Duke Peter (the future [Peter III of Russia](https://en.wikipedia.org/wiki/Peter_III_of_Russia)) immediately yields, issues full powers to his Holstein Privy Councillor [Johann von Pechlin](https://en.wikipedia.org/wiki/Johann_von_Pechlin), and spends whole days drawing gates, barracks, and cavalry stables on Denmark's polished plan of Oldenburg. Peter also relieves Prince George/Augustus of Holstein-Gottorp of the stadtholdership of Holstein and settles 40,000 rixdollars of a 340,000-rixdollar family claim; De Swart intervenes to prevent the recall of Schild from The Hague (whose patron's name *Augusti* the Hague clerk anonymized as *Prins &c.* in the clear copy).
- De Swart asked for a new cipher on 9 December 1747, because "Goldbach" was deciphering letters in St Petersburg (Nationaal Archief 1.10.29 inv. 3960, scans 22 right and 23 left; that letter is in his older code and is not part of this folder). The oldest letter in this
  code that we know is dated 17 days later. That the complaint led to the change is a guess, and a letter of 20 April 1748 still has the older code. The letter of 2 February 1751 shows this 1729 code book was still in active use into early 1751.

## The count

`count.py` counts a word as read when every group has a value and the values joined give the word. The values come from the code book, and for the few numbers that the book no longer shows from the *other* letters.
A phrase with one number (*haer hoog mogende*) is one word. A word that the numbers do not give stands in brackets in the reading, from the clear copy, and counts as a hole.

| | words | from the book | with 500 shuffled books, best | without the book: other letters only |
|---|---|---|---|---|
| 26 Dec 1747 | 381 | 378 | 10 | 258 (0.677) |
| 24 May 1748 | 474 | 454 | 10 | 284 (0.599) |
| 4 June 1748 | 219 | 213 | 5 | 161 (0.735) |
| 1 Oct 1748 | 370 | 362 | 9 | 249 (0.673) |
| 27 Mar 1749 | 235 | 228 | 5 | 164 (0.698) |
| 24 Jul 1749 | 101 | 97 | 3 | 69 (0.683) |
| 21 Feb 1750 | 529 | 522 | 12 | 397 (0.750) |
| 4 Apr 1750 | 845 | 823 | 21 | 591 (0.699) |
| 18 Apr 1750 | 553 | 545 | 12 | 401 (0.725) |
| 6 July 1750 | 157 | 155 | 8 | 110 (0.701) |
| 2 Feb 1751 | 692 | 665 | 15 | 483 (0.698) |

The last column shows what could be read without the book, with no value counted on the letter it comes from. It is lower than the bar in every letter, so the book decides the result.

The words of the readings are in the spelling of the code book, not of the clear copies.

## The first table, tested before the book was found

The first version of this folder had a table made from the resolutions of May 1748 and July 1750 alone (`key_1748.tsv`, `key_1750.tsv`, kept unchanged). It was frozen and applied to the four letters before
their clear copies were set beside them. The pass mark was written first: at least 0.90 of the groups with a value right, and at least five times the best of 500 shuffled tables. All four passed.

| letter | groups | right | different | best of 500 shuffled tables |
|---|---|---|---|---|
| 26 Dec 1747 | 553 | 242 | 1 | 29 |
| 4 June 1748 | 340 | 90 | 1 | 10 |
| 1 Oct 1748 | 543 | 266 | 4 | 32 |
| 21 Feb 1750 | 746 | 410 | 11 | 50 |

The freeze is a local record without an outside time stamp. The first page of the clear copy of 1750 had been in view when the scans were opened, and three of its groups were known; those are left out.

## Clerks' slips

**One figure wrong, corrected and counted** (`slips.tsv`; the other groups of each word come from the book):

| word | letter | written | meant | on the image |
|---|---|---|---|---|
| *consul* | Dec 1747 | C 100 *m* | 160 *n* | looks like 100; the middle figure could be a 6 |
| *situatie* | May 1748 | A 135 *c* | 130 *e* | plain |
| *atentie* | May 1748 | B 177 *m* | 117 *a* | plain |
| *preliminairen* | June 1748 | D 10 *b* | 11 *e* | plain |
| *sentimenten* | Feb 1750 | 822 *employeren* | 825 to 828 *en* | plain |
| *prudentie* | July 1750 | C 41 *en* | 31 *u* | plain |

**Not corrected, left open.** What was meant is inferred from the order of the book.

- A mark missing or wrong: 723 for *of*, 243, 322, 392, 438 and 739 in May 1748, 43^ for *by de*, 324o for *zal*, 322- for *zaken*, 535^ for *Saxen* (535o), 411^ for *komen* (411-).
- A wrong ending or number: 485^ *souden syn* for *soude syn* (October 1748, July 1750), 588- *mogen werden* for *mooge werden*, 871^ *vervolgen* for *vervolg*, and *bewus* for *bewust*, with the *t* missing.
- *My* written with the number of *myn* or *myne* (558-, 559-), in four letters.
- Another word of the book: 690 for *van* and *maar*, 693 for *van de*, 652 for *de*, 393- *konnen* for *kennen*, 583- *moeten hebben* for *moet*, 923- for *paarden* (932-), 227 *aen myn* for *aan my*, 915o *negentien* for 20.
- Letters inside a word: *barriere*, *consistentie*, *accessie*, *vereffenen*, *volmaakte*, *geaffecteert*, *erkennen*, and *uitmarch*, where the *m* is missing.
- In June 1748 a stray *n* before *gebleeken*, `[?]` in the reading.
- 770o is *de Coninginne van Groot Brittannien* in the book; the May 1748 letter uses it for *Groot Brittannien*.
- In 4 April 1750, 18 April 1750, and 2 February 1751 (50 slip holes across the three letters, none corrected): *my* written *myn* (558-, six times); omitted or wrong marks (666 for 666- *niet* three times, 369 for 369^ *schuld*, 548^ for 548o *Dresden*, 863^ for 863o *Augusti*, 275^ for 275- *ick*, 451o for 451^ *soo lange*, 393o for 393^ *gesegt*, 546^ for 546- *met*, 692 for 697^ *van dese*, D 139 for 139- *hadde*, 150o for C 150 *r* in *Bark*, 112- for D 112 *o* in *pousseert*); wrong whole-word or transposed numbers (659 for *van*, 670^ for 690^ *van*, 660 for *gedagten*, 665- for 565- *minder*, 473- for 437- *laten*, 453 for *en*, 723- for 739- *om* in *Hertogdom*, 64^ *prætensie* for *pretende*, 187- *hebben geweest* for *hebben*, stray B 80 and 661); spelling/compounding quirks (*reciproque+tyd* for *reciprociteit* twice, *kan* missing *t*, *Bvuhl* for *Brühl*, *audienpie* for *audientie*, *allem* for *aller*, *Furst+in+o+e*, *Gouverneur+en*, *rasernxe*, *verwisselenge*, *expitatie*, *citadeelle*, *b+oud* for *bouwt*, *adMinisteratie* twice, *rr* for *rs*, *schuld* without *-en*, *ogbekent* [blotted 77/17], *schld* missing *i*).

## Where the letters differ from the clear copies

The clerks in The Hague often changed a word. The readings keep what the cipher has. Examples: *Groot Brittannien* where the clear copies have *Engeland* (December 1747, June 1748); *senden* for *stellen*, *komen* for *gaan*;
*secreetste missive* for *secrete*; *den twee en twintigste dito* for *20 dito* (February 1750).

**The date of the letter of 1750.** Its clear copy is headed 1745. That is a mistake: the signed letter in cipher and the end of the same clear copy have 21 February 1750, and Panin was not in Stockholm before 1748.

## Source

Nationaal Archief, The Hague; open scans on the archive's site. No images are included here.

| document | cipher | clear copy of the time |
|---|---|---|
| 26 December 1747 | 1.10.29 inv. 3960, scans 25 right, 26 left, 28 right | same, 26 right to 27 right |
| 24 May 1748 | 1.01.02 inv. 4393, scans 208 right to 210 left | 1.01.02 inv. 4703, scans 374 left to 376 left |
| 4 June 1748 | 1.10.29 inv. 4010, scans 14 right, 15 left | same, 15 right, 16 left |
| 1 October 1748 | 1.10.29 inv. 4010, scans 22 right (clear), 23 left, 27 right | same, 23 right, 24 left, 26 right |
| 27 March 1749 | 1.10.29 inv. 4041, scans 8 right, 9 left | same, 7 right, 8 left ("Ontcijfferde Missive") |
| 24 July 1749 | 1.10.29 inv. 4041, scans 11 right, 12 left (inside a clear letter) | same, 12 right, 13 left |
| 21 February 1750 | 1.10.29 inv. 3893, scans 2 right to 3 right | same, 1 right, 2 left, 4 right |
| 4 April 1750 (O.S. 24 March) | 1.10.29 inv. 4080, scans 31 right, 32 left, 18 right, 19 left | same, 19 right to 21 right; second copy 23 right to 25 left |
| 18 April 1750 (O.S. 7 April) | 1.10.29 inv. 4080, scans 44 right, 45 left, 47 right | same, 45 right to 46 right |
| 6 July 1750 | 1.01.02 inv. 4415, scans 44 right, 45 left | 1.01.02 inv. 4707, scans 219 left (foot) to 220 left |
| 2 February 1751 | 1.10.29 inv. 4080, scans 4 right, 5 left, 7 right | same, 5 right to 7 left |

Marcellus de Swart was resident in Russia from 1733 and extraordinary envoy from 1747 to 1760, according to the archive's
[inventory of the legation in Russia](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.13) (1.02.13, section II). He is not the Johan Isaac de Swart of `../deswart1782`.

## Who read it before

- **The clerks of the time.** The office of the griffier (secretary) of the States General deciphered De Swart's nine letters; each has its contemporary clear copy beside it. The two resolutions stand in clear
  in the secret registers. All eleven clear copies are transcribed in the `*_clear_copy.txt` files.
- No earlier printed edition was found in short web searches. The literature was not searched systematically.

## What was checked

- Every group of cipher was transcribed twice from the images by AI readers, the second without sight of the first. They differed only at three marks. Those were settled by shape on the image; two of them were changed back after
  the clear copies had been opened, and are listed below.
- A second agent, who had not made the copy of the code book, read 200 of its words (chosen at random) and the four letter tables from the images before opening our copy: all 200 words and all 776 letters that both could read agree. It then
  recounted the six documents with its own program and got the same figures (25 Dec 2026). On 26 Dec 2026 another agent that had built nothing recounted the two letters of 1749 with its own program (228 and 97, the same open words), compared all 464 of their groups and every line of their clear copies with the scans (one clear-copy word corrected, outside the cipher: *konnen*), and noted that four of the 228 words in March use values from the other letters where the book is worn (211 twice, A 20, A 24): with the book alone March reads 224 of 235 (0.953). It asked for five words to be opened that had been counted with a wrong ending; they are open now.
- `python targets/deswart1748/decode.py --check`, `count.py --check` and `python docs/_replay.py deswart1748 --check` all pass.
- **The two letters of 1749 (26 Dec 2026).** Both transcribed twice blind from the full-size scans (787 groups in the three cipher letters of inv. 4041, with the letter of 7 January 1749, which is in another code: see below). The two copies agreed at 750 of 824 places; every difference was settled on enlarged crops by a third reader before any decoding (the main question was a struck 9 against a struck 0, which matters only in the January letter). The letters were then decoded with the book unchanged. Shuffled books give at most 5 and 3 words.
- A context test (research method of 26 Dec 2026) was run on the open words after the count, and does not change it: three places in March and one in July are probably marks the image does not show or that the clerk left off (481 for 481^ *soude*, 56^ for 56o *uyterste*, 411 for 411- *komen*, 127 for 127- *groot*); with them the two letters would read 231 of 235 and 98 of 101.
- **The three letters of 1750-1751 in inv. 4080 (29 Dec 2026).** All three transcribed twice blind from the 2400-2600 px scans (3,074 positions across 160 lines: 1,087/1,117 = 97.3% agreement on 4 April 1750 [493/504 on scans 31R-32L + 594/613 on scans 18R-19L]; 805/817 = 98.5% on 18 April 1750; 1,117/1,140 = 98.0% on 2 February 1751; combined 3,009/3,074 = 97.9%). All 65 disagreements were settled by ink shape on enlarged crops and hashed before any decoding. After decoding with the unchanged `inv. 1267` book (plus other-letter `key.tsv` fallbacks for worn book entries; with `key_book.tsv` alone the three letters still read 817/845 = 0.967, 539/553 = 0.975, and 661/692 = 0.955), 36 tokens whose initial reading clashed with the clear copy were inspected at 4x zoom: 19 places in 4 April 1750, 7 in 18 April 1750, and 10 in 2 February 1751 showed the expected mark or digit plainly in the ink (mostly peaked circumflexes and small rings written on the tall stem of `6`, gutter-edge `0`s on scan 32 left, and curved `3` vs `5` shapes) and are recorded under Transcription doubts below; all remaining 50 slip words and 7 worn-book words stay open as holes. Shuffled books give at most 21, 12, and 15 words (500 trials).
- No person has checked the transcription or the readings.

## Remaining gaps

- 24 July 1749: about nine words (the clear copy: *voor de opgegeve Officieren eene expresse permissie zie te*) are lost with the head of scan 12 left under a water stain; one group beside the loss is {13|15} - blocker: illegible; the original, under better light, might still show the groups. They count as nine holes, an estimate from the clear copy: the letter reads 97 of about 110. The table of `count.py` has only the 101 words on the image

- 103 words with a slip that the one-digit rule does not cover (10 of them in the letters of 1749, 19 in 4 April 1750, 7 in 18 April 1750, and 24 in 2 February 1751), or with a wrong whole-word number (listed above) - blocker: open-codes; the numbers are plain on the images and the book is legible there, so the clerk's intention can only be taken from the clear copy
- 11 words with a number that is worn or torn away in the book: 212 (*aen zijn Ed*, March 1749), 215 (*aangaan*, 4 April 1750), 217 (*aangaande*, October 1748), 220 (*aen*, 4 April 1750; *aen haer*, 18 April 1750; *aen haere*, February 1751), 222 (*aan hem*, February 1750), 15o (*vragen*, 4 April 1750), A 55 (*b* in *uytgeborsten* and *Oldenburg*, February 1751), D 1 (*brengen*, June 1748) - blocker: illegible; a second copy of the book would settle them. De Swart's own copy may be among the ciphers in 1.02.13 inv. 66 (three volumes, 1750 to 1751) or De Dieu's in inv. 84 (1744); neither is scanned
- 22 other numbers of the book that are not legible - blocker: illegible; no word of these letters is left open by them

## Escalation

- [x] siblings: the table of each letter was tried on the others; `../deswart1782` has a different code
- [x] clear-pages: the clear copies of all eleven found and transcribed
- [x] known-keys: the volumes of code books in 1.10.29 (inv. 1207 to 1267) searched; the book is inv. 1267
- [x] print: two web searches only; no edition found
- [x] key-rebuild: `key.tsv` from the letters, then `key_book.tsv` from the book
- [x] retry: every line of cipher transcribed a second time; every open word looked at again on the image

## Transcription doubts

- 13 (4041-0012L line 1) - read: 13; checked: image, transcription (second figure faded on a stain, 3 or 5; table B gives y either way; beside the lost head of the page)
- 481 (4041-0008R line 7) - read: 481; checked: image, decode, transcription (a hooked stroke above may be a caret, which would give 481^ *soude*, the word of the clear copy; both readers took it for the tail of the 9 above)
- 56^ (4041-0008R line 13) - read: 56^; checked: image, decode, transcription (caret or small ring; 56o is *uyterste*, the word of the clear copy)
- 411 (4041-0008R line 14) - read: 411; checked: image, decode, transcription (the stroke above is the tail of 19's 9; 411- is *komen*, the word of the clear copy)
- 127 (4041-0011R line 5) - read: 127; checked: image, decode, transcription (no bar seen; 127- is *groot*, the word of the clear copy)
- 76 (4393-0209L line 10) - read: 76; checked: image, decode, transcription (ink strokes above the 7, a struck-out bar or a smudge; *a* in *la Ville*)
- 34 (4393-0209L line 13) - read: 34; checked: image, decode, transcription (the 3 written over another figure; *o* in *superioriteit*)
- 770o (4393-0209L line 25) - read: 770o; checked: image, decode, transcription (last figure corrected; *Groot Brittannien*)
- 19 (4393-0208R line 2) - read: 19; checked: image, decode, transcription (the 9 written over a 3; *e* in *Veneris*)
- 101 (4393-0209R line 10) - read: 101; checked: image, decode, transcription (small damage on the last two figures; *s* in *Rus*)
- 781 (4415-0044R line 8) - read: 781; checked: image, decode, transcription (the 1 written over a 2, with a dot; *Weenen*)
- 100 (3960-0026L line 14) - read: 100; checked: image, decode, transcription (the middle figure could be a 6; *n* in *consul*)
- 605^ (4010-0014R line 5) - read: 605^; checked: image, decode, transcription (the 0 is open; second choice 615^)
- 680 (4010-0015L, second line from the bottom) - read: 680; checked: image, decode, transcription (a short dash above is the tail of the 9 in the line above)
- 208 (4010-0027R lines 5 and 10) - read: 208; checked: image, decode, transcription (blotted middle figure in line 5; in line 10 the arch is the loop of the 8, not a mark)
- 16 (4010-0027R line 16) - read: 16; checked: image, decode, transcription (a pale stroke crosses the 6; first taken as 16^, changed back when the clear copy was read; *r* in *stroo*)
- 571 (3893-0003L line 22) - read: 571; checked: image, decode, transcription (a very pale line above, most likely an erased bar; first taken as 571-, changed back when the clear copy was read; *contrarie*)
- 480^, 740-, 666-, 304o (4080-0032L.03, 32L.05, 32L.06, 32L.11) - read: as given; checked: image, decode, transcription (4x crops confirmed gutter-edge `0` on `480^` and `740-`, horizontal bar across all three `6` stems on `666-`, and curved `3` of Pass A's blind `304o`; *soude*, *om dat*, *niet*, *de Vice Cancelier*)
- 692 (4080-0032L.12 last token) - read: 692; checked: image, decode, transcription (third digit tucked at gutter crease with no visible caret; clear copy has *van dese* [697^]; kept as 692 and left open as a hole)
- 864^, 317, 702^, 325^, 213-, 31, 399o (4080-0044R.04, 45L.13, 45L.22, 45L.22, 47R.01, 47R.03, 47R.04) - read: as given; checked: image, decode, transcription (4x crops confirmed peaked caret on the `6` stem of `864^`, bold carets over `702^` and Pass B's `325^`, and curved `3` shapes on Pass A's `317`, `213-`, `31`, and `399o`; *vertrouwen*, *als*, *van hier*, *sal*, *het*, *g* in *mogt*, *Berlin*)
- 150o, 112- (4080-0044R.03, 47R.05) - read: as given; checked: image, decode, transcription (visible ring/dot on `150o` and short bar over `2` on `112-`, where plain C 150 *r* and D 112 *o* would give *Bark* and *pousseert*; kept as written and left open as holes)
- 762o, 161o, 765o (4080-0018R.05, 18R.12, 19L.09) - read: with ring; checked: image, decode, transcription (small ring sitting directly on the top of the `6` stem; first read plain or `^`, confirmed as `o` on 4x crops; *Engeland*, *wegens*, *Coning van Groot Brittannien*)
- 690^, 624^, 661^, 689^, 681^, 661^ (4080-0018R.08, 18R.14, 18R.20, 19L.07, 19L.08, 19L.12) - read: with caret; checked: image, decode, transcription (sharp peaked caret written directly on the tall `6` stem, blotted at 18R.20; Pass A read four of these with `^` blind, all confirmed on 4x crops; *van*, *toe*, *tractaet*, *van*, *twyffelen*, *tractaet*)
- 666-, 13-, 387-, 157, 658-, 98 (4080-0018R.13, 19L.03, 19L.05, 19L.07, 19L.09, 19L.09) - read: as given; checked: image, decode, transcription (4x crops confirmed bar on 666-/658-, curved 3 on 13-, 387-/157 from Pass A, and closed 8 loop on 98; *niet*, *geld*, *kan*, *h* in *scheen*, *genomen*, *s* in *sterk*)
- 639-, 276, 267o, 696-, 189-, 667, 235, 277-, 618^, 666 (4080-0004R.01, 04R.05, 04R.05, 04R.07, 04R.09, 04R.14, 05L.05, 05L.05, 05L.05, 07R.06) - read: as given; checked: image, decode, transcription (4x crops confirmed curved 3 on 639-, ring on 267o, bar on 696-, closed 8 on 189-, no bar on 667/666, flat-top 5 on 235, caret on 618^, and 276/277- from Pass A)
- 77 (4080-0007R.05 token 20) - read: 77; checked: image, decode, transcription (first digit blotted at top, 77 or 17; C 17 = *n* would give *onbekent*; kept as 77 and left open as a hole)
- 690^ interlinear insertion (4080-0005L.20 between 202- and 210-) - read: 690^; checked: image, transcription (marked by scribe with matching double-tick insertion marks)

## Related

- The letter of 7 January 1749 in the same folder (inv. 4041, scans 1 right and 2 left, clear copy 2 right and 3 left) is in De Swart's older code, the register of Mr Calkoen (`../deswart1745`). It is not part of this folder.

- `../deswart1782`: Johan Isaac de Swart's despatches from St Petersburg of 1782 and 1787, read there with the 1765 code book of the legation. The system is of the same kind, but the book is another.
