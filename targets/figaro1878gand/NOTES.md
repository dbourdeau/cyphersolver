# Le Figaro, The numbered alphabet and the 47 signature

Status: no write-up (read from existing decipherment; see Sources)

The body repeats 71818 1930, ALL MY. The four figures at the end switch to the signature alphabet. I leave the initials unidentified.

1 notice, 7 of 7 cipher words read. Each bracketed word counts as a hole. The short-text rule is applied to each notice separately. It allows up to two holes.

Number A to Z from 7, omitting W. Read the final four figures singly under table 47.

Reinhard (aureleindicia) published the [transcriptions](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/transcriptions.tsv), [readings](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md) and [key rules](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/verifier.py). The last link implements tables named in [Müller’s index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) and extensions documented by Reinhard. Parallel readings by Daniel Navarro Leiva are linked where available.

Catalogue | Print | Prior work | Sure words | Reading
---|---|---|---|---
[5725](https://cyphersolver.com/solve/5725.html) | [18781214](https://www.apprendre-en-ligne.net/crypto/Figaro/1878/18781214.jpg) · [Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18781214) | [Reinhard](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L20) · [Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1878-1879%20Gand%20family/Samedi%2014.12.1878%20-%2018781214.md) | [7/7](notices/5725/decryption.tsv) | All my heart, all my love. I.A.S.M.

## Transcription doubts

- none: The cipher agrees with the dated transcription and the table throughout.

## Remaining gaps

None in the cipher passages counted here.

## Escalation

- [x] print and known-keys. Compared the Gallica crops with the published transcriptions and reapplied the tables.
- [x] siblings. Compared recurring groups in the published series where available.
- [n/a] clear-pages. These are short newspaper notices.

## Reproduction

Run `python3 targets/figaro1878gand/replay.py` and `python3 docs/_replay.py figaro1878gand --check` from the repository root.

Each notice is one logical line. In print.txt braces delimit text outside the cipher, including headings and clear signatures. Line wraps, spacing and punctuation are normalized. In transcription.txt double brackets group the signs of one word, with each sign prefixed by its table. The decryption lists the literal output beside the reading. Accents, apostrophes and punctuation are editorial. A blank key value gives ?.

Andrew Aymeloglu requested the checks. OpenAI Codex (GPT-6) compared the images and prior readings, wrote the code and prepared the texts and translations. Gemini 4 Neon made a blind transcription. Codex and Gemini reviewed the proposed readings. No human sign check is claimed.

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller’s public crops are linked only. No order, login, agreement to special terms or separate reuse permission.

Crop SHA-256

~~~
8732a74e67acff5dcbce7173b7336e14804e8dcf807a4d6ccb1f0691e08c9908  18781214.jpg
~~~

## Related notices

[Other print checks](comparisons/README.md) use related tables. They are excluded from the reading claim and word totals.
