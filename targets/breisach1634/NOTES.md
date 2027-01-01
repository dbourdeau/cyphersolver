# Two commissioners at Breisach, 18 August 1634

**Status: read.** 692 of 878 cipher words (78.8%), 31 December 2026; the bar is 75% (README Conventions, 1 January 2027). The letter reads as connected Spanish from beginning to end, with gaps, and every gap is blocked from outside (see Remaining gaps).

München, Bayerische Staatsbibliothek, [Clm 10406, n. 215](https://www.digitale-sammlungen.de/en/view/bsb00116454?page=697), ff. 193r-198r (scans 697-707). Eleven pages in Spanish, about two fifths of them in cipher, to a correspondent addressed only as *V.S. Ill.ma*. The cipher is numerical: rows of five syllables, single letters with homophones, and code numbers and signs for names and words.

[Spanish](aymeloglu/reading.es.md) · [English](aymeloglu/translation.en.md) · [Key](aymeloglu/key.tsv) · [Decryption](aymeloglu/decryption.txt) · [Transcription](aymeloglu/transcription.txt)

## Who did what

**Craig Vander Galien** found the letter, transcribed it, recognised the cipher as rows of five syllables and recovered most of the key (11 December 2026, 421 words, decoded but not read). The search of the Breisach literature, the catalogue and the printed correspondence is also Vander Galien's. That work is kept as published: [notes](NOTES_vandergalien.md), [Spanish](reading_es.md), [English](translation_en.md), [key](key.tsv), [transcription](transcription.tsv), and its replay in `replay_vandergalien.py`.

**Andrew Aymeloglu** (31 December 2026) made a new transcription, corrected the key and read the letter. Everything from this stage is in [`aymeloglu/`](aymeloglu/). It starts from Vander Galien's key. Two things changed it:

- In the first transcription a 2 with a mark underneath is regularly taken for a 7: 20, 25, 27, 28 and 82 for 70, 75, 77, 78 and 87, and likewise 32 and 62 for 37 and 67.
- With those figures corrected the whole table runs in alphabetical order, which fixes the values that were open or wrong.

The same edition is at [aaymeloglu/unsolved-ciphers](https://github.com/aaymeloglu/unsolved-ciphers/tree/main/breisach-1634).

## What the letter says

The writers put the order for a general inspection of the stores to the council at Breisach. Nobody supports it. The members say that it harms their reputation, blame sinister reports, and warn that the townspeople will stop laying in stores. The Statthalter says that he and his brother have spent a great deal, and that if he is not repaid the 2,000 florins he gave to the mint he will ask for a passport and leave.

The inspection finds almost nothing: in the house of the *Schamburges* 40 *somas* of wine and 50 measures of grain, and in the townspeople's houses nothing of importance, "for they must have hidden it all". The letter supposes that the stores were sold, hidden, or are being brought out little by little. A raid near Colmar has brought in 515 cows, which gives meat for more than two months. The commissioners refuse to put the money they hold into the garrison's chest. The writer, who passes here from "we" to "I", sums up the quarrels among the chief men, thinks none of them has knowingly done wrong, and asks for someone who knows the language to take over.

*Schamburges* is probably the Schauenburg family; the letter itself does not explain it. Vander Galien found the other side of the quarrel in print: on 3 August the Margrave of Baden complained that the commissioners would only read their instructions aloud ([Ruppert, p. 344](https://books.google.com/books?id=t_gtAAAAYAAJ&pg=PA344); cited from the first notes, the page was not seen again).

Two men sign ([scan 707](https://www.digitale-sammlungen.de/en/view/bsb00116454?page=707)): one under an Italian subscription, *Ant. Christanell[?o]*, the ending doubtful, and one under a Spanish subscription, whose name is not read.

## The key

`:` after a number means a dot or dots written underneath (a final full stop in the first transcription).

| Numbers | Value |
|---|---|
| 1-12 | vowels: 1-2 e, 3-4 i, 5-6 o, 7 u, 9-12 a |
| 13-64, no mark | single letters in alphabetical order: 13-14 b, 15-16 c, 17-18 d, 19-21 e, 22 f, 23 g, 25-28 i, 31-32 l, 33-34 ll, 35-36 m, 37-38 and 40 n, 39 ñ, 41-42 o, 43-44 p, 45 q, 47-48 and 50 r, 51-52 s, 53-54 t, 55-56 u, 59-61 y, 64 j |
| 65-99, no mark | rows of five, *a e i o u*: 65 b, 70 c, 75 d, 80 f, 85 g, 90 h, 95 ch |
| 10-49, marked | rows of five, *a e i o u*: 10 l, 15 m, 20 n, 25 r, 30 s, 35 t, 40 x, 45 z |
| 50-64, marked | rows of five: 50 al el il ol ul, 55 am em im om um, 60 an en in on un |
| 81-84, marked | 81-82 que, 83-84 de |

A few places in the rows do not occur in the letter and are left out of the key file. Six signs stand for words that the sentences fix, each at every place it stands: 125 *enemigo*, +41 *por*, +43 *para*, +48 *aqui*, +119 *grande*, +135 *dinero*. Now and then plain letters stand among the numbers; they carry an apostrophe in the transcription.

## How the words are counted

The words written in cipher stand between ⟦ and ⟧ in the Spanish. A word is a hole when it is a code without a value, has a lost or doubtful sign that its sense needs, is spelled as something else by the key, or rests on a second reading of a sign (`*`, six words). `python3 targets/breisach1634/replay.py` prints the count. `docs/_replay.py` compares every cipher word with the key's output; each difference stands in brackets or carries the star.

The key was fitted to this letter, so no test on the letter is independent of it. The whole cipher text passes the project's statistical test (`outcome.validation`; [input](aymeloglu/validation.tsv)). As a second check, 38% of the letters fall in Spanish words of five letters or more; sixty tables of the same build with their values dealt at random give 2.2% on average and 4.9% at best.

`docs/_check_reading.py` scores the Spanish at 0.34 clean sentences. More than half of the words it does not know are not gaps but plain words missing from its list or in the spelling of 1634 (*resistieron*, *propusimos*, *hauiendo*, *diziendo*). Counting only the marked holes over the same sentences, 134 of 195 are clean.

## Transcription doubts

Two AI readers took the numbers from enlarged strips of the scans without seeing the key, each other's work or the first transcription, and a third read the 108 lines where they differed. The transcription takes the majority and keeps the other readings after a slash; words in clear, and lines where all three differed, were settled by eye from the image with the key known. All places with a second reading are in [`doubts.tsv`](aymeloglu/doubts.tsv). A blind reading of twelve random lines by another model (Google Gemini) agreed on 157 of 161 signs, and none of the four differences touches a word counted as read.

- 110/'uo (697-05) - read: uo in *fauor* (probable); checked: image, decode, transcription; one reader notes that 110 is written like the plain letters uo
- 31:/38: (698-04) - read: to in *esto* (probable); checked: image, decode, transcription; weak on the image, one reader offers 38:
- 11/'ie (699-24) - read: ie in *caiera* (probable); checked: image, decode, transcription; two readers offer the plain letters
- 34:/34 (700-02) - read: ll in *uillanos* (probable); checked: image, decode, transcription; one dot only, one reader offers 34
- +13_/+135 (702-18) - read: *dinero* (probable); checked: image, decode, transcription; the last figure is in the binding, one reader offers 135
- 12:/13: (703-22) - read: *lo* (probable); checked: image, decode, transcription; cramped at the edge of the page, one reader offers 13:
- 48/43 (706-07) - read: p in *reputaciones* (a hole); checked: image, decode, transcription; the image favours 48, one reader offers 43
- 81/81: (697-12) - read: *fe* where the sense wants *que* (a hole); checked: image, decode, transcription; no mark is visible under 81
- 7 with a bar (698-09, 702-12, 705-18) - read: no value (holes); checked: image, decode, transcription; the sense wants *para* at all three
- the 52 words whose signs are present and spell something else or break off - read: holes; checked: image, decode, transcription; each was looked at again on the enlarged scan on 31 December 2026 and the figures stand as transcribed

## Remaining gaps

186 cipher words, each marked in the Spanish and the English.

- 85 words written as a code number or drawn sign without a value (47 different ones, such as 204, +99, +150, +151, +163, X and #) - blocker: no-key-material; they stand for people, offices and places, no code list or other letter in this cipher is known, and the sentences do not fix which name is meant
- 63 words that lose signs in the binding, at the ends of lines on the left-hand pages (698, 700, 702, 704, 706) - blocker: needs-physical-access; the figures are hidden in the fold on the only scan, and the volume would have to be opened flat in Munich
- 30 words away from the binding whose figures do not give the word - blocker: illegible; in most the signs are clear and spell something else (*isestieron*, *homcre*, *juttifican*: slips of the clerk), in four the word rests on a second reading of an unclear sign, and in two a sign is lost; the scan decides none of them
- 8 words with a number that has no value in the key (72:, 73:, 75:, 76:, 79: and the 7 with a bar) - blocker: no-key-material; each stands too seldom in this one letter for a value to be tested

## Escalation

- [x] siblings: Vander Galien searched Halm's catalogue of the Camerariana. N. 215 is the only Breisach letter of 1634 and the only item by these writers ([Halm, Cam. 56](https://www.digitale-sammlungen.de/en/view/bsb11184610?page=145)). DECODE, as harvested here, has no record of it.
- [x] clear-pages: Halm notes no key, copy or decipherment for n. 215, and pieces 206-216 of the volume hold none (Vander Galien). The eleven pages carry no decipherment between the lines.
- [x] known-keys: no published table matches; the Philip IV tables in Galende Díaz have other numbers (Vander Galien). Cryptoole, HCPortal and the lists of Tomokiyo and Lasry have no match.
- [x] print: Vander Galien searched Halm, Ruppert and the Saavedra Fajardo correspondence (the 1634 volumes have no preview and were not seen). On 31 December 2026 three phrases of the new reading and the signature with Breisach or Brisach and 1634 were searched in Google Books and the full texts at archive.org; nothing from this letter was found.
- [x] key-rebuild: the table was rebuilt from the corrected figures and runs in alphabetical order, which leaves no open place among the numbers that occur often.
- [x] retry: the whole letter was read again with the corrected key, and the 52 words with their signs present were compared again with the scans.

## Tools

Anthropic Claude made the transcription, key, reading, translation and checks of the second stage, directed by Andrew Aymeloglu. Google Gemini reviewed them in two separate runs; its review changed 83 with a mark from *por* to *de* (all twenty places), several word divisions, the signatures and about fifteen places in the English. No person has checked the signs against the images. The tools of the first stage are named in its notes. The scans are credited to the Bayerische Staatsbibliothek and carry the [Public Domain Mark 1.0](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00116454/manifest); they are linked, not copied.
