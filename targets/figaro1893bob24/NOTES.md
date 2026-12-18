# Bob 24 in Le Figaro, 8 October 1893

Status: no write-up (read from existing decipherment; see Sources)

[Catalogue 6091](https://cyphersolver.com/solve/6091.html) · [Le Figaro at Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18931008) · [Didier Müller’s crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18931008-Bob24.jpg) · [Daniel Navarro Leiva’s published key and reading](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1889-1893%20222%20family/Dimanche%208.10.1893%20-%2018931008-Bob24.md)

## Reading

Objet pas à Rome. Gironde donne gratuitement. Ne pars pas, ville choléra. Je pense tout le temps à toi et suis très triste.

The object is not in Rome. Gironde gives it away for free. Don’t leave. There is cholera in town. I think about you all the time and I’m very sad.

[Transcription](notices/6091/transcription.txt) · [Key](key.tsv) · [Literal output by line and word](notices/6091/decryption.tsv) · [French](notices/6091/reading.txt) · [English](notices/6091/english.txt)

The notice asks someone to stay and mentions cholera. The French leaves out the verb in the first sentence and compresses the warning to *ville choléra*. The English gives one way of connecting those words. The notice neither names the town in the warning nor explains what *Gironde* refers to.

## Key and check

Navarro Leiva places the notice in his 222 family. The writer substituted 1 to 5 for A E I O U and the preceding letter of the alphabet for each consonant. To read q4l2, advance q and l to r and m, and replace 4 and 2 by o and e. That gives *Rome*. The next two groups, f3q4mc2 and c4mm2, give *Gironde donne*.

All 50 signs in all ten cipher words agree. The surrounding French stays in the reading. The line break in gratui-tement disappears when the lines are joined.

## Transcription doubts

- l or 1 (lines 1 to 3). read: l in q4l2 and s2lor, 1 in o1qr and bg4k2q1. checked: image, decode, transcription. Comparing the type across the three lines gives *Rome*, *temps*, *pars* and *choléra*, in agreement with Navarro Leiva.

## Remaining gaps

- none: ten of ten cipher words, no supplied letters.

## Escalation

- [x] known-keys and print. The published key reads every cipher group on the crop.
- [n/a] siblings and clear-pages. The entire notice is present and no group remains unresolved.

## Reproduction

Double brackets mark cipher groups. Headings and signatures stay in the transcription and are excluded from the body and count. The French restores case, accents, punctuation and apostrophes. The decryption keeps the literal key output separate from the edited reading.

Andrew Aymeloglu requested this verification. OpenAI Codex (GPT-6) compared the scans and published texts, wrote and ran the Python checks and prepared the readings, translations and notes. The prior solutions were known throughout. No human sign check is claimed.

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller’s public crops are linked only. No order, login or acceptance of special terms was required. No separate permission was obtained.

From the repository root run

~~~
python3 targets/figaro1893bob24/replay.py
python3 docs/_replay.py figaro1893bob24 --check
python3 docs/_check_reading.py figaro1893bob24
python3 -m lang.corpora fr-gutenberg
python3 docs/_validate.py figaro1893bob24
~~~

Crop SHA-256

~~~
837b92515508dae12da9a4f7babf2bb96c5335135b158f2591d7c9a6a4e832af  18931008-Bob24.jpg
~~~
