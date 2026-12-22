# Theodore Brasser to Johan de Witt, Hameln, 3 July 1672: Waldeck offers to raise a corps for the Dutch (Nationaal Archief 3.01.17, inv. 1624)

Status: read in part by the strict count, 187 of 198 cipher words (94.4%). The sense is complete: the eleven holes are nine slips of the writer, one letter in the fold and one letter that may be t or b; a second copy has all eleven words. Not in the catalogue before.
Key state: recovered. Five pairs of letters change places; the other letters stay as they are. No code words, no nulls, word gaps kept.

## How the cipher works
Five pairs of letters change places: a and b, e and t, i and l, g and o, r and u. All other letters stand for themselves. The same table writes and reads. u and v are one letter, so a double r is w, and a double l is ij. The gaps between words are kept.

It looks like a foreign language, not like a cipher: the common letters are all swapped, but n, d, s, h and m are where they belong.

Part of line L12, checked on the photograph:

| cipher | gm | ln | hgiibnde | dggu | et |
|---|---|---|---|---|---|
| letters | om | in | hollandt | door | te |
| English | in order | into | Holland | through | to |

The next word is *breeken*, written with a slip (the key gives "brieken"): "to break through into Holland". In the States General's copy of the same report this name is a number, and their clerk left it blank.

## What was happening
On 12 June 1672 a French army crossed the lower Rhine and overran the eastern provinces. The Dutch let in the water, and from 22 June the floods held the French off Holland. [1] Brandenburg had promised help, and an army of the Emperor was to gather. [1]

Theodore Brasser was the States General's envoy to the dukes of Brunswick-Lüneburg. [2] He wrote from Hameln. Count Georg Friedrich of Waldeck had served the duke of Celle, knew De Witt well, and had argued for an alliance against France. [3] He also held the county of Culemborg in the Netherlands [3]; the lands "in Neder" of the letter probably include it (our inference). Here he offers to raise troops in Germany, and warns that ice will open the way into Holland.

De Witt had been badly wounded in an attack on 22 June [1]; the clear part of the letter opens with it ("Het verfoeijelijck feit aen U Ed. Gestr. geperpetreert", scan 139). He resigned on 3 August and was killed on the 20th. [1] In September Waldeck took his oath to William as field marshal. [3] At the end of December the floods did freeze, and the French marched on The Hague. [1]

[1] *Rampjaar*, https://en.wikipedia.org/wiki/Rampjaar (read 21 Dec 2026). [2] Nationaal Archief, inventory 3.01.17, heading of inv. 1623-1624. [3] P. L. Müller, *Allgemeine Deutsche Biographie*, "Georg Friedrich, Fürst von Waldeck", https://de.wikisource.org/wiki/ADB:Georg_Friedrich_(Fürst_von_Waldeck-Pyrmont).

## What did not go to plan (read first)
- **The key was seen with the text already known.** We had read the States General's copy of the report first (below). When this letter turned up, "Dtn oubrt rbn rrbidtck" was recognised as "Den grave van Waldeck", and the swaps were read off. The solver was run afterwards. It gives the same key from the letters alone, but it was not the first way in.
- **The first count was too high.** It stood at 189 (95.5%). The first reader had copied "offereert" (L10) as it should be; the second had "gfftultue", which gives *offeriert*. At the archive's full resolution the second reader is right: one bar crosses both letters of a double t in this hand ("mttntndt", same line), and here the first stem has none. It is a slip of the writer and a hole.
- **One word that was counted is now a hole.** In "geven" (R02) the second letter may be t or b. Both transcribers marked it doubtful. On the archive's full image (5,000 pixels wide) it has a closed loop at the foot, like the b of "dbe" in the same line; this writer's final t sometimes has the same loop. The shape cannot decide it, and choosing t because "geven" makes sense would be reading toward the sense. It is counted as a hole, as the other doubtful letter is ("saecken"). Counted as read, the share would be 94.9%.
- **No part of the text was held out.** The passage is short and was all in view.

## Documents
| | where | what |
|---|---|---|
| the letter | Nationaal Archief, The Hague, 3.01.17 (Grand Pensionary De Witt), inv. 1624, scans 139 right to 141 left | Brasser to De Witt, signed, "Hamelen den 3 July 1672"; clear, with one passage in cipher on scan 140, 33 lines. No decipherment stands on it. The clear part is not transcribed here |
| second copy | Nationaal Archief 1.01.02 (States General), inv. 11670, scans 0421R-0423L | the same report to the States General, same day, received 14 July; a clerk's copy in a register, in a number cipher, followed by the clerk's decipherment |

Both are on the archive's site in open viewing. The inventory number 1624 was looked through, all 184 scans, by machine text recognition for this cipher; only scan 140 answered. That method can miss a line or two.

## The second copy
The register copy has a different cipher: numbers going down from 31 = a to 9 = y, with a few larger numbers for whole words. We read it from the numbers before finding that the clerk's decipherment follows it with the note "naer het cijffer geaccordt", agreed with the cipher. From the numbers alone 179 of its 208 words are read; three code words come from the clerk. It is given in `parallel/` as a witness. It is not counted here.
- **It bears out this reading.** 95.6% of the letters agree in order (`parallel/compare.py`); the best of 1,000 keys with shuffled values reaches 32.0%.
- **This letter fills the clerk's blank.** He wrote "om in ____ door te breecken" for the number 65. It is Holland.
- **It corrects the clerk.** He has the lands lost "soo wel in Weden als in gulickerlant". The W is the same as in his "wel" just before it (checked on the archive's full image). "Weden" makes no sense here. This letter has "in neder als gvlicker landt": in the Netherlands and in Jülich. The numbers of the register copy itself give the same, "in neder alr in gvlickerlandt" (r for s in the third word), so the error is in the clerk's decipherment, not in the cipher.
- The eleven words that are holes in this letter all stand in the register: saecken, des, waer, offereert, breecken, geven, crychsvolck, staet, ick, by, howde. ("offereett" there has a slip of its own, in another letter.) They stay holes here, since the count is of what this letter's key gives.

## How the key was found
1. Recognised from the text of the second copy, as said above.
2. Solved again from the letters alone (`solver/solve.py`, `solver/solve.log`): annealing on 4-grams of Dutch register text of the time, machine-read by the archive's own project, about 101,000 words, without the pages of this report. All 16 starts give the value of `key.tsv` to all 1,104 letters, score -2.358 per letter; five shuffles of the same letters reach -4.777 at best.
3. `docs/_validate.py`: pass.
4. The key is Brasser's own. On 12 January 1672, from Rhenen, he offered De Witt the cipher he had used the year before, "het welcke onder aen desen jegenwoordighe gestelt sal sijn", and wrote at the foot: "van dit Cyffer bedieden de consonanten de vocalen, et vice versa de vocalen de consonanten. Ba-te-li-go-ru" (3.01.17 inv. 1624, scan 2; checked on the image). Those are the five swaps of `key.tsv`. We found this page after the key was in hand. De Witt's office used the same key to decipher Brasser's other letters (see "Who read them before").

## What the letter says
Waldeck has asked Brasser whether the States General would let a corps be raised in Germany at their cost, in the name of some prince, next to the troops of the Emperor and of Brandenburg and the goodwill of "these princes", which does nothing. He offers his service. He expects the winter to make it easier for the enemy to break into Holland and attack the great towns over the ice. He also asks that his own interests be remembered in war or peace: he has lost lands in the Netherlands and in Jülich that he could have kept by standing aside.

"Sijne Ex." is Waldeck. "These princes" are taken to be the dukes of Brunswick-Lüneburg, at whose courts Brasser was.

## Who read them before
De Witt's office had the key and used it: Brasser wrote to De Witt in this cipher through 1671 and 1672, and on most of those letters (3.01.17 inv. 1623 and 1624) the decipherment stands between the lines or in the margin in another hand, with this key (checked on inv. 1624, scan 9: "rubnckullck" with "Vranckrijck" in the margin, "hbtu hg mg rbn" with "Haere Ho: Mo: van" above it, "otrgiotn" with "gevolgen"). This letter of 3 July has no decipherment on it. The text itself was read in July 1672 by the States General's clerk, in the other cipher. We found no print of either: five web searches, and the repository's own catalogue, leads and targets. R. Fruin and N. Japikse, *Brieven aan Johan de Witt* (Werken van het Historisch Genootschap, 1919-1922), is the likeliest place for a print; we found no free full text of it and have not seen it. Nor have we seen R. Peeters and I. Huysman, *Johan de Witt en het Rampjaar* (2022), a selection of letters.

## Conventions
The reading keeps the spelling of the key. A bracket marks a hole. `count_words.py` counts the words as Brasser spaced them ("indesen", "dochniet" and "homo" are one each, since he wrote them so). `decrypt.py` writes the unedited output; `replay.py` checks the reading against it.

## Corrections in the reading, each counted as a hole
| place | key gives | read as | ground |
|---|---|---|---|
| L07 | ees | [d]es | slip of the writer |
| L09 | watr | wa[e]r | slip: e written for t |
| L10 | offeriert | offer[e]ert | slip: l for t |
| L12 | brieken | br[e]eken | slip: l for t |
| R03 | criichsvoix | crijchsvo[lck] | slip; "lx" is plain |
| R05 | staen?c | Stae[t] | a letter written over, and a raised c |
| R06 | lck | [i]ck | "ick" left in clear |
| R09 | gii | [b]ij | slip: o for a, by a wiped letter |
| R16 | howee | how[d]e | slip: t for d |

## Transcription doubts
Two AI readers transcribed the page, the second without seeing the first or knowing the text. They differ in eight places. The image bore out the second reader at L10 ("gfftultue") and R15 ("mtuletutn", a typing slip of the first), and the first at L07 (ck, not ch), R08 (x, not n) and R10 (e, not c). R16 is ck or ch in a word that is a hole. Two are only word gaps (R10, R17). The second reader put a mark of doubt or of overwriting on about 30 words; those not listed here agree with the first reading.
- k (L02, "saecken") - read: k; checked: image, decode, transcription; cut by the fold. Counted as a hole.
- t (R02, "geven") - read: t; checked: image, decode, transcription; b is possible (the key would give "gaven"); both readers marked it. Counted as a hole.
- u (R03, "crijchsvolck") - read: u; checked: image, transcription; the second letter could be a closed a. The word is a hole in any case.
- n (R05, "staet") - read: n; checked: image, decode, transcription; written over another letter, with a raised c after it. A hole.
- e (L09, "waer") - read: e; checked: image, decode, transcription; both readers have e where t is meant. A hole.
- x (R08, "Ex.") - read: x; checked: image, decode, transcription; with a curl above it, an abbreviation for *Excellentie*; the second reader has n.

## Remaining gaps
- "saecken" (L02), one letter in the fold - blocker: needs the leaf or a new photograph of it.
- "geven" (R02), a letter that may be t or b - blocker: the image is sharp; the form itself is ambiguous in this hand. Only another writing of the same word by Brasser in this cipher could show his habit; the second copy shows what was meant.
- Nine words with a slip of the writer (L07, L09, L10, L12, R03, R05, R06, R09, R16) - blocker: nothing outside can lift them; the second copy shows what was meant.

## Escalation
- [ ] siblings: inv. 1622, 1623 and 1624 were looked through page by page (21 Dec 2026). Brasser used this cipher in his letters to De Witt from January 1671 (inv. 1623, 22 pages) to July 1672 (inv. 1624, 37 pages); inv. 1622 has none. Most carry a decipherment of the time. Without one: inv. 1624 scan 110 (right page, a letter of about May 1672), scans 33-34 (a duplicate of the letter of 26 January/5 February 1672, whose original on scans 25-27 is deciphered) and this letter; scan 129 (17 June 1672) has no decipherment over the cipher, but a duplicate of the letter in clear follows on scans 130-131. These letters are not yet transcribed or counted here.
- [x] print: two web searches; Japikse's edition not opened.
- [x] known-keys: not needed; the swap table is complete for the letters that occur.
- [x] retry: the places in the two tables looked at again on enlarged crops, L01-L04, L10-L12 and R01-R05, 21 Dec 2026; then every hole and both doubtful letters again on the archive's full image (5,000 pixels), by a second session that did not make the transcriptions. That look made R02 a hole and confirmed the other ten.
- [x] check: an AI agent that did not build the folder (it had made the second transcription) recounted it, compared reading and translation, and reran the scripts; its corrections are in.

## Provenance and licence
Photographs: Nationaal Archief, The Hague, not included. Reading, key and notes: Andrew Beling (ajbeling), with AI agents.
