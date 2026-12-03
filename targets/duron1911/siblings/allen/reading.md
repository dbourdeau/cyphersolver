# Readings of three outgoing documents of Federico González Garza to Braulio Hernández, 29 Mar - 1 Apr 1911

Contributed by Ashton Allen (ashtonwallen; with OpenAI Codex and Python) in issue #1087 (29 Nov 2026), from the file his
issue links (github.com/ashtonwallen/ciphers, commit 78fa4773a5, `complete-mexico/full-texts.md`). Copied and counted here
on 1 Dec 2026 by Claude (AI agent) for Daniel Bourdeau, who decided that these three documents are **held with the
sibling telegrams of catalogue 1462** (this folder's parent, `../`, Daniel Jalkut's PR #831), not filed in
`targets/hernandez1911/`, as the four sibling telegrams of 21 Nov 2026 are. Not compared with the images here; no person
has checked them.

Key: the archive's card headed *Hernández* (CEHM CMXV.16.1557.1, scan 16), five letter swaps both ways (L-A, N-E, R-I,
S-O, T-U), as in `../../../hernandez1911/key.tsv`, applied unchanged. Decryption: `decryption.txt` (`decode.py`).

Marks, as in `../reading.md`: `{x}` a letter supplied against the key's output (the word counts as a hole). Coded words
are in capitals in the Spanish; the rest of each document is in clear. Counts are by coded words, only sure words count.
The writer's own spellings that the key gives (Villareal, docientos, canon) are read as written; the translation gives
the standard forms.

## CMXV.15.1432.4-4: González Garza, El Paso, 29 Mar 1911, telegram to Hernández (care of José Pineda, Presidio)

> El Paso, Texas, 29 de marzo de 1911. Braulio Hernández, care José Pineda, Presidio, Texas. Telegramas confusos; ¿qué
> significa TOTAL 160 HOMBR{E}S y capitulación? Ratifico mensaje del 27. González Garza.
>
> The telegrams are confusing; what do "total, 160 men" and "capitulation" mean? I confirm my message of the 27th.

- Key output of the coded words: `total hombrs`. The cipher `hsmbio` has six letters and lacks the E; the incoming
  telegram of 28 March (CMXV.15.1430.3-3, `../reading.md`) has the same word with the E (`eulhs mbino` ... hombres).
- **Count (decision by Daniel Bourdeau, 1 Dec 2026: hombr{e}s is a hole): 1 of 2 coded words sure.** Under the README
  short-text floor (fewer than 40 cipher words, at most 2 holes) the telegram would count as read. The number 160 and
  "capitulación" are in clear.

## CMXV.15.1437.1: González Garza, El Paso, 30 Mar 1911, letter to Hernández, Presidio (2 pp., initialled F. G. G.)

> [...] en vista de las circunstancias y de que de Washington me encarecen la necesidad de la toma de Ojinaga, ya se
> decidió que VILLAREAL SALDRA pronto con cerca de DOCIENTOS HOMBRES llevando CANON MANEJADO POR Thatcher. [...]
>
> In view of the circumstances and the urgency with which I am pressed from Washington about taking Ojinaga, it has been
> decided that Villarreal will leave shortly with about two hundred men, taking a cannon operated by Thatcher.

- Key output: `villareal saldra docientos hombres canon manejado por`. **7 of 7 coded words sure.** The rest of the
  letter is in clear (the full Spanish text and English are in the contributor's file and in `transcription.txt`): none
  of Hernández's coded messages has arrived correctly; a fuller letter is awaited; Carrasco has deserted; Washington
  presses for the taking of Ojinaga; money received but not the "píldoras"; Olivas is shipping what was bought; help
  will come soon. The CEHM record (no. 8970, in `research/latam_mexico/cehm_hits.json`) summarises the letter the same
  way.

## CMXV.17.1672.2-2: González Garza, El Paso, 1 Apr 1911, telegram to Hernández (care of José Pineda, Presidio)

> No podemos auxiliar CHIHU AHUA hasta tomar OJINAGA; suspensa telegramas, ninguno se entiende; escriba. González Garza.
>
> We cannot help Chihuahua until we take Ojinaga. Stop sending telegrams; none can be understood. Write.

- Key output: `chihu ahua ojinaga`; "Chrht lhtl" is one place name, Chihuahua, written in two groups. **2 of 2 coded
  words sure** (16 letters). "suspensa" (for suspenda) is in clear and not counted.

## Summary

| Document | Coded words | Sure | Holes | Note |
|---|---|---|---|---|
| CMXV.15.1432.4-4 (29 Mar) | 2 | 1 | 1 (hombr{e}s) | short-text floor would apply |
| CMXV.15.1437.1 (30 Mar) | 7 | 7 | 0 | |
| CMXV.17.1672.2-2 (1 Apr) | 2 | 2 | 0 | |

Prior readings: none found by the contributor in the project's notes, catalogue, issues and pull requests; printed
editions (Narváez 2011 and 2019) not searched by him or here.
