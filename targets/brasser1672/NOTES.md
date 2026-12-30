# Theodore Brasser to Johan de Witt, 1672: four letters in his letter-swap cipher, among them Waldeck's offer of 3 July (Nationaal Archief 3.01.17, inv. 1624)

Status: read in part (since 30 December 2026 the letters of 21 June and 9 February 1672 are read; 279 of 294 cipher words over the four letters, 254 by the key alone). With the States General clerk's decipherment of the parallel 3 July 1672 report (`parallel/decipherment_1672.txt`), the main 3 July letter reaches 197 of 198 cipher words (0.995, 1 hole: `[?simpelijck]`, where the States General copy has *simpel*), and the four letters together reach 268 of 294 (0.912); see "Recount of 30 December 2026". By the strict key-alone count: 254 of 294 cipher words (86.4%) over the four letters, and 183 of 198 (92.4%) on the 3 July letter. Its sense is complete: the fifteen key-alone holes are eleven slips of the writer, one letter in the fold and three letters that could not be settled on the image (t or b, m or n twice). Not in the catalogue before. Three of the four could be read in 1672: the 3 July report in the States General's deciphered copy, the June letter in its clear duplicate, the February duplicate in its deciphered original. Only the May letter had no reading of its time.
Key state: recovered. Five pairs of letters change places; the other letters stay as they are. No code words, no nulls, word gaps kept.

30 December 2026: 21 June (37 of 39) and the duplicate of 9 February 1672 (17 of 17) set to read by the rule of issue #4889 (words given by a clear copy of the same message count). June needs the short-text floor (2 holes under 40 words). 3 July and 7/17 May stay read in part.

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
- **One word that was counted is now a hole.** In "geven" (R02) the second letter may be t or b. Both transcribers marked it doubtful. On the archive's full image (5,000 pixels wide) it has a closed loop at the foot, like the b of "dbe" in the same line; this writer's final t sometimes has the same loop. The shape cannot decide it, and choosing t because "geven" makes sense would be reading toward the sense. It is counted as a hole, as the other doubtful letter is ("saecken").
- **No part of the text was held out.** The passage is short and was all in view.

## Documents
| | where | what |
|---|---|---|
| the letter | Nationaal Archief, The Hague, 3.01.17 (Grand Pensionary De Witt), inv. 1624, scans 139 right to 141 left | Brasser to De Witt, signed, "Hamelen den 3 July 1672"; clear, with one passage in cipher on scan 140, 33 lines. No decipherment stands on it. The clear part is not transcribed here |
| second copy | Nationaal Archief 1.01.02 (States General), inv. 11670, scans 0421R-0423L | the same report to the States General, same day, received 14 July; a clerk's copy in a register, in a number cipher, followed by the clerk's decipherment |

Both are on the archive's site in open viewing. Inv. 1622-1624 were looked through page by page by eye (21 Dec 2026): 37 scans of inv. 1624 carry this cipher, 33 with a decipherment of the time.

## The second copy
The register copy has a different cipher: numbers going down from 31 = a to 9 = y, with a few larger numbers for whole words. We read it from the numbers before finding that the clerk's decipherment follows it with the note "naer het cijffer geaccordt", agreed with the cipher. From the numbers alone 179 of its 208 words are read; three code words come from the clerk. It is given in `parallel/` as a witness. It is not counted here.
- **It bears out this reading.** 95.4% of the letters agree in order (`parallel/compare.py`); the best of 1,000 keys with shuffled values reaches 32.0%.
- **This letter fills the clerk's blank.** He wrote "om in ____ door te breecken" for the number 65. It is Holland.
- **It corrects the clerk.** He has the lands lost "soo wel in Weden als in gulickerlant". The W is the same as in his "wel" just before it (checked on the archive's full image). "Weden" makes no sense here. This letter has "in neder als gvlicker landt": in the Netherlands and in Jülich. The numbers of the register copy itself give the same, "in neder alr in gvlickerlandt" (r for s in the third word), so the error is in the clerk's decipherment, not in the cipher.
- The fifteen words that are holes in this letter by the key alone all correspond to words in the register, and fourteen match the exact word in `parallel/decipherment_1672.txt` (the fifteenth, `[?simpelijck]`, appears there in the shorter form *simpel*). See "Recount of 30 December 2026" below; the strict key-alone count stays beside it.

## Recount of 30 December 2026

Daniel Bourdeau decided in PR #4889 that a cipher word spoilt by the clerk or obscured on the sheet counts as read when it stands at the same place in a clear copy of the same message, while not counting when the clear text is another message with different wording. Here `parallel/decipherment_1672.txt` (Nationaal Archief 1.01.02 inv. 11670, scan 0423L) is the States General clerk's decipherment of Brasser's parallel dispatch of the same 3 July 1672 report (same day, same sender, 95.4% letter-for-letter agreement, nearly verbatim aside from a few orthographic/preposition variants and the clerk's blank at *Hollandt*). Whether this parallel dispatch copy qualifies as a clear copy of the same message under PR #4889 is left to the maintainers; both counts are kept side by side.

Fourteen of the fifteen key-alone holes in `dewitt` stand at their exact places between the same neighbours in `parallel/decipherment_1672.txt` ([clear_words_2026-12-30.tsv](clear_words_2026-12-30.tsv)): *saecken* (`saken`), *mogen*, *des*, *waer*, *offereert*, *breeken* (`breecken`), *t'attacqueren*, *geven*, *crijchsvolck* (`krijchsvolck`), *Staet*, *ick*, *bij*, *treffen*, and *howde* (`houde`). The fifteenth hole, R18 `[?simpelijck]`, stays open because `parallel/decipherment_1672.txt` has the shorter form *simpel* (`ofte sich simpel stil gehouden`). The three added letters (`may1672`, `june1672`, `feb1672dup`) have no transcribed clear copy in this folder and stay unchanged.

| Text | Cipher words | By the key alone | With `parallel/decipherment_1672.txt` |
|---|---:|---:|---:|
| `dewitt` (3 July 1672) | 198 | 183 (0.924, 15 holes) | **197 (0.995, 1 hole)** |
| `may1672` (7/17 May 1672) | 40 | 28 (0.700, 12 holes) | 28 (0.700, 12 holes; no clear copy) |
| `june1672` (21 June 1672) | 39 | 28 (0.718, 11 holes) | 28 (0.718, 11 holes; no clear copy on disk) |
| `feb1672dup` (9 Feb 1672 dup.) | 17 | 15 (0.882, 2 holes) | 15 (0.882, 2 holes; no clear copy on disk) |
| **Total (four letters)** | **294** | **254 (0.864, 40 holes)** | **268 (0.912, 26 holes)** |

No image was opened for this recount; every mended word is verified against `COUNTS.json` and `parallel/decipherment_1672.txt` by `python3 targets/brasser1672/recount.py --check`. `count_words.py`, `decrypt.py`, and `docs/_replay.py brasser1672 --check` stay unchanged and pass. `state` (`read in part`) and `reading_review` are left to the maintainers. No person has checked this recount.

## How the key was found
1. Recognised from the text of the second copy, as said above.
2. Solved again from the letters alone (`solver/solve.py`, `solver/solve.log`): annealing on 4-grams of Dutch register text of the time, machine-read by the archive's own project, about 101,000 words, without the pages of this report. All 16 starts give the value of `key.tsv` to all 1,104 letters, score -2.358 per letter; five shuffles of the same letters reach -4.777 at best.
3. `docs/_validate.py`: pass.
4. The key stands on one of Brasser's letters. On 12 January 1672, from Rhenen, he offered De Witt the cipher he had used the year before, "het welcke onder aen desen jegenwoordighe gestelt sal sijn", and at the foot, under his signature and in the hand of the letter (whether his own or a secretary's the page does not show), stands: "van dit Cyffer bedieden de consonanten de vocalen, et vice versa de vocalen de consonanten. Ba-te-li-go-ru" (3.01.17 inv. 1624, scan 2; checked on the image). Those are the five swaps of `key.tsv`. We found this page after the key was in hand. De Witt's office used the same key to decipher Brasser's other letters (see "Who read them before").

## What the letter says
Waldeck has asked Brasser whether the States General would let a corps be raised in Germany at their cost, in the name of some prince, next to the troops of the Emperor and of Brandenburg and the goodwill of "these princes", which does nothing. He offers his service. He expects the winter to make it easier for the enemy to break into Holland and attack the great towns over the ice. He also asks that his own interests be remembered in war or peace: he has lost lands in the Netherlands and in Jülich that he could have kept by standing aside.

"Sijne Ex." is Waldeck. "These princes" are taken to be the dukes of Brunswick-Lüneburg, at whose courts Brasser was.

## Three more letters in the same cipher
Brasser wrote to De Witt in this cipher from January 1671 to July 1672 (inv. 1623 and 1624). On most of those letters De Witt's office wrote the decipherment between the lines or in the margin, so they were read at the time; they are listed below and not packaged. Three more have no decipherment on them and are read here. For each we say what the time had: nothing is called unread that a reader of 1672 could read.

| letter | where | cipher words | read | share | what existed in 1672 |
|---|---|---|---|---|---|
| 7/17 May 1672, Bruckhuijsen | scans 108-114, cipher on 110 right | 40 | 28 | 0.700 | no decipherment on it; no duplicate found |
| 21 June 1672, Celle | scans 129-132, cipher on 129 right | 39 | 28 | 0.718 | no decipherment over the cipher; a duplicate in clear on scans 130 right - 131 right |
| 9 February 1672, Hannover: the duplicate | scans 33 right - 35 left, cipher on 33 right and 34 left | 17 | 15 | 0.882 | the original (scans 26-30) carries the office's decipherment between the lines |

- **How they were read.** Each cipher line was transcribed twice: A by a reader who knew the key, B by a second AI reader without the key or A (`B` worked from the archive's full images). They differed in 14 cipher words in the May letter (A had missed its first cipher line), 14 in the June letter and 4 in the duplicate; each was settled on the full image before decoding (B was right more often than A; where neither could be confirmed the letter is marked doubtful). Doubtful letters that could not be settled make their word a hole: "confieerde" (c or o), "eenighe" (h or k), "apparentie" and "omme" (May); "notificatie" (c or o), "ende" (t, l or b), "desen" (June); "beneficium" (duplicate). In the May letter "sich" is written with a k, the looped k of the clear "ick"; the key gives "sick", a hole.
- **The duplicate and the office's text were used only as a check.** The June letter's clear duplicate agrees with our reading wherever both have the passage ("dat den Keyser sich geresolveert hadt met 15000 man den Churfurst van Brandenburg bij te springen", "indien de Republyck het eenigen tijt dragende kost houden, van grote operatie bij desen Hartoch"); every word that only the duplicate could supply stays a hole. The original of the February letter was not opened for the reading.
- **The writers slip often.** Most holes are letters left in clear or a letter for its neighbour in the swap ("wan" for van, "absolude", "repuglicq", "grooce"). The May letter has three words the key gives but that we cannot read as Dutch ("wue homot", "heiit"), shown as [..].
- **Clear words inside the runs.** "den" (June, scan 129 L04), "in" (duplicate, scan 34 L13) and "hebben" (duplicate, scan 33 L27) are written in clear inside cipher runs, like "ick" in the letter of 3 July; they are not counted.
- **Whole letters.** `letter_may1672.md`, `letter_june1672.md` and `letter_feb1672dup.md` give each whole letter in Dutch and English, the clear text from one reading of the full images by an AI reader (not checked by a second reader) and the cipher in our reading.

### Brasser's other letters in this cipher, deciphered at the time (listed, not packaged)
Inv. 1623 (January-March 1671): scans 2-3, 6-10, 13-15, 18-29, decipherment mostly in the margin. Inv. 1624 (January-July 1672): scans 6-10, 13-14, 16-21, 23-27, 35, 37, 39-41, 44, 51-52, 54-57, 66 and 81, decipherment mostly between the lines. Source: a page-by-page survey of inv. 1622-1624 by eye, 21 Dec 2026; one decipherment (inv. 1624 scan 9) checked against the key on the image. Inv. 1622 (Brasser's letters to the States of Holland, January-August 1672) has no cipher.

## Who read them before
De Witt's office had the key and used it: Brasser wrote to De Witt in this cipher through 1671 and 1672, and on most of those letters (3.01.17 inv. 1623 and 1624) the decipherment stands between the lines or in the margin in another hand, with this key (checked on inv. 1624, scan 9: "rubnckullck" with "Vranckrijck" in the margin, "hbtu hg mg rbn" with "Haere Ho: Mo: van" above it, "otrgiotn" with "gevolgen"). This letter of 3 July has no decipherment on it. The text itself was read in July 1672 by the States General's clerk, in the other cipher. We found no print of either: five web searches and an independent check, and the repository's own catalogue, leads and targets (see Escalation for what was and was not seen). R. Fruin and N. Japikse, *Brieven aan Johan de Witt* (Werken van het Historisch Genootschap, 1919-1922), is the likeliest place for a print; we found no free full text of it and have not seen it. Nor have we seen R. Peeters and I. Huysman, *Johan de Witt en het Rampjaar* (2022), a selection of letters.

## Conventions
The reading keeps the spelling of the key. A bracket marks a hole. `count_words.py` counts the words as Brasser spaced them ("indesen", "dochniet" and "homo" are one each, since he wrote them so). `decrypt.py` writes the unedited output; `replay.py` checks the reading against it.

## Corrections in the reading, each counted as a hole
| place | key gives | read as | ground |
|---|---|---|---|
| L07 | ees | [d]es | slip of the writer |
| L09 | watr | wa[e]r | slip: e written for t |
| L10 | offeriert | offer[e]ert | slip: l for t |
| R01 | cattacqveren | [t]'attacqueren | c written for e (the e's in the same word have their eye; this letter has none) |
| R10 | creffen | [t]reffen | c written for e, as at R01 |
| L12 | brieken | br[e]eken | slip: l for t |
| R03 | criichsvoix | crijchsvo[lck] | slip; "lx" is plain |
| R05 | staen?c | Stae[t] | a letter written over, and a raised c |
| R06 | lck | [i]ck | "ick" left in clear |
| R09 | gii | [b]ij | slip: o for a, by a wiped letter |
| R16 | howee | how[d]e | slip: t for d |

## Transcription doubts
Two AI readers transcribed the page, the second without seeing the first or knowing the text. They differ in eight places. The image bore out the second reader at L10 ("gfftultue") and R15 ("mtuletutn", a typing slip of the first), and the first at L07 (ck, not ch) and R08 (x, not n). At R01 and R10 the first letter is c, not e (the second reader marked both, and an independent check read c); both words are holes. R16 is ck or ch in a word that is a hole. Two are only word gaps (R10, R17). The second reader put a mark of doubt or of overwriting on about 30 words; those not listed here agree with the first reading.
- k (L02, "saecken") - read: k; checked: image, decode, transcription; cut by the fold. Counted as a hole.
- t (R02, "geven") - read: t; checked: image, decode, transcription; b is possible (the key would give "gaven"); both readers marked it. Counted as a hole.
- u (R03, "crijchsvolck") - read: u; checked: image, decode, transcription; the second letter could be a closed a. The word is a hole in any case.
- n (R05, "staet") - read: n; checked: image, decode, transcription; written over another letter, with a raised c after it. A hole.
- e (L09, "waer") - read: e; checked: image, decode, transcription; both readers have e where t is meant. A hole.
- m (L03, "mogen") - read: m?; checked: image, decode; an entry hook and two humps, m or n. A hole.
- m (R18, "simpelijck") - read: m?; checked: image, decode; the same shape as at L03. A hole.
- x (R08, "Ex.") - read: x; checked: image, decode, transcription; with a curl above it, an abbreviation for *Excellentie*; the second reader has n.

## Clear text of July and August 1672 (issue #4951)
minimumnz read the clear letters to De Witt of 21 July to 15 August 1672 in the same file (29 December 2026, CC BY 4.0): `clear_letters_1672.md`. No cipher word and no count changes.
- **The warning about Wicquefort.** On 24 July Brasser names Abraham de Wicquefort, his son and two others in Amsterdam as the source of damaging reports. On 9 August he writes that the son went to see the country's fortifications and wrote of them, and that such reports go on to the French armies. This is his allegation. By 15 August Wicquefort had complained at Celle, and Brasser had almost the words of his own letter put to him.
- **How it may have come out.** The register of the States General has the letter of 24 July, received on 4 August (inv. 11670, scan 0425 left). The minutes of that day send letters of Brasser of 21 and 24 July to a committee (inv. 3286, scan 0187 right). Who told Wicquefort is not known. Kraemer (1894) already knew of the complaint; the fortifications and the disclosure are not in the passage of his book that the contributor cites.
- **La Mothe's complaint.** With the letter of 21 July goes a complaint by a gentleman of the Duke of Hanover, stopped by the Dutch fleet in 1672 and insulted by "le Sieur de Witt" on De Ruyter's ship. This is probably Cornelis de Witt; the text gives no first name.
- Seven pages were compared with the scans in the review (AI agent). Whether these texts are in print was not settled: Fruin and Japikse was not seen. The letters of 2, 5 and 12 August are not transcribed.

## Remaining gaps
- "simpelijck" (R18, 3 July letter), m or n - blocker: illegible; the shape is ambiguous in this hand, and the States General parallel copy has the shorter form *simpel*, so this word stays open even under the PR #4889 recount (1 hole left on 3 July).
- The three added letters, 25 words: eight with a letter that could not be settled, seventeen with a slip or, in May, a word that gives no Dutch - blocker: illegible; and no-key-material for the slips (no transcribed clear copy on disk for these three letters; the clear duplicate of June on scans 130-131 and the deciphered original of February on scans 26-30 are not transcribed here).

Not gaps on `dewitt` under the PR #4889 clear-copy rule (recorded in `clear_words_2026-12-30.tsv`, if the States General parallel copy qualifies): the 14 other key-alone holes of the 3 July letter (L02 *saecken* in the fold, L03 *mogen*, R02 *geven*, and 11 writer slips at L07, L09, L10, L12, R01, R03, R05, R06, R09, R10, R16), which stand at their exact places in `parallel/decipherment_1672.txt`. By the key alone they remain holes (183 of 198).

## Escalation
- [x] siblings: inv. 1622, 1623 and 1624 were looked through page by page (21 Dec 2026); the three letters without a decipherment of the time are read here (see above).
- [x] print: none found in five web searches and an independent check. The 1723-25 edition of De Witt's correspondence with envoys has no Brunswick volume and ends in 1669; the Van Reede - Van Weede correspondence (Nederlandse historische bronnen 9, 1991) names Brasser only in passing; Aitzema ends in 1668. Not seen: Fruin and Japikse, *Brieven aan Johan de Witt* II (1922; no free full text found), Sylvius's continuation of Aitzema, Peeters and Huysman (2022).
- [x] clear-pages: the duplicate in clear of the June letter (scans 130-131), the deciphered original of the February letter (scans 26-30) and the States General's deciphered copy of the 3 July report were found and used as checks.
- [x] known-keys: not needed; the swap table is complete for the letters that occur.
- [n/a] key-rebuild: the table is complete; nothing is left to extend, and the holes are slips and doubtful shapes.
- [x] retry: the places in the two tables looked at again on enlarged crops, L01-L04, L10-L12 and R01-R05, 21 Dec 2026; then every hole and both doubtful letters again on the archive's full image (5,000 pixels), by a second session that did not make the transcriptions. That look made R02 a hole and confirmed the other ten.
- [x] check: an AI agent that did not build the folder (it had made the second transcription) recounted it, compared reading and translation, and reran the scripts; its corrections are in. A later independent check (22 Dec 2026) found R01, R10 and June "ende" settled toward the sense; they and four more such places found on a second look are now holes.

## Provenance and licence
Photographs: Nationaal Archief, The Hague, not included. Reading, key and notes: Andrew Beling (ajbeling), with AI agents.
