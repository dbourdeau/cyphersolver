# Le Figaro, No. 25

Status: no write-up (read from existing decipherment; see Sources)

The notices invite a meeting and arrange travel. Each numbered sign in the transcription names the shift used.

2 notices, 12 of 15 cipher words read. Each bracketed word counts as a hole. The short-text rule is applied to each notice separately. It allows up to two holes.

Subtract two, then three places alternately on the alphabet without W, ignoring spaces and punctuation.

Reinhard (aureleindicia) published the [transcriptions](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/transcriptions.tsv), [readings](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md) and [key rules](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/verifier.py). The last link implements tables named in [Müller’s index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) and extensions documented by Reinhard. Parallel readings by Daniel Navarro Leiva are linked where available.

Catalogue | Print | Prior work | Sure words | Reading
---|---|---|---|---
[6161](https://cyphersolver.com/solve/6161.html) | [18940920-25](https://www.apprendre-en-ligne.net/crypto/Figaro/1894/18940920-25.jpg) · [Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18940920) | [Reinhard](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L263) · [Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1894%2025%20family/Jeudi%2020.9.1894%20-%2018940920-25.md) | [7/8](notices/6161/decryption.tsv) | [Espère] dîner avec toi, ou serai très peinée.
[6162](https://cyphersolver.com/solve/6162.html) | [18941003-25](https://www.apprendre-en-ligne.net/crypto/Figaro/1894/18941003-25.jpg) · [Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18941003) | [Reinhard](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L264) · [Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1894%2025%20family/Mercredi%203.10.1894%20-%2018941003-25.md) | [5/7](notices/6162/decryption.tsv) | Comme tu voudras, moi reste [Paris] [vendredi].

## Transcription doubts

- 6161. read: espcre → [Espère]. checked: image, decode, transcription. Gvrfth gives ESPCRE. The C is retained in the literal output.
- 6162. read: parcs → [Paris], vendreni → [vendredi]. checked: image, decode, transcription. RDTFU and ZGQFUGQK give PARCS and VENDRENI.

## Remaining gaps

- too-short: 6161 espcre → [Espère].
- too-short: 6162 parcs → [Paris], vendreni → [vendredi].

## Escalation

- [x] print and known-keys. Compared the Gallica crops with the published transcriptions and reapplied the tables.
- [x] siblings. Compared recurring groups in the published series where available.
- [n/a] clear-pages. These are short newspaper notices.

## Reproduction

Run `python3 targets/figaro1894no25/replay.py` and `python3 docs/_replay.py figaro1894no25 --check` from the repository root.

Each notice is one logical line. In print.txt braces delimit text outside the cipher, including headings and clear signatures. Line wraps, spacing and punctuation are normalized. In transcription.txt double brackets group the signs of one word, with each sign prefixed by its table. The decryption lists the literal output beside the reading. Accents, apostrophes and punctuation are editorial. A blank key value gives ?.

Andrew Aymeloglu requested the checks. OpenAI Codex (GPT-6) compared the images and prior readings, wrote the code and prepared the texts and translations. Gemini 4 Neon made a blind transcription. Codex and Gemini reviewed the proposed readings. No human sign check is claimed.

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller’s public crops are linked only. No order, login, agreement to special terms or separate reuse permission.

Crop SHA-256

~~~
38b9713ea1bf91b66b35aac6dbcc419294c027630471726ffb0e975e5d25be01  18940920-25.jpg
81095a599fe923c59d64b509fcc81c46df55f4d284fe711bd3d30e1a236ba9e6  18941003-25.jpg
~~~

## Related notices

[Other print checks](comparisons/README.md) use related tables. They are excluded from the reading claim and word totals.

## Additional sibling notices (`comparisons/{6158,6159,6160}/`)

Three further September 1894 `25.` notices sharing the same 25-letter alternating `(-2, -3)` shift are archived under `comparisons/` (crops not redistributed; URLs and SHA-256 hashes in each `sources.tsv`). All three were read before by Reinhard and Daniel Navarro Leiva (see each notice). Transcriptions and controls by Feng-Yi (Hamilton) Wang (agp1p7), PR #2972, with Gemini:

| Cat. | Date | Didier Müller crop (SHA-256) | Control (0/5,000) | Reading |
|---|---|---|---|---|
| `#6158` | 1894-09-09 | `18940909-25.jpg` (`d2574a420b31632f…`) | z = 6.28 | *Af[faire] {Flachat}, [bien] finie ; t'aime, [mille] baisers.* (smudge touching `v` in `hocfjdv`) |
| `#6159` | 1894-09-11 | `18940911-25.jpg` (`c7ab00fd9602677e…`) | z = 5.67 | *Tous bien, [vous] [donne] [baisers] que [j'envoie].* |
| `#6160` | 1894-09-16 | `18940916-25.jpg` (`2fd62efe883a62f9…`) | z = 7.89 | *Es-tu [vraiment] [sage] ? Tous bien, enfants [superbes] ; je t'aime et t'envoie baisers.* (continuous phase across line break) |
