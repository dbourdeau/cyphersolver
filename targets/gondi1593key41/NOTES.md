# The Duke of Retz to the Duke of Nevers, March, October and December 1593: three letters in Nevers key no. 41

Status: no write-up. The key is a sheet of the time, Satoshi Tomokiyo had already paired it with these three letters, and all three carry a decipherment between the lines (25 Dec 2026).

**State:** read in part (f178 and f79 read, f189 read in part). The cipher of all three letters was decoded with the key sheet and agrees with the gloss of the time: 543 signs, 149 cipher words, of which 127 (85.2%) come whole from the key sheet (f178 99 of 109, f189 8 of 16, f79 20 of 24); with the gloss between the lines 139 (93.3%: 108, 8 and 23; recount of 30 Dec 2026 below). The first count, 136, also took nine words in which the writer left out a letter (recounted in the review of PR #3985). The gloss supports most of the other 22. Some of the clear text, mainly in f189, is a working reading. This is not a first break and not a decipherment without help: key, pairing and gloss all existed.

30 December 2026: f178 and f79 set to read by the rule of issue #4889 (words written over the cipher at the time count). f189 (8 of 16) stays read in part.

| Document | Where | Date | Cipher |
|---|---|---|---|
| f178 | BnF Français 3983 no. 86, f. 178r, [Gallica f310](https://gallica.bnf.fr/ark:/12148/btv1b9059406b/f310.item), address f311 | Desenzano, 24 March 1593 | 376 signs, 109 words |
| f189 | BnF Français 3986 no. 96, f. 189r, [Gallica f375](https://gallica.bnf.fr/ark:/12148/btv1b9060631k/f375.item), address f376 | Solothurn, 21 October 1593 | 79 signs, 16 words |
| f79 | BnF Français 3988 f. 79r, [Gallica f169](https://gallica.bnf.fr/ark:/12148/btv1b9060634t/f169.item) | Solothurn, 19 December 1593 | 88 signs, 24 words and one pair of nulls |
| key | BnF Français 3995 no. 41, f. 76v, [Gallica f151](https://gallica.bnf.fr/ark:/12148/btv1b525085665/f151.item); f. 76r (f150) has only "aoust 1591" | August 1591 | 206 entries |

## Who wrote the letters

Albert de Gondi, Duke of Retz, as Tomokiyo and the BnF inventory say. The documents support it:

- the October letter has no name in clear; it is signed in cipher: "duc d[e] Raiz, a Solurre";
- on the key sheet a cross stands in the margin beside "D: de Retz" (52 with a bar), as beside Sillery on sheet no. 40;
- in March the writer, signing "DeGondy", speaks of "le Sr Geronime nostre parent", of "l'abé de Buze mon filz" and of his age.

He is not the Girolamo (Jérôme) Gondi of [`gondi1594`](../gondi1594/), whose letter is in Italian in a symbol cipher.

## What was known before

- **Satoshi Tomokiyo**, Cryptiana, ["Catalogue of Ciphers (Mainly Related to Duke of Nevers)"](https://cryptiana.web.fc2.com/code/nevers.htm) no. 41, and ["fr. 3974-3994"](https://cryptiana.web.fc2.com/code/league.htm): describes the key type and names these three letters as written in it. He prints no key table, text or translation of them.
- **The gloss of the time** between the lines of all three letters. The task had expected it only in the October letter.
- Print: one web search found no edition of the letters. No readable copy of the *Mémoires de Nevers* (1665) was reached, so a print there is not excluded.
- Project: no target, issue or pull request holds this key or these letters. Neighbours checked: `gondi1594` (symbol cipher), `nevers1594gondi` (key no. 66), `nevers1593` (no. 46), `revol1593` (no. 60), `brulart1593` (no. 40), and issue #3021 (nos. 19, 20, 35, 37).

## What is new here

1. The key sheet as a file (`key.tsv`).
2. Transcription, reading and English translation of the three letters, clear text included.
3. A sign-by-sign check of the gloss against the key (`comparison_gloss.tsv`).
4. An unglossed "21" in the October letter; see Transcription doubts.

## Content

In March Retz writes from Desenzano that the Pope is persuaded the King will never be a Catholic, that the Legate's hopes of "a new election" hold the Pope back, and that Nevers will never have peace if he waits for it from there. In October he reports from Solothurn on Lyon's rising against Nemours, Sillery's negotiation, the truce between Savoy and Lesdiguières, and a new demand concerning the Spaniards in the five (Catholic) cantons. In December the King, to be in Champagne, has ordered him to bring "all that he expects from here"; in his own hand he adds news of Lyon, Mayenne and Nemours.

## System

Homophonic substitution by two-figure numbers: 40 letter signs, 1 to 4 for each letter, with one for "qu"; nulls 16 17 18 19 39 40 48 50. The same numbers with a bar stand for persons, provinces and ranks (1 to 102), and with two dots for common words (10 to 65). So 21 is y, 21 with a bar the Pope, 21 with two dots "jour".

## Method and order of work

1. The three cipher texts were transcribed before the key sheet was opened: `passes/blind_transcription.txt`, SHA-256 `f4ff832f5ef43d622d75d0d1f44dd41558e1b5dc639593a2be58ce26c96eb934`. **They were not blind to the gloss**, which stands between the lines and was seen all the time. The order rests on our own record.
2. The key sheet was transcribed once, from enlargements. There is no second pass of the sheet.
3. f. 178 was gone over again on new enlargements after the key was known. No figure was changed except those listed below. This is not a blind second pass, so no agreement rate is given.
4. Tomokiyo's list of letters was known from the start; his pages were opened in full only after the key sheet was transcribed.

Changed after the key was known: f178 "46?" to 76? (last line), "29" to 29:? and f79 "16" to 16: (the dots are visible at higher zoom), "89" to 89-?, "13:?" to 12:?. The signs with `?` are not counted as sure.

## Check against the gloss

`decode.py` compares 147 glossed words: **126 are the same** after u/v, i/j/y are levelled, 21 differ. In the 21:

- the writer left out or miswrote a sign and the gloss put it right: "pusse", "fass", "resol", "dd" for "de", "reti[35]nt" (35 for a sign of e), "eommande" (75 for c), "dcy", "nouuel[8]e" (28 written 8). In "negtiation" the gloss does not supply the o either;
- the gloss only spells differently: "Catoliques" of the sheet against "catolique" (three times), "aulcun", "debuez", "lattendes", "attent", "huict", "l Legat", "draiz", "lmbassade";
- one real difference: the first sign of the March cipher, 32 with two dots, is "et" on the sheet, while the gloss has "que". Both make sense; the reading follows the sheet.

## Recount with the gloss between the lines (30 Dec 2026)

Proposed by Brice Dudout, with Claude agents; the transcription, the gloss record and the reading are KubaFracek's (PR #3985). The maintainers' answer in issue #4889: a word counts as read when it is written over the cipher at the time. The gloss words are taken from `units.tsv` and `comparison_gloss.tsv`. No image was opened for this recount.

| Letter | Cipher words | By the key sheet | With the gloss | Holes left |
|---|---|---|---|---|
| f178 | 109 | 99 (0.908) | **108 (0.991)** | *l* before *Legat* |
| f79 | 24 | 20 (0.833) | **23 (0.958)** | `12:?`, probably *nous* |
| f189 | 16 | 8 (0.500) | 8 | the gloss is written letter by letter there and lacks letters too |
| All | 149 | 127 (0.852) | **139 (0.933)** | |

| Letter | Signs | By the key | Gloss | Counted |
|---|---|---|---|---|
| f178 | `29:?` | *fault*, dots not seen | *fault* | read |
| f178 | `76? 28` | *il*, first sign doubtful | *il* | read |
| f178 | `24 12 26 26 72` | *pusse* | *puisse* | read |
| f178 | `30 87 26 26` | *fass* | *fasse* | read |
| f178 | `42 72 26 46 28` | *resol* | *resolu* | read |
| f178 | `32 32` | *dd* | *de* | read |
| f178 | `28 22-` | *l* and *Legat* | *legat* | *Legat* read, *l* a hole |
| f178 | `45 72 27 79 35 56 27` | *reti[35]nt* | *retient* | read |
| f178 | `32 72?` | *de*, last sign doubtful | *de* | read |
| f178 | `23 86 12 15 89 76? 26 75` | *mauuaise*, one sign doubtful | *mauuaise* | read |
| f79 | `89-?` | *Champaigne*, bar not seen | *champaigne* | read |
| f79 | `75? 47 23 23 89 58 32 75` | *eommande* | *commande* | read |
| f79 | `32 33 21` | *dcy* | *dicy* | read |
| f79 | `12:?` | *nous*, sign doubtful | none | hole |

## Control

`control.py` permutes the values of the 40 letter signs. The gloss-based word limits are used. Of 76 spelled words of three signs or more, the sheet's key gives 61 in the period word list; 5,000 shuffled keys give 4.84 on average and 13 at best. Equal to the gloss: 63 of 76 with the sheet's key, at best 1 with a shuffled one. This confirms the pairing of key and letters. It does not test the bar and dot words that do not occur, nor letter signs that are not used.

## Transcription doubts

- 21 (f189 l. 26, "fort lyez avec 21") - read: 21, no gloss, one dot over the 1; checked: image; the stroke at the end of "avec" runs on over the 2. With a bar it would be the Pope, which suits the sentence ("dont vous vous pourrez trop apercevoyr", to a man on his way to Rome); with two dots "jour", without a mark y. Left open, not counted as cipher.
- 12:? (f79 l. 7) - read: 1 and an angular sign with two dots, no gloss; checked: image, decode; 12 with dots is "nous", 13 with dots "ne". "Nous esperons partir" is the only one that makes sense. Probable.
- 89-? (f79 l. 5) - read: 89; checked: image, decode, gloss; no bar is visible under the gloss "Champaigne". Without a bar it would be a.
- 75? (f79 l. 5) - read: 75, where the word needs c (33); checked: image, gloss; the gloss of the next line runs into it.
- 29:? (f178 l. 8) - read: 29; checked: image, gloss "fault"; the dots are not visible under the gloss.
- 76? (f178 l. 9) - read: 76; checked: image; very faint. 76? (f178 l. 20) - read: blind "46?"; checked: image, decode; an overwritten figure.
- 72? (f178 l. 19) - read: 72; checked: image; the last figure is lost in the edge. "de" is then written twice; the gloss also has "de de".
- "dmnde e ples espagnols" (f189 l. 24) - read: 32 23 56 32 74 75 24 28 72 26; checked: image, gloss letter by letter; "demande" lacks two signs and "e ples" stands perhaps for "et par les". Not sure.
- Mr de Gienne? (key, 60 with a bar) - read: Gienne; checked: image. Not used in the letters.
- Clear text of f189: the hand is hard. Words marked `[..?]` there and in f79 are working readings.

## Remaining gaps

- f189 l. 26, the sign 21 and its mark: illegible beyond doubt on the microfilm copy; the original would settle it.
- f189, clear text: about ten places are working readings; a reader used to this hand could settle them.
- f79 l. 31, 33, 38: words lost or not read at the left edge.
- Other letters in this key: only Tomokiyo's three were looked at; the volumes were not paged through.
- Whether the letters are printed in the *Mémoires de Nevers* (1665): not settled.

## Files

`transcription_*.txt`, `key.tsv`, `units.tsv` (cipher words with the gloss), `decode.py` (writes `decryption_*.txt`, `comparison_gloss.tsv`, `validation.tsv`; `--check` compares), `control.py`, `reading_*.md`, `translation_*.md`, `passes/`.

## Credit

Pairing of key and letters: Satoshi Tomokiyo. Key and gloss: the Nevers chancery, 1591 and 1593. Transcription, reading and translation: KubaFracek with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz, 25 December 2026. No human palaeographer has checked it. Images: Gallica, BnF; none are stored here.
