# Griffier Fagel to Cornelis Hop, Paris, September 1724: two letters in code and Jacques Saurin's opinion on a manuscript, copied in cipher

Status: read in part. The key gives 339 of 359 cipher words: 50 of 50 in letter A, 35 of 36 in letter B, and **254 of 273 (0.930) in text C**. The two letters are read.
Text C reads as whole sentences, but 19 of its words have a slip of the writer, so it stays under the 95% bar.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**The texts.** Three texts in numbers only, in one folder of letters that Griffier François Fagel at The Hague sent to the Dutch ambassador in Paris (Nationaal Archief, The Hague,
1.10.29, Fagel archive, inv. 3796). No clear text is written on the cipher pages except the date and the day of receipt, and none of the three
is signed outside the cipher. That Fagel wrote A and B rests on the folder (Fagel's letters to one ambassador) and on text C, which says that "M. le Greffier Fagel" passed on the manuscript.

- **A, 19 September 1724** (scan 29 right, 96 groups, Dutch). A man called Bada has brought a packet with a memorandum. Mr Chion is away, so Fagel has given it to Mr Saurin.
- **B, 28 September 1724** (scan 32 right, 73 groups, Dutch). Mr Chion has come home from Zeeland with the fever, and could not be told of the memorandum. "The enclosed contains the
  considerations of Mr Saurin."
- **C, no date** (scans 34 right to 36 left, 1,404 groups, French), signed Saurin: an opinion on a manuscript about the persecution of the French Protestants. It
  comes next in the folder and is what letter B announces, so it was very probably sent with it.

## The key

**Letters: solved from text C alone.** The numbers 1 to 168 are for spelling. Twenty-four of them (21-25, 46-49, 70-73, 105-109, 127-129, 166-168) are switch numbers: in rising
order they set a shift of 0, 1, 2 ... 23. The other 144 stand for letters: they fall into six blocks of 24, and each block holds every letter of the 24-letter alphabet (i = j, u = v) once. Plain letter = base letter
of the number + shift of the last switch number. Three switch numbers (23, 47, 167) are not met; their shift is the one missing in the row.

**What was known beforehand** is the kind of system. In `keppel1728`, a code of the same office worked out from letters with clear text, 24 switch numbers each set their own shift, rising by one. That gave the rule, not one letter value of this table.
The switch numbers can be found in the text itself: they stand in runs of neighbouring numbers, each is met once or twice at most, first after a wide gap or at the head of a paragraph. This table was not found, in the code book below or elsewhere. It was solved by simulated
annealing on text C with a French letter model: three runs from different starts gave the same table (-8.56 a letter in the model's units); with the shifts running the other way the best is -12.75,
with the numbers of the text shuffled -13.18. No clear text or key sheet was used.

*Second solver.* An agent that had not built the table wrote its own program and gave it text C, the switch numbers and the rule of rising shifts, but not the six blocks. Five random starts gave one table, the same as this one in 143 of 144 numbers
(157, met once, rests on the block rule); each block of 24 then holds the whole alphabet by itself. Shuffled numbers or shifts give nothing. With the shifts also unknown that program failed, so the rule taken from `keppel1728` was needed.

*Check on text it was not made from.* The table made from text C was applied to the spelled words of letters A and B, in another language. It gives *bada heeft aen my*, *paquet met de*, *chion* three times,
*saurin* twice, *en sal die*, *op syn*, *daer op te*, *koortse*. Scored with Dutch three-letter counts it gets -3.44; the best of 2,000 shuffled tables -4.94; the best of the table moved by 1 to 10 numbers
either way -5.26.

**Words: a period code book.** Letters A and B also use numbers above 168 or with a mark (a stroke over or through a figure, ^, v, a wavy mark, two dots). They are in inv. 1213 of the same archive, "Voor d'hr. Hop in Vranckrijck,
nu voor d'Heer van Hoey" (1718-1727), an alphabetical list; it has *de Heer Hop* himself, *haer Ho: Mo: Ambassadeur in Vranckrijck*. The 54 numbers met, and the three entries before and after each, were copied by an agent
that had transcribed the numbers but had seen no decode; the copy was hashed before the last of them were looked up.

*Check against the clear slip.* Twenty-five numbers of letter A stand where the slip (below) has a word too. The book gives that word, or a fuller form of it, for all 25 (*Excell* is *excellentie*, *&* is *en*, *cyffer* is *in het
Cyffer*, *wederkomst* is *wederkomste*). Three of the slip's words (*weten*, *cyffer*, *over*) are hard to read, and *eergisteren*, *derselver* and *cyffer* were read again on the slip after the look-up, so 20 of the 25 are
independent of the book. Entries drawn at random from the copied part give 0.4 on average
and at most 4 in 5,000 draws. The book moved by -3 to +3 places gives 3, 2, 9, **25**, 13, 14, 10: the neighbours score because frequent words have several numbers side by side. (Rule: spelling folded, and one form may be the beginning
of the other. By exact word a second agent got 2, 2, 7, 25, 9, 7, 5.) The code book of 1713 for the envoys in France (inv. 1211)
does not fit: it has *als nog* at 328 and *alsoo* at 331, where this one has *aen* and *aen den*.

**Who received them.** The archive's index gives inv. 3796 to François van der Meer in Madrid and inv. 3797 to Hop. The two are changed round: the code is the one made for Hop in Paris, letter A was marked received after five days, and the clear letters in
the folder are about the ambassador's chapel in Paris; the one of August 1724 (scan 28) speaks of "de Heer Van der Meer" in the third person.

## The clear slip with letter A

Scan 30 shows a slip kept with letter A: the same news in clear, shortened, in a quick hand (`A_clear_slip.txt`). So someone read letter A before us; who, where and when is not known. The slip is not dated; it is on
other paper and spells *aan* and *daar* where the letter has *aen* and *daer*. It was used here to check the code book, not to
make the key. No clear text of letter B or text C was found.

## The words not read

Every figure below was read by two AI readers from the image. The second reader then looked at them again, enlarged: 15 of the places in text C without knowing the text, the other four
and the one in letter B with the text known. All are as written. Only the last figure of 140 in
*d'erudition* is less sure (0; an 8 is unlikely). So they are slips of the writer with a table: in 14 of the 18 words with one wrong number, the number gives the letter next to the right one in the alphabet. *Beaucoup* is a missing point: 18.3 gives the word. It still counts as not read here, because the page has 183;
with it text C would have 255 of 273.

| text | word | number | gives | needs | a number one figure away that gives it |
|---|---|---|---|---|---|
| B 30 | *nevensgaende* | 30 | m | n | 37 |
| C 20 | *grande* | 34 | z | a | 54 |
| C 22 | *beaucoup* | 183 | outside the letters | u, p | 18 and 3 with the point left out give *up* |
| C 23 | *d'erudition* | 140 | k | e | 148 |
| C 35 | *les* | 68 | i | e | |
| C 46 | *chrestiens* | 114 | r | s | 117, 164 |
| C 59 | *l'avancement* | 131 | b | a | 134 |
| C 65 | *d'avis* | 117 | c | d | |
| C 73 | *parallelle* | 3 | z | a | |
| C 80 | *ces* | 100 | r | s | 104 |
| C 97 | *dont* | 14 | n | o | 16 |
| C 148 | *touchant* | none | | h | |
| C 152 | *edits* | 75 | d | e | |
| C 164 | *et* | 152 | u | t | |
| C 183 | *pourtant* | 93 | o | n | 83 |
| C 191 | *l'attaquer* | 43 | s | r | 63 |
| C 213 | *du* | 165 | a | d | 164 |
| C 219 | *j'avoue* | 17 | f | e | 13, 87 |
| C 247 | *interceptée* | 32 | e | c | |
| C 251 | *prenne* | 38 | s | r | |

The one-digit rule of this repository needs the surviving period key. The letter table is rebuilt, so the rule is not used and all of these count as not read.

## The count

`count.py` checks the word lists against the transcriptions and the key. A second AI agent, which had not solved the table, decoded the three texts with its own program from `key.tsv` and counted the words before it saw this count: 340 of 360, with the same 20 words not read. It divides *celui cy*; that is the only difference left. An elided form (*l'ouvrage*, *t'huys*) is one word.

## Transcription

Two AI readers transcribed all six pages, the second without sight of the first. Of 1,573 groups two differed, and both were settled on the image before anything was decoded. Two more figures of letter B were settled later. The
writer's stroke through a figure had made both readers take 553 and 985 (each with a stroke through the last figure) for 558 and 988. The doubt about the first came up **after** a first look in the code book (558 is *oversetter*, translator); the second had not been looked up. The second reader
then compared all ten struck figures of the two letters with the unstruck ones, by shape: a 3 and a 5, both "likely" (that reader had seen the entries for 553 and 558 in the book, but not the text). With the first readings, letter B would have 33 of 36 words.

Letter B has a correction by the writer: 10 91 (*de*) is added above line 3 with a sign for its place.

## Historical context

- **Hop** was ambassador in Paris from 1718 to 1725. On 14 May 1724 a new royal declaration against the Protestants of France was signed. Hop's reports of that spring (Nationaal Archief 1.01.02 inv. 8717, scans 834-839 and 865-880, seen in
  machine text) speak of the declaration being prepared and of French complaints about the chapel of the embassy and its preacher, **Marc Guitton**. Fagel's clear letters in the same
  folder deal with the same thing: on 27 June 1724 (scan 21) Fagel writes that the French envoy at The Hague, Chambery, has made no protest yet about "Domine Guiton" or the preaching in French in Hop's chapel.
- **Saurin** is Jacques Saurin (1677-1730), minister of the Walloon church at The Hague and the best-known French preacher of the time. **Chion** is probably Jacobus Chion, Walloon minister at The Hague (named in a deed of 1734). **Bada** was not identified.
- **The manuscript.** From what Saurin says, it tells of the cruelties against the Protestants, comes with a memorandum in at least nine articles, and seems to be a series of letters: the articles plan more of them, and Saurin proposes one that sets the
  old persecutions beside the new. Its author had told Saurin, in a letter on other subjects, of the wish to write on this one. In 1725 a two-volume
  *Lettres à un protestant françois, touchant la déclaration du roi concernant la religion, donnée à Versailles le 14 mai 1724* came out without the author's name; catalogues give it to Marc Guitton. **That this is the manuscript is an inference**: the book was not seen. If it is right, text C shows the head of the
  States General's secretariat and the ambassador in Paris passing the book of their own chaplain to Saurin for an opinion, in cipher, before it was printed.
- Saurin published his own *L'état du christianisme en France* in 1725. In text C they write that the scruple about the renewal of the edicts against leaving France had always gone round in their mind, and had sometimes made
  the pens fall from their hands.
- L. A. van Langeraad, *De Nederlandsche ambassade-kapel te Parijs* (1893), prints Hop's papers of spring 1724 on the chapel, gives Guitton as its minister from 1720 to 1727 and names them as author of the *Lettres* of 1725. It was searched by word, not read through; it has nothing on this opinion.

## Who read it before

Someone, at an unknown date, wrote the content of letter A in clear (the slip). Hop must have read the other two; no trace of that was found. No printed edition or later reading was found: searched were this repository, its catalogue, the machine-read pages of the States
General's archive (1.01.02) for the names, and the web. The literature on Saurin and on the Dutch embassy chapel was not read through.

## More letters in the same code

All machine-read pages of 1.01.02 were searched by script for numbers that this letter table turns into Dutch or French: none. Letters badly read by the machine could be missed. All 38 scans of
inv. 3796 were looked at: no other cipher. The folders of letters to Hop of 1721, 1722, 1723 and 1725 (inv. 3787, 3790, 3793, 3801) were looked at in every second or third scan only: no cipher seen.

## Transcription doubts

- the second struck number of B (553, first read 558) and 985 (first read 988) - read: 553, 985; checked: image (second AI reader, by the shape of the ten struck figures), decode; "likely"; with the first readings letter B has 33 of 36 words
- the last figure of 140 (C 23, d'erudition) - read: 0; checked: image (second AI reader, enlarged), decode; an 8 is unlikely; the word counts as not read
- the wrong numbers of the 20 words not read (table above) - read: as written; checked: image (second AI reader, enlarged), decode; slips of the writer, the words are holes

## Remaining gaps

- **Nineteen words of text C** (table above) - blocker: no-key-material; the figures are clear, so a better image will not help. What would settle them: the letter table sent to Hop, which was not found in inv. 1213 (48 of its 57 scans seen; the others lie inside the word list), or another copy of Saurin's opinion. Neither was found.
- ***nevensgaende* in letter B** (30 for a number that gives n) - blocker: no-key-material; the same.
- **Bada**, and whether the manuscript is Guitton's book - blocker: needs-physical-access; open. A copy of the 1725 *Lettres* would allow a check against Saurin's remarks. Hop's own copybook of letters to the States General and the griffier, 1722-1725 (Nationaal Archief 1.10.97, Hop family, inv. 65), and the
  enclosures of the embassy report (inv. 57-63) may say who wrote the memorandum. No scans of inv. 60, 61 or 65 were found online.

## Escalation

- [x] siblings: all 38 scans of inv. 3796 looked at, no other cipher; inv. 3787, 3790, 3793, 3801 in every second or third scan; machine-read pages of 1.01.02 searched by script
- [x] clear-pages: the slip on scan 30 is letter A in clear, shortened; none for letter B or text C
- [x] known-keys: code books inv. 1211 (does not fit) and inv. 1213 (gives the words); the rule of `keppel1728` gives the kind of table, not its values
- [x] print: Van Langeraad 1893 searched by word; web searches; nothing on the opinion
- [x] key-rebuild: solved by annealing, again by a second agent (143 of 144 numbers) and in the review (144 of 144)
- [x] retry: every number that fails was read again, enlarged; all are as written

## Files

`A_`, `B_`, `C_transcription.txt`; `key.tsv`; `decode.py` (writes `A_`, `B_`, `C_decryption.txt`); `A_`, `B_`, `C_words.tsv` and `count.py`; `A_`, `B_`, `C_reading.md` and `_translation.md`; `A_clear_slip.txt`; `replay.py`
(for `docs/_replay.py`). No images are included; the scans are open on the site of the Nationaal Archief.
