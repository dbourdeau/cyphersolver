# Cryptanalytic Notes — Catalogue 5303 (`targets/patino1866`)

- **Exact 128-Word Checksum (`Palabras 128`)**: Under Articles 6 and 18 of the June 1866 Cuban *Instrucción para el Servicio... de la Correspondencia Telegráfica Oficial y Privada* (printed in Quesada 2017, pp. 24–29), each cipher figure group and isolated symbol counts as one word: `29` clear body words (`VE` = 2) + `99` cipher groups = **`128 Palabras`**, proving zero digits were clipped at the right margin.
- **System**: Unspaced 1–99 Spanish homophonic single-letter substitution (`25` active codes: `23` letter codes covering 17 Spanish letters with consecutive/paired homophones `14/53/54=o`, `20/23/28=s`, `32/33=t`, `55/56=l`, plus `1` line-wrap null and `3` closing full-stop null), interspersed with unenciphered Spanish prepositions/conjunctions (`para`, `de`, `y`, `de`, `de que`).
- **Single Morse Slip (`L08.15`)**: In `introducion` (standard 19th-century single-`c` spelling), `20` (`s`, `..---`) was received for `10` (`n`, `.----`), a 1-dot Morse slip consistent with the docket note *"Demorado por mala comunicación"*.
- **Historical Match**: Francisco Marín Villafuerte's *Historia de Trinidad* confirms Col. Francisco Patiño y Domínguez resumed office as Lieutenant Governor of Trinidad in early January 1866 during Captain General Domingo Dulce's crackdown on clandestine *bozal* slave landings along southern Cuba.

## Remaining gaps
- None (text read in full; minor marked transmission/orthographic differences are documented in `reading.md` / `replay.tsv`).

## Transcription doubts
- `5303`: Extracted native 558x523 embedded JPEG via pdfimages; verified 29 clear words + 99 cipher groups = 128 Palabras exact tariff/word-count checksum.

## Escalation
- [x] siblings: checked neighbouring archival records and related Cyphersolver targets (see `PRIOR_ART.md` and `sources.tsv`).
- [x] clear-pages: checked all clear headers, marginalia, and contemporary translations/glosses on the archival scans.
- [x] known-keys: checked published/sibling keys and historical reference tables.
- [x] print: checked published editions and catalogue prior art (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and statistical controls (`control.py`).
- [x] retry: re-checked ambiguous glyphs/codes against enlarged scan crops.
- [x] physical: none (read in full).
