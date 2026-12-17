# The 436 notice in Le Figaro, 2 September 1876

A personal notice of three lines of figures in the classified columns of *Le Figaro*, catalogued under the heading 436. It reads under Didier Müller's published table 420 [2306]: each figure 1 to 9 and each multiple of ten 10 to 90 stands for a letter (four cells hold merged letters: 1 i/j/y, 3 c/q, 10 s/x/z, 90 u/v). The figures run on: a figure followed by 0 is one sign, and the printed spaces mark neither letters nor words (8703 0149 is 8, 70, 30, 1, 4, 9). The heading 436 is the start of the text itself: the large display 4 and the 36 after it give *écr*.

| Notice and source | Reading and limits | Texts |
|---|---|---|
| [5614 · 1876-09-02](https://www.apprendre-en-ligne.net/crypto/Figaro/1876/18760902-436.jpg) · [Gallica issue](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18760902) | *Écrivons par Fi[g]aro, seul moyen. Il faut env[o]yer 3 francs par 50 mots. Adie[u], […] aime.* "Let us write through the Figaro, the only way. One has to send 3 francs per 50 words. Farewell, […] love[s you?]." Read in part. The transcription leaves 3 and 50 outside the cipher spans. Of 63 cipher signs, 62 carry a letter in the decryption. The 5 before *aime* is unread. | [Print](notices/5614/transcription.txt) · [Decryption](notices/5614/decryption.tsv) · [French](notices/5614/reading.txt) · [English](notices/5614/english.txt) |

The decryption lists every sign in order with the table's value and the literal letter chosen (a letter among a merged cell's values; ? where unread). Its literal text is *ecrivons par fiharo seul moyen il faut envcryer* | 3 | *francs par* | 50 | *mots adien ? aime*.

**Read share.** Excluding both clear numerals, 10 of 14 cipher words read without a bracket
(`fraction_read` = 0.714286). The four holes are *Fi[g]aro*, *env[o]yer*, *Adie[u]* and the sign before *aime*.
The previous count included 50 as a hole and gave 10 of 15.

## Key and reading

Müller's table 420 [2306]: 1 i/j/y, 2 p, 3 c/q, 4 e, 5 b, 6 r, 7 f, 8 l, 9 n, 10 s/x/z, 20 h, 30 o, 40 t, 50 g, 60 d, 70 m, 80 a, 90 u/v ([key.tsv](key.tsv)). Müller files 39 notices under it, the 420 and 204 correspondence of July 1877 to November 1878, read mainly by Julien Cavillon (credited *jc* in the archive), with Müller and Maximilian Bürtl. The notice of 2 September 1876 was not among them and has no plaintext in the archive.

Under the table, without any change, the notice gives *écrivons par fiharo seul moyen il faut env…yer 3 francs par 50 mots adien … aime*. The emendations, all marked in the reading:

- **20 for 50 in *Fi[g]aro*.** The print has 20 (h) where *Figaro* needs 50 (g): a slip of one figure.
- **36 for 30 in *env[o]yer*.** We replay 36 (c, r) and mark [o]. The figure is 36, not 30: a human reader chose 36 on a shape plate with control questions (Brice Dudout, 15 Dec 2026, issue 2455), so the reading with a 0 is not supported; env[o]yer stays a hole and the count stays 10/14.
- **9 for 90 in *adie[u]*.** The print has 9 (n) where *adieu* needs 90 (u).
- **3 and 50** each stand alone before a unit. As cipher signs they give c/q and g, which make no word here. As numerals they give *3 francs par 50 mots*. That is a reading of the notice. The newspaper’s actual rate remains unverified.

*Moyen* and *envoyer* use the y of the merged cell 1 (i/j/y); *moien* and *envoier* are the same signs.

The 420 and 204 notices of 1877 and 1878 are love letters exchanged through the newspaper (*Lu Figaro*, *Dis-moi quelquefois bonjour par Figaro*). On 31 July 1877 the writer of 420 notes that a year has passed since the other's arrival. This notice, ten months before the first of them and in the same table, proposes to correspond through the Figaro; whether it opens that correspondence is not established.

## Transcription doubts

- 4 (display figure at the start) - read: 4, the first sign (e); checked: image, decode, transcription; the large 4 spans the first two lines, and with the 36 after it gives *écr*; the catalogue heading 436 is these three figures.
- 36 or 30 (line 2, after 90) - read: 36 for replay; checked: image, decode, transcription; our blind image check favoured 36, Eppie/figaro-ciphers reads 30. The last digit is blurred. With 30 the key gives o directly, while 36 requires the marked [o] in *env[o]yer*. Settled as 36 on a human shape plate with control questions (15 Dec 2026, issue 2455); the 30 reading of Eppie/figaro-ciphers is not supported.
- 20 (line 1, after 671) - read: 20; checked: image, decode; the figures are clear; *Figaro* needs 50; marked as an emendation.
- 3 and 50 (line 2, before 76 and 70) - read: clear numerals; checked: image, decode; the crop shows isolated 3 and 50 before *francs* and *mots* respectively. Both are outside ⟦⟧.
- 95 (line 3) - read: 95; checked: image, decode; clear on the crop; 9 = n, 5 = b.

## Remaining gaps

- The sign 5 before *aime* (line 3) - blocker: too-short; the table gives b; *t'aime* would need 40; no parallel in the notice or the 420 and 204 series fixes it.

## Escalation

- [x] siblings: the 41 notices of the 420, 204 and 777 headings on Müller's 1876–1878 display were searched for *francs*, *mots*, *adieu* and *Figaro*. None gives a price per word; *Adieu* and *Lu Figaro* recur, which supports the emendation *adie[u]* but leaves the 5 before *aime* unresolved.
- [x] known-keys: table 420 is the only published table that reads the notice; under it 50 is g and 5 is b.
- [x] print: no reading of this notice in Müller's archive, Navarro Leiva's repository, aureleindicia/figaro-cryptogrammes or Eppie/figaro-ciphers (PRIOR_ART.md).
- [n/a] tariff: the Gallica text request for the [2 September 1876 issue](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18760902) returned an access error on 12 December 2026. The lookup stopped there. No published rate was available to check the proposed amount.
- [n/a] clear-pages: a newspaper notice with no clear counterpart.
- [n/a] key-rebuild: every figure of table 420 has its published letters; 50 = g and 5 = b are known values, so nothing in the key is missing. The doubt is what the writer meant.
- [x] retry: 50 as a numeral fits the syntax. The 5 before *aime* gives b, and adding a zero gives g. Neither works. *T’aime* would require 40 in place of 5, beyond a one-figure correction.

## Independent check (issue 2455, 15 Dec 2026)

Brice Dudout, a maintainer, with Claude drafting, made a blind transcription of the whole notice from the image: identical to `notices/5614/transcription.txt` sign for sign, except the group after 90 on line 2, which it could not tell between 36 and 30; the human shape plate settled 36 (controls right). The 20 of "fi?aro" and the 95 before "80 170 4" are clear and printed as such (a typo or another key value cannot be told apart). The count stays 10/14. The facsimile was not opened here.

## Sources and verification

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller cropped and indexed the facsimile and published table 420. [Source index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Published tables](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) · [Archive credits](https://www.apprendre-en-ligne.net/crypto/Figaro/casseurs.php) · [Prior-art checks](PRIOR_ART.md) · [Crop hash](SHA256SUMS.txt)

The [key](key.tsv) replay: `python docs/_replay.py figaro1876ecrivons --check` applies the key to the transcription and compares the output with the French reading; the merged cells are declared as polyphony and every other difference is a marked bracket or a hole. `python3 targets/figaro1876ecrivons/replay.py` checks that the decryption and validation files are the key's output. The repository's French statistical test reports "too short" for this notice.

## Credits and AI disclosure

Under Craig Vander Galien's direction, Google Gemini 4 Neon proposed the reading under Müller's table. OpenAI Codex (GPT Astra) reviewed it as a second model: a blind transcription of the crop, the replay of every sign with all the merged values of the table, and the novelty check against earlier readings. Anthropic Claude Opus 5.5 rechecked the transcription against the crop and the prior art on 11 December 2026 and prepared this folder. No reading review is recorded here; the maintainers add it. Craig Vander Galien takes responsibility for the submission.
