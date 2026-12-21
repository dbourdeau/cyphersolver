# Le Figaro, CHERY

Status: no write-up (read from existing decipherment; see Sources)

The clear e after 2.16,25.5.16 gives PENSÉE. Désire is already in print.

1 notice, 11 of 11 cipher words read. Each bracketed word counts as a hole. The short-text rule is applied to each notice separately. It allows up to two holes.

Number the alphabet without W from O = 1 to N = 25. Retain literal letters.

Reinhard (aureleindicia) published the [transcriptions](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/transcriptions.tsv), [readings](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md) and [key rules](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/verifier.py). The last link implements tables named in [Müller’s index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) and extensions documented by Reinhard. Parallel readings by Daniel Navarro Leiva are linked where available.

Catalogue | Print | Prior work | Sure words | Reading
---|---|---|---|---
[5883](https://cyphersolver.com/solve/5883.html) | [18891019-CHERY](https://www.apprendre-en-ligne.net/crypto/Figaro/1889/18891019-CHERY.jpg) · [Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18891019) | [Reinhard](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L253) · [Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1889%20CHERY%20family/Samedi%2019.10.1889%20-%2018891019-CHERY.md) | [11/11](notices/5883/decryption.tsv) | Suis Rome. Désire nouvelles. Écris, amie. Pensée à toi seule, femme adorée.

## Transcription doubts

- 5883. read: as printed. checked: image, decode, transcription. R, m, e and l stand for themselves within mixed words. These letters occur in ROME, NOUVELLES, PENSÉE, FEMME and ADORÉE. I count each mixed word once and exclude the entirely clear DÉSIRE.

## Remaining gaps

None in the cipher passages counted here.

## Escalation

- [x] print and known-keys. Compared the Gallica crops with the published transcriptions and reapplied the tables.
- [x] siblings. Compared recurring groups in the published series where available.
- [n/a] clear-pages. These are short newspaper notices.

## Reproduction

Run `python3 targets/figaro1889chery/replay.py` and `python3 docs/_replay.py figaro1889chery --check` from the repository root.

Each notice is one logical line. In print.txt braces delimit text outside the cipher, including headings and clear signatures. Line wraps, spacing and punctuation are normalized. In transcription.txt double brackets group the signs of one word, with each sign prefixed by its table. The decryption lists the literal output beside the reading. Accents, apostrophes and punctuation are editorial. A blank key value gives ?.

Andrew Aymeloglu requested the checks. OpenAI Codex (GPT-6) compared the images and prior readings, wrote the code and prepared the texts and translations. Gemini 4 Neon made a blind transcription. Codex and Gemini reviewed the proposed readings. No human sign check is claimed.

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller’s public crops are linked only. No order, login, agreement to special terms or separate reuse permission.

Crop SHA-256

~~~
5e5e57907fe603e5bb042b937dd2d5e045870ea1965a55de995510dce6b603ac  18891019-CHERY.jpg
~~~

## Additional sibling notice (`comparisons/5888/`)

- **Catalogue `#5888`** (*Le Figaro*, 1889-11-08, `Chery.`, Didier Müller crop `18891108-CHERY.jpg`, SHA-256 `c5ec82343417b2bf8646357ad56889beaee28d83cdb7215ed463b63f93bcf531`; not redistributed) is archived under `comparisons/5888/` using the same 25-letter (`O=1..N=25`, no `W`) table with literal letters (`a, e, f, t`) and interspersed cleartext `mais je ne peux`.
- **Replay & control**: 16/18 words exact, 2 marked compositor slips (`6.12.3` = `taq` -> `[ta]`, `retroveras` missing `7=u`, `25.8` -> `[idolatrant]`), 75 symbols, 5,000-trial control `z = 6.87` (0/5,000 exceedances).
- **Reading**: *Ta lettre m'affole, mais je ne peux t'aimer davantage ; me [retrouveras] t'[idolâtrant]. Ne doute pas de moi, t'adore.*
- **Prior readings**: Daniel Navarro Leiva ([Vendredi 8.11.1889 - 18891108-CHERY.md](https://github.com/Dani-Navarr0/Ciphers/blob/96bc407fd2a5be3fe55d695d7d4d7f5a2a27b04e/Solved/Le%20Figaro/1889%20CHERY%20family/Vendredi%208.11.1889%20-%2018891108-CHERY.md)) and Reinhard ([CATALOGUE.md line 396](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L396)) read this notice before this comparison; the reading here agrees with both.
