# Two Venetian letters on an English codebreaker's desk, 1624: reading by Andrew Aymeloglu

Contributed 9 Dec 2026. The same edition is kept at <https://github.com/aaymeloglu/unsolved-ciphers/tree/main/venetian-cifer-1624>.
`make_texts.py` lays the reading out in this repository's files (`transcription_*.txt`, `decryption_*.txt`, `reading_*.md`);
`reading-r664.txt` and `reading-r660.txt` are the machine-checked form that `verify.py` reads.

Two sets of worksheets in The National Archives, SP 106/10: ff. 167–169 (DECODE R664) and ff. 139–140 (DECODE R660).
An English codebreaker copied the ciphered lines of two intercepted Italian letters, numbered the lines, and wrote
his syllables above the three-figure groups. DECODE lists both as anonymous, undated and partly decrypted;
[Cyphersolver](https://cyphersolver.com/sp106box10.html) rebuilt his table and decoded three phrases, with sender and
recipient unknown. Here both are transcribed group by group, decoded through, identified and translated.

**Status, 9 Dec 2026: substantially deciphered.** Italian: [reading_R664.md](reading_R664.md),
[reading_R660.md](reading_R660.md). English: [translation_R664.md](translation_R664.md), [translation_R660.md](translation_R660.md).

| | ff. 167–169 (R664) | ff. 139–140 (R660) |
|---|---|---|
| Letter | the Senate to Alvise Contarini, ambassador at The Hague, [27 September 1624] | Alvise Valaresso, ambassador in England, to the Doge and Senate, London, 19 July 1624 |
| Calendared (English summary) | CSP Venetian xviii, no. 590 | CSP Venetian xviii, no. 507 |
| Groups under the reading | 490 | 108 |
| Cipher words | 213 | 53 |
| sure | 173 (81.2%) | 28 (52.8%) |
| probable | 35 | 22 |
| open | 5 | 3 |

`python3 verify.py` (run in this folder) rebuilds every cipher word from the transcription and the key and recounts.
A word is sure only if the codebreaker himself wrote every value under it and every digit was either given by all
three blind readers without an alternative or read the same by a person.

## What the letters say

**The Senate to Contarini.** Venice is pleased that Captain Scot set out at the first order and wants the same of the
two colonels Thinen and Ver: they are to come at once if they value the Republic's favour, and Contarini may say so to
the Prince (Maurice of Orange). No one in the Dutch army will do as head of the Venetian militia, but he is to ask in
the camp for a colonel fit to command a regiment of some thousands of foot (the two numbers are unread), and report the man's terms. The last
paragraph is about the post. Contarini has been sending his dispatches “in pacheto grande soto a nome suposito”, in a
large packet under a false name, and it works: his letters “de 26 del passato et do del corente”, and those “de nuove”,
arrived “senza che siano state aperte, quello che non è sucesso da molti mesi in qua”. Read as dates, *do* and
*nuove* are the 2nd and the 9th; the calendar has dispatches of his from The Hague of 26 August (nos. 554, 555),
2 September (564, 565) and 9 September (573). He is to go on, changing the false names now and then.
The copy on which this is read was made from that letter after it was intercepted.

**Valaresso.** The codebreaker copied only the ciphered lines of a long dispatch on the French marriage: the French
want the marriage before any other league, the English press for an offensive and defensive league with it; the
French ambassador says the Pope's dispensation is granted and that the English Catholics are “imutabilmente
Spagnoli”; Mansfeld's secretary wants to know what becomes of his master if France goes to war with Spain without him.

## Identification

Neither sheet has a date, a signature or an address. The reading gives them.

- R664 names “Capitan Scot” and “li duoi coloneli Thinen et Ver” and answers letters “del 2”. Contarini's dispatch
  from The Hague of 2 September 1624 (CSP Venetian xviii, no. 564) names “Lieutenants-Colonels Tinen and Vere” and
  Captain “Scoth” and says no colonel there but Vere has commanded armies. The Senate's letter to him of 27 September
  (no. 590) has the substance of the opening here: Scot's readiness, the colonels to come at once, what to say to the
  Prince. Hinds's summary is shorter than the letter even there and has nothing on the regiment or the post. The date
  is the calendar's; the sheet has none.
- R660 follows no. 507 phrase by phrase (“the pope's dispensation was granted, upon conditions…”, “He insists upon
  knowing what they will do with his master if France makes war on Spain without employing him”).

The calendar gives English summaries only. No Italian edition of either letter was found in the two calendar volumes
or a short web search. The clear texts should be in Venice (Senato, Secreta, Deliberazioni; Dispacci Inghilterra);
those registers were not seen.

**The codebreaker** may be Thomas Phelippes; who wrote the sheets is not known. On 24 January 1625 the Venetian ambassador Pesaro reported that
Phelippes “showed a copy apparently of a letter of your Serenity to the Hague in the last cipher, of which he is
trying to find the key … Philips said he had had the letters a month and a half” (CSP Venetian xviii, no. 840).
Phelippes wrote from the King's Bench prison on 23 February that he had been asked “to decipher a letter, which
proved to be from the Seignory of Venice to their Ambassador in the Low Countries” and was “deprived of his papers”
(CSP Domestic 1623–25, p. 480, the calendar's summary). Pesaro also reports that Phelippes's sight was too poor for
writing and that he needed an assistant. Neither report gives a date or an opening by which the Hague letter could
be matched to this sheet, and neither mentions Valaresso's dispatch. The hands have not been compared.

## The cipher

One three-figure group for a letter, a syllable or a word. Syllables run in fives, a e i o u, with the consonants in
alphabetical order across the hundreds (x51–x55: r, s, sc, sp, st; x24–x28: f in the 200s, g in the 400s). A word
group takes its ending from a small raised letter (369ᵉ nostre). [key.tsv](key.tsv) has 148 values:

| grade | meaning | values |
|---|---|---|
| H | on the codebreaker's grid or word list (f. 125, R658), as a blind reader of the grid gave it | 81 |
| C | his gloss above the group on ff. 167–169, read so by both full blind readers | 46 |
| U | from Cyphersolver's table or our own reading of the grid, not confirmed by a blind reading | 341, 442, 540 |
| P | predicted by the layout only | 155, 316, 353 |
| I | inferred here from layout and sense | 121, 133, 134, 147, 225, 227, 233, 234, 310, 312, 367, 451, 466, 521, 558 |

Only H and C make a word sure. The table starts from Cyphersolver's rebuilt one.

Three values differ from the codebreaker's or from Cyphersolver's table: 451 is read *spa* (dispaci), where his grid has *stra*; 526 *gni*
(bisogni), which he wrote on f. 167 though an earlier worksheet has *mo*; 465 *qual*, as on his grid.

Valaresso's dispatch does not fit that table at 315–317, where the Senate's letter has *ca, ce, ci*, though 318 *co*
and 319 *cu* keep their values in the same dispatch (*acordata* is 318 315 260), so the row is mixed there. The digits are
clear on the image and the codebreaker glossed all three as d-syllables: *da* over 315 and 316, *de* over 317. They
are read here as *da, de, di* (acordata, arti de, difesiva) on the pattern of the table; his own glosses would give
*arti da Spagnoli* and *defesiva*. [key-r660.tsv](key-r660.tsv) holds the ten values that differ or occur only
there. Whether London and The Hague had different tables, or the cipher gave *d* two rows, these sheets do not settle.

## Transcription

Three blind passes on the DECODE images (Claude agents, each shown only the pages): two of the whole text, which
gave the same token for 566 of 611 groups, and a third of the 27 lines where they differed. (The two full readers'
crop scripts once wrote into the same scratch folder; no readings passed between them.) The rule was fixed before decoding: a
digit stands if two readers give it first, and `{a/b}` keeps any alternative a reader gave.
[transcription.txt](transcription.txt) was frozen at that point (SHA-256 `3337dee4…64f5d`, 9 Dec 2026 03:32 UTC) and
decoded afterwards. The frozen text kept the majority digit and, against its own header, dropped 31 alternatives that
a single reader gave; they are listed in [doubts.tsv](doubts.tsv). Five later departures are in
[edits.tsv](edits.tsv). A word over a doubted digit or an edit counts as probable.

Andrew Aymeloglu then read the 34 doubted places from crops that showed each group with its neighbours and no
candidate reading ([human.tsv](human.tsv)). He gave the reading taken here at 19, his legible figures agree at 9
more, and he differs at one: line 22, where a 3 is written over a 9 and the decode keeps the 9 (*servirci*). The 19
are counted as settled. The five edited places stay probable; at the blot in U11 he read 553, the reading the edit
takes, and at line 42 he could not read the first figure.

The codebreaker's grid (f. 125) has a tally under each group from 136 to 565. A fourth blind reader took the tallies
off the image; they equal this transcription's counts for the Senate's letter in 112 of 150 cells, and they sum to
417 where the transcription has 319 groups in that range, so he counted more text than these sheets hold. They are a
rough check only. For line 42 they lean towards the edit: the grid has 451 once and 551 four times, the frozen text
has each twice, and the edit makes it one and three.

The readers' files are in [blind/](blind/). The images are DECODE's and are not redistributed; the transcription is ours.

## What is open

- Five code groups in the Senate's letter: 447 (before *presto*), 429 (the codebreaker wrote *altri*; the calendar
  has “present needs”), 110 (a conjunction, “so that”), and the two numbers 179 and 278 before “mile fanti”.
- In Valaresso's: 469ⁱ (the calendar has “Spanish interests”, but 540ⁱ is Spagnoli in the same letter; *quelli* would
  fit), and two words with a letter supplied. “Mas” is all the cipher gives of Mansfeld's name.
- Weak values: 233 *ha* and 234 *he* (his glosses read *havea*, *have*), 466 *quando* (*quanto* also fits), 521 *sia*
  (*sie* also fits), 121 *armi* (or *arme*), 268 *l'* (or *li*), 176 *col* (or *con*).
- The 35 and 22 probable words rest on inferred values, on edits, on a word group with no raised ending, or on a
  digit that is still in doubt. The clear text in Venice would settle most.
- The Italian in clear on the sheets is given in the first blind reader's spelling and was not edited.

## Sources

- The National Archives, SP 106/10 ff. 139–140, 167–169, 125, via DECODE records
  [R660](https://de-crypt.org/decrypt-web/RecordsView/660), [R664](https://de-crypt.org/decrypt-web/RecordsView/664),
  [R658](https://de-crypt.org/decrypt-web/RecordsView/658) (login needed for images).
- *Calendar of State Papers, Venice*, vol. 18 (1623–25), ed. A. B. Hinds (1912), on British History Online: nos.
  [507](https://www.british-history.ac.uk/cal-state-papers/venice/vol18/pp381-397),
  [564, 565, 590](https://www.british-history.ac.uk/cal-state-papers/venice/vol18/pp428-448),
  [839, 840](https://www.british-history.ac.uk/cal-state-papers/venice/vol18/pp596-613).
- *Calendar of State Papers, Domestic, 1623–25*, p. 480 (SP 14/184 no. 34).
- Cyphersolver, [targets/sp106box10](https://github.com/dbourdeau/cyphersolver/tree/main/targets/sp106box10): the
  rebuilt table (`cat62/venetian_code.tsv`) that this key starts from.

The transcription passes, the decoding and this write-up were made by Claude (Fable 5.2) for Andrew Aymeloglu.
