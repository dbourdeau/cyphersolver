# Pierre in Le Figaro, 19 December 1896 (catalogue 7224)

Status: no write-up

The writer asks for a meeting for the third time. The [notice](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18961219-Pierre.jpg) has a clear heading, PIERRE, and three lines of cipher in the personal column of [Le Figaro, 19 December 1896](https://gallica.bnf.fr/ark:/12148/bpt6k283865k). Nothing in the notice identifies either correspondent.

## Reading

Indispensable te voir en personne, mais non pour d’Antin. Te supplie pour la troisième fois fixer rendez-vous.

I must see you in person, but not for d’Antin. For the third time, I beg you to set a date to meet.

[Transcription](transcription.txt) · [Key](key.tsv) · [Decryption by line and word](decryption.tsv) · [French](reading.txt) · [English](english.txt)

## Published readings

[Reinhard (aureleindicia)](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/README.md#correspondance-pierre-du-19-décembre-1896) gives the five substitutions and the [reading](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md) under 18961219-Pierre. [Daniel Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1877-1900%20simple%20keys/Samedi%2019.12.1896%20-%2018961219-Pierre.md) gives the same literal text. He supplies *de* before *fixer* in his edited French. There is no group for it in the print. The French here keeps the compressed wording and restores accents, punctuation and the hyphen in *rendez-vous*.

[Catalogue 7224](https://cyphersolver.com/solve/7224.html) records an unsolved listing on 8 December 2026. On 12 December the [Müller index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) for 1896, with both statuses, readings and tables selected, showed the reading signed dnl. This verification uses both published solutions.

## Key and check

Replace a, e, i, o, u with b, f, k, p, x respectively. Leave consonants unchanged. For instance the two p's in ppxr stand for p and o in that order, giving *pour*. The decryption lists all possible letters in braces before giving the reading for each group.

The 18 groups retain the printed word spaces, so d'bntkn counts once and rfndfz vpxs twice. All 89 letters re-encipher exactly. That alone cannot settle choices between two letters. As a separate check, [candidates.py](candidates.py) encodes every distinct word in the project's 28-text French Gutenberg corpus, ignoring case and accents, and lists every match. For d'bntkn it tests the name after the apostrophe. The script uses the printed groups alone to find candidates. The published reading was known when the check was devised.

Seventeen groups have one match each in that corpus, including *Antin*. For fpks it gives *fois* (1,225 occurrences) and *épis* (14). Only *fois* fits *pour la troisième ...*. Other vocabularies may give other candidates. The reading leaves the reference of d’Antin open. Navarro Leiva suggests the Chaussée-d’Antin or a person. The English keeps the name without choosing either.

## Transcription doubts

- none: checked: image, decode, transcription. The letters and spaces on all three lines of Didier Müller's crop agree with both published transcriptions after normalizing the apostrophe. The two occurrences of ppxr print alike. The choice of plaintext letters comes from the key and French context.

## Remaining gaps

- none: all 18 printed groups read, with no supplied letter or word. The identity behind d’Antin is unknown.

## Escalation

- [x] known-keys and print. Both publications give the same key for this exact notice.
- [n/a] siblings and clear-pages. The complete notice is on the crop and there is no unread group to pursue.

## Reproduction

Andrew Aymeloglu requested the verification. OpenAI Codex (GPT-6) checked the image against the two transcriptions, compared the readings, wrote the Python checks and prepared the translation and notes. No blind test or human check is claimed. Source gallica.bnf.fr / Bibliothèque nationale de France, crop by Didier Müller, linked only. Crop SHA-256 `e1b75bfda2ff4d500e1ac2730cf896417fe87300974e5f182ee372993656bd67`.

From the repository root run

```
python3 targets/figaro1896pierre/replay.py
python3 docs/_replay.py figaro1896pierre --check
python3 -m lang.corpora fr-gutenberg
python3 targets/figaro1896pierre/candidates.py
python3 docs/_validate.py figaro1896pierre
```

The corpus used here has SHA-256 `059ef5f4ff4355178426f64c342b724188ffe7f53cccb472c038d7391d11b9bf`. The repository replay allows the declared alternate letters. Its first-choice output alone matches 79 letters and the alternate values account for the other 10. The statistical test assumes a single value per sign and reports “not applicable” at 11.2% polyphony.
