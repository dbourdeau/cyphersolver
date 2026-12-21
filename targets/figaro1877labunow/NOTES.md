# Notes on figaro1877labunow (Le Figaro, 1877-06-21, Catalogue #5624)

Status: no write-up (read from existing decipherment; 13 of 14 cipher words exact in replay, 84/85 letters, read under the Figaro short-text rule)

## Overview
Printed personal notice headed `LABUNOW` and signed `Mageroliputy` in *Le Figaro* (1877-06-21). The signature `Mageroliputy` is itself the Polish reciprocal pair-swap key (`MA-GE-RO-LI-PU-TY`, i.e., `m<->a, g<->e, r<->o, l<->i, p<->u, t<->y`), a classic member of the Polish *gaderypoluki* / *politykarenu* reciprocal-pair family where all other consonants remain unchanged.
- Ciphertext (85 letters across 14 words, 21 distinct letters): `Urstima arjgj nmjdorzszgj zrngczcg l dzlgclpira ur eromcta bpslmkp ilsyrw wtsimiga dr Clgblg szgsc`
- Plaintext (Polish): Posyłam mojej najdroższej żoneczce i dzieciulom po gorącym buziaku; listów wysłałem do Ciebie sześć.
- Translation: I send my dearest little wife and little children a warm kiss each; I have sent you six letters.

## Prior art
Daniel Navarro Leiva (`daniel-navarro-leiva`) published a proposed reading (`Jeudi 21.6.1877 - 18770621-LABUNOW.md`), pointed out by Craig Vander Galien (`vandergalien`, issue #2435). Here the notice was independently transcribed from the Gallica facsimile crop, decoded directly from the embedded signature key `MA-GE-RO-LI-PU-TY`, mechanically replayed, and verified with a 5,000-trial Polish trigram permutation control (`first_break: false`).

## Transcription doubts
- `1` (L01 end) - read: `[i]` (printed digit `1` for letter `l` -> `i` in the Polish cipher); checked: image, decode, Navarro Leiva.
- `bpslmkp` (word 9, `Didier Müller crop 18770621-LABUNOW.jpg`) - read: `busiaku`; checked: image, decode; prints `s` rather than `z` (for standard Polish *buziaku*), reflecting original phonetic/orthographic spelling preserved without emendation.
- `dzlgclpira` (word 6, `Didier Müller crop 18770621-LABUNOW.jpg`) - read: `dzieciulom`; checked: image, decode; affectionate Polish diminutive for *dzieciom* ('to the little children').

## Escalation
- [x] siblings: searched `catalogue.json` (1877 Le Figaro Polish notices) and `Dani-Navarr0/Ciphers` for other Labunow-signed notices; no second notice uses this key.
- [x] clear-pages: The key itself (`Mageroliputy`) is printed in clear as the notice's signature.
- [x] known-keys: Reciprocal 6-pair swap `MA-GE-RO-LI-PU-TY` (`m<->a, g<->e, r<->o, l<->i, p<->u, t<->y`); matches prior attribution to Daniel Navarro Leiva.
- [x] print: Directly verified from Didier Müller's Gallica facsimile crop `18770621-LABUNOW.jpg`, linked in sources.tsv.
- [x] key-rebuild: Directly read from the signature `Mageroliputy` and confirmed by 5,000-trial Polish trigram permutation control (0 exceedances).
- [x] retry: Mechanical replay via `docs/_replay.py figaro1877labunow --check` reproduces with `unmarked 0 (0.0%)`.
- [n/a] physical: No archival visit required; the Gallica print crop is fully legible.
