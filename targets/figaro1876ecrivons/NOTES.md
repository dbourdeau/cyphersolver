# The 436 notice in Le Figaro, 2 September 1876

A personal notice of three lines of figures in the classified columns of *Le Figaro*, catalogued under the heading 436. It reads under Didier Müller's published table 420 [2306]: each figure 1 to 9 and each multiple of ten 10 to 90 stands for a letter (four cells hold merged letters: 1 i/j/y, 3 c/q, 10 s/x/z, 90 u/v). The figures run on: a figure followed by 0 is one sign, and the printed spaces mark neither letters nor words (8703 0149 is 8, 70, 30, 1, 4, 9). The heading 436 is the start of the text itself: the large display 4 and the 36 after it give *écr*.

| Notice and source | Reading and limits | Texts |
|---|---|---|
| [5614 · 1876-09-02](https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18760902-436.jpg) · [Gallica issue](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18760902) | *Écrivons par Fi[g]aro, seul moyen. Il faut env[o]yer 3 francs par […] mots. Adie[u], […] aime.* "Let us write through the Figaro, the only way. One has to send 3 francs per […] words. Farewell, […] love[s you?]." Read in part: 64 cipher signs, 62 read under the table, three of them in marked emendations; two signs are unread. The 3 before *francs* is a clear numeral. | [Print](notices/5614/transcription.txt) · [Decryption](notices/5614/decryption.tsv) · [French](notices/5614/reading.txt) · [English](notices/5614/english.txt) |

The decryption lists every sign in order with the table's value and the literal letter chosen (a letter among a merged cell's values; ? where unread). Its literal text is *ecrivons par fiharo seul moyen il faut envcryer* | 3 | *francs par ? mots adien ? aime*.

## Key and reading

Müller's table 420 [2306]: 1 i/j/y, 2 p, 3 c/q, 4 e, 5 b, 6 r, 7 f, 8 l, 9 n, 10 s/x/z, 20 h, 30 o, 40 t, 50 g, 60 d, 70 m, 80 a, 90 u/v ([key.tsv](key.tsv)). Müller files 39 notices under it, the 420 and 204 correspondence of July 1877 to November 1878, read mainly by Julien Cavillon (credited *jc* in the archive), with Müller and Maximilian Bürtl. The notice of 2 September 1876 was not among them and has no plaintext in the archive.

Under the table, without any change, the notice gives *écrivons par fiharo seul moyen il faut env…yer … francs par … mots adien … aime*. The emendations, all marked in the reading:

- **20 for 50 in *Fi[g]aro*.** The print has 20 (h) where *Figaro* needs 50 (g): a slip of one figure.
- **36 for 30 in *env[o]yer*.** The print has 36 (c, r) where *envoyer* needs 30 (o); the second figure is blurred on the crop (see the doubts below).
- **9 for 90 in *adie[u]*.** The print has 9 (n) where *adieu* needs 90 (u).
- **The lone 3 before *francs*** is taken as a clear numeral, the price (3 francs), and is transcribed outside the cipher; under the table it would be c, which makes no word.

*Moyen* and *envoyer* use the y of the merged cell 1 (i/j/y); *moien* and *envoier* are the same signs.

The 420 and 204 notices of 1877 and 1878 are love letters exchanged through the newspaper (*Lu Figaro*, *Dis-moi quelquefois bonjour par Figaro*). On 31 July 1877 the writer of 420 notes that a year has passed since the other's arrival. This notice, ten months before the first of them and in the same table, proposes to correspond through the Figaro; whether it opens that correspondence is not established.

## Transcription doubts

- 4 (display figure at the start) - read: 4, the first sign (e); checked: image, decode, transcription; the large 4 spans the first two lines, and with the 36 after it gives *écr*; the catalogue heading 436 is these three figures.
- 36 (line 2, after 90) - read: 36 as printed; checked: image, decode, transcription; the second figure is blurred and could be 6 or 0; 30 (o) gives *envoyer*; the reading marks [o]. The independent transcription in Eppie/figaro-ciphers reads 30, the blind transcription of our review read 36.
- 20 (line 1, after 671) - read: 20; checked: image, decode; the figures are clear; *Figaro* needs 50; marked as an emendation.
- 3 (line 2, before 76) - read: 3, printed alone between 146 and 76; checked: image, decode; taken as a clear numeral, the price (*3 francs*), and transcribed outside the cipher spans; as a cipher sign it would be c.
- 95 (line 3) - read: 95; checked: image, decode; clear on the crop; 9 = n, 5 = b.

## Remaining gaps

- The sign 50 before *mots* (line 2) - blocker: too-short; the table gives g, which makes no word; a number of words for the price (5 or 50) fits the sense, but the notice gives no second instance and the newspaper's rate for these notices in 1876 was not found.
- The sign 5 before *aime* (line 3) - blocker: too-short; the table gives b; *t'aime* would need 40; no parallel in the notice or the 420 and 204 series fixes it.

## Escalation

What was tried for the two unread signs, 11 December 2026:

- [x] siblings: the 41 notices of the 420, 204 and 777 headings on Müller's 1876–1878 display were searched for *francs*, *mots*, *adieu* and *Figaro*. None gives a price per word; *Adieu* and *Lu Figaro* recur, which supports the emendation *adie[u]* but not the two signs.
- [x] known-keys: table 420 is the only published table that reads the notice; under it 50 is g and 5 is b.
- [x] print: no reading of this notice in Müller's archive, Navarro Leiva's repository, aureleindicia/figaro-cryptogrammes or Eppie/figaro-ciphers (PRIOR_ART.md).
- [ ] tariff: *Le Figaro*'s advertised rate for personal notices in September 1876 would test *3 francs par [5 or 50] mots*; not reached.
- [n/a] clear-pages: a newspaper notice with no clear counterpart.
- [n/a] key-rebuild: every figure of table 420 has its published letters; 50 = g and 5 = b are known values, so nothing in the key is missing. The doubt is what the writer meant.
- [x] retry: both unread signs were retried with every value of the table and with the one-figure slips seen elsewhere in the notice (a 0 added or dropped, one figure changed): 50 as 5 gives b, and 5 as 50 gives g, neither a word. A numeral (5 or 50 words) fits before *mots*. *T'aime* before *aime* would need 40 for the printed 5, which is not a one-figure slip. Both stay unread.

## Sources and verification

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller cropped and indexed the facsimile and published table 420. [Source index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Published tables](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) · [Archive credits](https://www.apprendre-en-ligne.net/crypto/Figaro/casseurs.php) · [Prior-art checks](PRIOR_ART.md) · [Crop hash](SHA256SUMS.txt)

The [key](key.tsv) replay: `python docs/_replay.py figaro1876ecrivons --check` applies the key to the transcription and compares the output with the French reading; the merged cells are declared as polyphony and every other difference is a marked bracket or a hole. `python3 targets/figaro1876ecrivons/replay.py` checks that the decryption and validation files are the key's output. The repository's French statistical test reports "too short" for this notice.

## Credits and AI disclosure

Under Craig Vander Galien's direction, Google Gemini 4 Neon proposed the reading under Müller's table. OpenAI Codex (GPT Astra) reviewed it as a second model: a blind transcription of the crop, the replay of every sign with all the merged values of the table, and the novelty check against earlier readings. Anthropic Claude Opus 5.5 rechecked the transcription against the crop and the prior art on 11 December 2026 and prepared this folder. No reading review is recorded here; the maintainers add it. Craig Vander Galien takes responsibility for the submission.
