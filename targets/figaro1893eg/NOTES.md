# Le Figaro, E. G.

Status: no write-up (read from existing decipherment; see Sources)

The two final cipher groups begin 29.19, VO. The earlier Un ami constrains the verb. The proposed values for 25 through 29 run in order from R to V. This very short passage cannot independently establish the table.

1 notice, 3 of 3 cipher words read. Each bracketed word counts as a hole. The short-text rule is applied to each notice separately. It allows up to two holes.

Thirteen numbers use nine distinct values.

Reinhard (aureleindicia) published the [transcriptions](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/transcriptions.tsv), [readings](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md) and [key rules](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/verifier.py). The last link implements tables named in [Müller’s index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) and extensions documented by Reinhard. Parallel readings by Daniel Navarro Leiva are linked where available.

Catalogue | Print | Prior work | Sure words | Reading
---|---|---|---|---
[5999](https://cyphersolver.com/solve/5999.html) | [18930317-EG](https://www.apprendre-en-ligne.net/crypto/Figaro/1893/18930317-EG.jpg) · [Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18930317) | [Reinhard](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L258) | [3/3](notices/5999/decryption.tsv) | Merci de votre précieuse lettre. C’est entendu. Un ami vient vous voir. Demain. Adresser lettres à M. Gaston Calmette, au Figaro.

## Transcription doubts

- 5999. read: as printed. checked: image, decode, transcription. All thirteen numbers agree. Only three words are in cipher, so other substitutions may fit.

## Remaining gaps

None in the cipher passages counted here.

## Escalation

- [x] print and known-keys. Compared the Gallica crops with the published transcriptions and reapplied the tables.
- [x] siblings. Compared recurring groups in the published series where available.
- [n/a] clear-pages. These are short newspaper notices.

## Reproduction

Run `python3 targets/figaro1893eg/replay.py` and `python3 docs/_replay.py figaro1893eg --check` from the repository root.

Each notice is one logical line. In print.txt braces delimit text outside the cipher, including headings and clear signatures. Line wraps, spacing and punctuation are normalized. In transcription.txt double brackets group the signs of one word, with each sign prefixed by its table. The decryption lists the literal output beside the reading. Accents, apostrophes and punctuation are editorial. A blank key value gives ?.

Andrew Aymeloglu requested the checks. OpenAI Codex (GPT-6) compared the images and prior readings, wrote the code and prepared the texts and translations. Gemini 4 Neon made a blind transcription. Codex and Gemini reviewed the proposed readings. No human sign check is claimed.

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller’s public crops are linked only. No order, login, agreement to special terms or separate reuse permission.

Crop SHA-256

~~~
a5f91b0cf0bec1b70d4dadd7c67066517a5dd560b9e14107a27035ba8ac20255  18930317-EG.jpg
~~~
