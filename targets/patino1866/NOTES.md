# Cryptanalytic Notes — Catalogue 5303 (`targets/patino1866`)

Status: read (17 of 17 cipher words read, `read_share: 1.0`; 16 exact + 1 emended 1-dot Morse slip `introducio[n]`).

- **Exact 128-Word Checksum (`Palabras 128`)**: Under Articles 6 and 18 of the June 1866 Cuban *Instrucción para el Servicio... de la Correspondencia Telegráfica Oficial y Privada* (printed in Quesada 2017, pp. 24–29), each cipher figure group and isolated symbol counts as one word: `29` clear body words (`VE` = 2) + `99` cipher groups = **`128 Palabras`**, proving zero digits were clipped at the right margin.
- **System**: Unspaced 1–99 Spanish homophonic single-letter substitution (`25` active codes: `23` letter codes covering 17 Spanish letters with consecutive/paired homophones `14/53/54=o`, `20/23/28=s`, `32/33=t`, `55/56=l`, plus `1` line-wrap null and `3` closing full-stop null), interspersed with unenciphered Spanish prepositions/conjunctions (`para`, `de`, `y`, `de`, `de que`).
- **Single Morse Slip (`L08.15`)**: In `introducion` (standard 19th-century single-`c` spelling), `20` (`s`, `..---`) was received for `10` (`n`, `.----`), a 1-dot Morse slip consistent with the docket note *"Demorado por mala comunicación"*.
 Francisco Patiño y Domínguez resumed office as Lieutenant Governor of Trinidad in early January 1866 during Captain General Domingo Dulce's crackdown on clandestine *bozal* slave landings along southern Cuba.

## Remaining gaps
- None (text read in full; minor marked transmission/orthographic differences are documented in `reading.md` / `replay.tsv`).

## Transcription doubts
- `38` / `35` (L04, group 2) - read: `38` (`c` in `costa`); checked: image (Quesada PDF p. 25, 558x523 px), decode; at 558 px the second digit is slightly blurred between `8` and `5`, and `38 = c` fits `costa`.
- `91` / `95` (L09, group 4) - read: `91` (`p` in `capturarlos`, only `p` in the telegram); checked: image, decode; narrow second digit on the 558 px facsimile, confirmed by `capturarlos`.
- `44` / overwritten group (L10, middle) - read: `44` (`o` in `lo`); checked: image, decode; overwritten stroke in L10 resolved by the clear Spanish clause `caso de que lo intentasen`.
- End of L06 (`introducio[n]`) - read: `introducio[n]` (1-dot Morse slip at line end); checked: image, decode; 98 of 99 figures exact across the telegram.

## Escalation
- [x] siblings: checked Quesada (1892) p. 25 and surrounding pages in the online PDF for telegrams no. 30/32 and Dulce's telegram of 3 January 1866; only no. 31 is reproduced in facsimile on p. 25.
- [x] clear-pages: read the clear Spanish lead-in and official header on Quesada p. 25 directly; the cipher continues the sentence seamlessly.
- [x] known-keys: checked 19th-century Spanish/Cuban keys in the repository; the 2-digit table of telegram no. 31 was recovered ciphertext-only.
- [x] print: checked Quesada (1892) p. 25 and online catalogue records (`PRIOR_ART.md`); no published decipherment of no. 31 was located (uncited secondary references removed).
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py patino1866 --check`: 98/99 figures exact, 1 marked slip) and 5,000-shuffle control (`control.py`).
- [x] retry: re-checked L04 (`38/35`), L06 end (`introducio[n]`), L09 (`91/95`), and L10 on the 558x523 px facsimile.
- [n/a] physical: all 17 cipher words are read (`17/17 = 1.0`, 16 exact + 1 emended Morse slip); higher-resolution archive photography would only confirm the four blurred figures listed under Transcription doubts.
