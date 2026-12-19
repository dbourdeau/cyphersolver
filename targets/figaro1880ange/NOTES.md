# Le Figaro, Cher ange

Status: no write-up (read from existing decipherment; see Sources)

The v of BHENTOT also occurs in CHER and BONHEUR. I keep H in the output and mark the correction in the reading.

1 notice, 8 of 10 cipher words read. Each bracketed word counts as a hole. The short-text rule is applied to each notice separately. It allows up to two holes.

Reinhard extends the 3 August 1880 substitution with z = B and t = K.

Reinhard (aureleindicia) published the [transcriptions](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/transcriptions.tsv), [readings](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md) and [key rules](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/verifier.py). The last link implements tables named in [Müller’s index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) and extensions documented by Reinhard. Parallel readings by Daniel Navarro Leiva are linked where available.

Catalogue | Print | Prior work | Sure words | Reading
---|---|---|---|---
[5562](https://cyphersolver.com/solve/5562.html) | [18800229](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18800229.jpg) · [Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18800229) | [Reinhard](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L54) · [Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1877-1900%20simple%20keys/Dimanche%2029.2.1880%20-%2018800229.md) | [8/10](notices/5562/decryption.tsv) | Cher ange, tout mon bonheur, ma vie, à [bientôt]. [Kiss].

## Transcription doubts

- 5562. read: bhentot → [bientôt], kiss → [Kiss]. checked: image, decode, transcription. The V of BHENTOT gives H as in CHER. The English ending KISS relies on the published T = K extension. It occurs only once here and I count the word as doubtful.

## Remaining gaps

- too-short: 5562 bhentot → [bientôt], kiss → [Kiss].

## Escalation

- [x] print and known-keys. Compared the Gallica crops with the published transcriptions and reapplied the tables.
- [x] siblings. Compared recurring groups in the published series where available.
- [n/a] clear-pages. These are short newspaper notices.

## Reproduction

Run `python3 targets/figaro1880ange/replay.py` and `python3 docs/_replay.py figaro1880ange --check` from the repository root.

Each notice is one logical line. In print.txt braces delimit text outside the cipher, including headings and clear signatures. Line wraps, spacing and punctuation are normalized. In transcription.txt double brackets group the signs of one word, with each sign prefixed by its table. The decryption lists the literal output beside the reading. Accents, apostrophes and punctuation are editorial. A blank key value gives ?.

Andrew Aymeloglu requested the checks. OpenAI Codex (GPT-6) compared the images and prior readings, wrote the code and prepared the texts and translations. Gemini 4 Neon made a blind transcription. Codex and Gemini reviewed the proposed readings. No human sign check is claimed.

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller’s public crops are linked only. No order, login, agreement to special terms or separate reuse permission.

Crop SHA-256

~~~
c5969c7e1a108f1d132159807ab36cd5c916340bca3b29a1ee512628ed4fee68  18800229.jpg
~~~
