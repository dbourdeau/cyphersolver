# A Ferrarese ambassador's secret, enciphered twice for Florence: the offer of Mary Tudor's hand, February 1547

Status: no write-up (the text was known in clear in its own time; [nucci1549](../nucci1549/NOTES.md) points here). Class: **already solved**: the same text in clear lies beside the cipher (c. 628). New here are the key and the reading of the cipher itself. Copy 1 (c. 626): 593 of 657 words (90.3%) come out of the key letter for letter, 559 (85.1%) without any word that has a doubtful figure. Copy 2 (c. 627): 511 (77.8%) and 495 (75.3%).

Archivio di Stato di Firenze, Mediceo del Principato 413, cc. 626r-627v: two encipherments of one text, in figures without a break. The text is a summary of letters that Giulio Alvarotti, ambassador of Ferrara at the French court, wrote to his Duke, Ercole II, on 9, 10 and 11 February, two weeks after the death of Henry VIII. The Venetian Francesco Bernardo has come post from England. He says that twelve commissioners govern there under the Earl of Hertford (Henry's will named sixteen executors). They fear that the Emperor will ask for Princess Mary for Philip of Spain, and would rather marry her to the Duke's son. All is to be kept from the King of France and the Emperor. The papers are those of Duke Cosimo of Florence, so somebody passed him the ambassador's news; who did so the leaf does not say.

See [reading.md](reading.md), [translation.md](translation.md) and, for copy 2, [reading_627.md](reading_627.md).

## The cipher

- 0, 8 and 9 stand alone: i, e, o. The figures 1-7 open a two-figure sign: 12 a, 14 u, 15 r, 23 l, 51 n, 65 t. Some letters have two signs (a 12 and 41, s 61 and 35, t 65 and 37, r 15 and 52, n 51 and 32). Letters that are doubled are often written once.
- 17 is both m and f. A reader of the scan saw no steady difference between the two; a second sign may be hidden there.
- Word signs: 36 *et*, 71 *che*, 73 *non*, 74 *con*, 62 *Vostra Eccellenza*, and the row 81-93: 81 *quanto*, 85 *di*, 86 *del*, 87 *per*, 88 *in*, 89 *il*, 93 *detto*. An 8 or a 9 can therefore be a letter or the head of a word sign. The figures alone do not show which; the sense does.
- Signs with a dot or tick between the two figures are persons and places: 8^1 the Prince, 3^0 the Cardinal, 4^9 England, 4^6 Count, 1^3 Duke, 5^3 and 5^6 Princess. Before *San Polo* 5^6 stands where the sense wants *monsignor*; it is not counted there. 47 stands for the King of France (*il 47*, *del 47*).
- 33 (*suo, sua, sue, suoi*), 74, 75, 78, 79, 81, 93 and 4^4 change their ending with the sentence. With the first value of every sign only, 547 words of copy 1 are exact.

[key.tsv](key.tsv) has 62 signs, the basis of each value and the number of places in the text where it gives a word.

## How the key was found

1. **From the cipher alone (25 December 2026).** A solver that tries homophonic keys by annealing against an Italian letter model (Machiavelli's dispatches), run over every way to cut the figures, found the cut and the letters: *giulio aluarotto*, *il magnifico francesco bernardo*, *testamento*, *fino a diciotto anni*. The key was frozen before c. 628 was used: [key_cipher_only.json](key_cipher_only.json). It gives 370 of the 657 words of copy 1 (56.3%; `python3 align.py --first`). Limits: it contains seven values fixed by reading the first output (33, 36, 74, 73, 72, 89, 17), and a draft copy of the first six lines of c. 628 had been in our files since 28 November.
2. **With the clear page.** c. 628 gave the word signs and the signs for persons. On 2 January 2027 we saw that 8 and 9 followed by a figure are word signs too, and that the dot stands between two figures; that closed most of the gaps.

### Do the word signs hold?

[sign_test.py](sign_test.py) takes 21 word signs out of the key and learns them again from c. 626r alone, by laying the figures beside the reading. Sixteen come back, each with the value in key.tsv; the other five are too rare there. The key learned that way was then counted on the last part of the text, which took no part:

| key | c. 626v (196 words) | c. 627, same words |
|---|---|---|
| without the 21 word signs | 93 | 84 |
| learned on c. 626r | 162 | 145 |
| key.tsv | 165 | 146 |
| best of 100 shuffles of the values | 115 | 104 |

The test shows that the values carry over to other lines. It does not replace a second text in this key: the reading it uses was made with the clear page in view. Seven signs occur in one place of the text only (22, 27, 55, 82, 91, 92, 5^8), so nothing confirms them; without the words that need them copy 1 has 586.

## How far the clear page goes

c. 628 is the same text, but not a word-for-word decipherment. The cipher has *giouane*, *credo*, *et scongiurato*, *secondo detto cardinale*, which c. 628 lacks, and c. 628 has corrections by its writer. It may be a draft or a second summary. Where the two differ, the reading follows the cipher: *consentimento* (c. 628: *consenso*), *sua prima figliuola* (*sua fig.a*), *in trenta anni* (*alli 30 anni*). [clear_628.txt](clear_628.txt) is a blind copy of the leaf.

## Transcription

- [transcription_626.txt](transcription_626.txt): an AI reader copied c. 626 blind on 2 January 2027, without the key, the reading or the earlier copy. A count from the older transcription of November and December gave 82.6% before the last corrections, so the result does not hang on one copyist. A further check copied eight lines of both leaves blind and agreed in 761 of 766 figures; two places of c. 627 were corrected after it.
- [transcription_627.txt](transcription_627.txt): two blind copies, settled by a third reader, with 304 places checked again blind. The leaf is a little out of focus and has smeared lines (627r L03-L09, L16-L18).
- 5 and 8 after a 2 look alike; the older copy of c. 626 has some 28 where the new one has 25. Both are p. The ends of the lines on c. 626v run into the fold.

A word counts when the figures that belong to it give exactly its letters. [words_626.tsv](words_626.tsv) and [words_627.tsv](words_627.tsv) have every word with its signs; `python3 decode.py --check` tests that each figure is used once and in order. [align.py](align.py) made the tables.

## Words that are not read

32 of the 657 words are given by neither copy; 32 more are missing in copy 1 only. Three kinds:

- **Slips of the encipherer.** *figliulo* for *figliuolo*, *hunno* for *hanno*, *alesrarsi* for *alegrarsi*, *conmitmato* for *confirmato*, *prlarmi* for *parlarmi*, *speraza* for *speranza*. The figures are clear. Copy 2 has *hanno*, *alegrarsi* and *confirmato* right.
- **Signs without a value.** 30 before *di Nauarra*, 40 before *sua madre*, 1^4 before *di Loreno*, 5^4 where copy 2 and the sense have *principessa*, 39 for *detto* (probably a slip for 93), 57 for *o*, 67 for *Ferrara*, 4^4 in *in Italia* (elsewhere it is *signor*), the signs for the ambassador's title in the heading, the place of the letter, the closing signs.
- **Damage.** The line ends of c. 626v.

*Viuala*, to whom "the [..] of Lorraine" is to go, is written out letter for letter in both copies; probably Aumale (François de Guise), with the strokes of *Umala* misread.

## Transcription doubts

The review of 2 January 2027 did not open the image; the checks named here are the contributor's.

Words with a doubtful figure are marked in [words_626.tsv](words_626.tsv) (34 words) and [words_627.tsv](words_627.tsv); the second count of each copy leaves them out.

- 5 or 8 after a 2 (c. 626, e.g. *capo*, L06; *conspirato*, L13) - read: 25, p; checked: image, decode, transcription; the older copy has some 28; both values are p
- 17 (everywhere) - read: m or f by the sense; checked: image, decode, transcription; a reader of the scan saw no steady difference between the two
- 77 23 0 and 77 23 8 (626r L06, L28, L30) - read: quali, quale; checked: image, decode, transcription; a figure is doubtful, copy 2 has the same text
- line ends of c. 626v - read: as far as the figures show; checked: image, decode, transcription; they run into the fold
- c. 627r L03-L09 and L16-L18 - read: as in transcription_627.txt; checked: image, decode, transcription; smeared and a little out of focus; two blind copies, settled by a third reader
- two places of c. 627 - read: corrected; checked: image, decode, transcription; after a further blind copy of eight lines that agreed in 761 of 766 figures

## Remaining gaps

- Signs without a value (30, 40, 1^4, 5^4, 39, 57, 67, the heading and the close): blocker: no-key-material. The key sheet, if it survives among the cipher keys of Cosimo's chancery in Florence, or a second letter in this key would settle them.
- Words at the fold of c. 626v and in the smeared lines of c. 627r: blocker: needs-physical-access.

The encipherer's slips are not a gap that a source could close. They stay marked and uncounted.

## Prior art

- In this repository cc. 626-627 were known from lead 2325 and the folder nucci1549, which transcribed them, found that Nucci's table does not fit, and left them out. That folder also noticed c. 628.
- No edition or study of this letter was found: this repository (folders, issues, pull requests), our list of 11,608 Zenodo records on ciphers (to 2 January 2027; the DataCite index did not answer that day) and the web were searched. Alvarotti's own letters are in the state archive in Modena, which was not searched.
- The plan itself is known. On 20 March 1548 Edmond Harvel wrote from Venice that he had spoken to the Duke of Ferrara of a marriage of his son with the Lady Mary (Calendar of State Papers Foreign, Edward VI, no. 74).

## Date

The heading gives the days and the month, not the year. The death of Henry VIII (28 January 1547), the Prince's nine years and "Earl of Hertford" (Duke of Somerset from 16 February 1547) give 1547. Another hand has written "feb 52" in the margin of c. 628, and the leaves are bound among papers of the early 1550s. That cannot be the date of the events: in February 1552 Edward VI was fourteen and Hertford, by then Duke of Somerset, had been executed.

Independent AI check; no person has compared the readings with the scans. No image is included; the scans are public on the archive's site ([sources.tsv](sources.tsv)).
