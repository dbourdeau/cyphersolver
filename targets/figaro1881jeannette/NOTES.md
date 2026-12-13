# Jeannette in Le Figaro, 7 October 1881

Reverse each word, then exchange the pairs A/D, E/L, I/J, O/Q and U/V. The other observed letters remain fixed. The printed initials and 17 are in clear.

| Notice and source | Reading and limits | Texts |
|---|---|---|
| [5696 · 1881-10-07](https://www.apprendre-en-ligne.net/crypto/Figaro/1881/18811007.jpg) · [Gallica issue](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18811007) | Asks Jeannette about her silence and health, repeats a declaration of love and asks where to write. Read with Didier Müller's ARISTE vowel pairs, each word reversed; the ARISTE B/C swap would give ébrire here and is not used. The numeral and final initials are in clear. | [Print](notices/5696/transcription.txt) · [Decryption](notices/5696/decryption.tsv) · [French](notices/5696/reading.txt) · [English](notices/5696/english.txt) |

The double brackets in the transcriptions mark cipher spans. In the decryption a brace lists alternative letters and a question mark leaves a position open. The last column gives the proposed literal wording in plaintext order.

## How the key was found

The key comes from Didier Müller's published ARISTE table [2210], which exchanges A/D, B/C, E/L, I/J, O/Q, U/V and Y/Z without reversing the words. Our work record does not show the key found independently of that table. The first script that included this notice, a general substitution search of 11 December 2026, records no reading of it. The key appears an hour later, from a worker that was applying Müller's published tables to the unsolved notices of the archive in the same session. We therefore count the reading as made with an external key: Müller's table with two changes, each word read backwards and the B/C pair dropped (C stays C in *écrire*). With those changes all eight cipher words read as French. [Cipher systems](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php)

## Transcription doubts

- v and r (sjvpla and srvqivqt) - read: v and r; checked: image, decode, transcription; sjvpla gives depuis. The second letter of srvqivqt is less distinct. R gives toujours, while the I in Navarro’s transcription would give toujoujs.

## Remaining gaps

The date 17 and the initials T. P. M. are printed in clear. Their reference is unknown.

## Sources and verification

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller cropped and indexed the facsimiles and published the ARISTE table used here. Daniel Navarro Leiva published comparison transcriptions. Craig Vander Galien directed the AI-assisted reading and takes responsibility for it. [Source index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Prior-art checks](PRIOR_ART.md)

The [key](key.tsv) replay: `python docs/_replay.py figaro1881jeannette --check` applies the key to the transcription and compares the output with the French reading: all eight cipher words and all 46 signs are the key's output. `python3 targets/figaro1881jeannette/replay.py` also checks the decryption and validation files and that the key follows the stated rule. The repository's French statistical test reports "too short" for this notice.
