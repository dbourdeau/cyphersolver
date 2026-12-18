# Irma in Le Figaro, 19 November 1896

Status: no write-up (read from existing decipherment; see Sources)

[Catalogue 7223](https://cyphersolver.com/solve/7223.html) · [Le Figaro at Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18961119) · [Didier Müller’s crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961119-Irma.jpg) · [Daniel Navarro Leiva’s published key and reading](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1877-1900%20simple%20keys/Jeudi%2019.11.1896%20-%2018961119-Irma.md)

## Reading

Écris à vos initiales, bur[eau] 78, Dufresnoy.

Write to your initials, [office] 78, Dufresnoy.

[Transcription](notices/7223/transcription.txt) · [Key](key.tsv) · [Literal output by line and word](notices/7223/decryption.tsv) · [French](notices/7223/reading.txt) · [English](notices/7223/english.txt)

The writer gives instructions for correspondence under initials. Navarro Leiva takes 78 to be a post office number. The text identifies neither the office nor the person or place meant by *Dufresnoy*.

## Key and check

A E I O U become w 3 1 5 s. C L N R become 9 o 8 4. Other letters stay as printed. This means s has two readings. The literal table gives both in braces. French selects S for the ends of *écris*, *vos* and *initiales*, U in *bur.* and U then S in *Dufresnoy*. The four possible readings of dsf43s85y are *Dsfresnoy*, *Dsfreunoy*, *Dufresnoy* and *Dufreunoy*.

All 30 printed cipher signs are compatible with the reading. The key stops at BUR. Expanding this one abbreviation costs one word under the strict count, giving 5/6 under the short-text rule. The printed number stays outside the cipher count. The automated French sentence check flags this short address, so a reviewer should compare the six groups directly.

## Transcription doubts

- 78 (after bs4.). read: clear number 78. checked: image, decode, transcription. These figures are in different type, after a full stop. Navarro Leiva also treats the italic figures as clear. The key supplies no value for 7.
- s (six occurrences). read: S S S U U S in order. checked: image, decode, transcription. The same printed sign occurs throughout. Both values occur within the name, as in the published solution.

## Remaining gaps

- too-short: bs4. gives bur. The letters [eau] in the expansion are editorial.

## Escalation

- [x] known-keys and print. Compared the six groups to the dated solution and the crop.
- [n/a] siblings and clear-pages. The printed stop ends the abbreviation. No further cipher signs belong to that word.

## Reproduction

Double brackets mark cipher groups. Headings and signatures stay in the transcription and are excluded from the body and count. The French restores case, accents, punctuation and apostrophes. The decryption keeps the literal key output separate from the edited reading.

Andrew Aymeloglu requested this verification. OpenAI Codex (GPT-6) compared the scans and published texts, wrote and ran the Python checks and prepared the readings, translations and notes. The prior solutions were known throughout. No human sign check is claimed.

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller’s public crops are linked only. No order, login or acceptance of special terms was required. No separate permission was obtained.

From the repository root run

~~~
python3 targets/figaro1896irma/replay.py
python3 docs/_replay.py figaro1896irma --check
python3 docs/_check_reading.py figaro1896irma
python3 -m lang.corpora fr-gutenberg
python3 docs/_validate.py figaro1896irma
~~~

Crop SHA-256

~~~
dd80420b4faa591801e02533952fc87f609b0897a3f364ed6a7b8c94b030f628  18961119-Irma.jpg
~~~
