# Cryptanalytic Notes — Catalogue 5303 (`targets/patino1866`)

Status: read (16 of 17 cipher words exact; 1 Morse slip counted as a hole, within the short-text floor).

- **Exact 128-Word Checksum (`Palabras 128`)**: Under Articles 6 and 18 of the June 1866 Cuban *Instrucción para el Servicio... de la Correspondencia Telegráfica Oficial y Privada* (printed in Quesada 2017, pp. 24–29), each cipher figure group and isolated symbol counts as one word: `29` clear body words (`VE` = 2) + `99` cipher groups = **`128 Palabras`**, proving zero digits were clipped at the right margin.
- **System**: Unspaced 1–99 Spanish homophonic single-letter substitution (`25` active codes: `23` letter codes covering 17 Spanish letters with consecutive/paired homophones `14/53/54=o`, `20/23/28=s`, `32/33=t`, `55/56=l`, plus `1` line-wrap null and `3` closing full-stop null), interspersed with unenciphered Spanish prepositions/conjunctions (`para`, `de`, `y`, `de`, `de que`).
- **Single Morse Slip (`L08.15`)**: In `introducion` (standard 19th-century single-`c` spelling), `20` (`s`, `..---`) was received for `10` (`n`, `.----`), a 1-dot Morse slip consistent with the docket note *"Demorado por mala comunicación"*.
Marín Villafuerte, *Historia de Trinidad*, PDF p. 31 (printed pp. 62-63), list of lieutenant governors (sources.tsv): Colonel Francisco Patiño held the post from 26 June 1863 until October 1868 and again from 4 January 1869, so he was in office in January 1866. (Corrected in the claims review of 21 Dec 2026: the earlier note read the 1869 return as 1866. Dulce as Superior Civil Governor and the link to his campaign against *bozal* landings are not from the sources and not checked.)

## Remaining gaps
- `introducio[n]` (L08.15): clerk's Morse slip (`20` received for `10`), counted as a hole; blocker: the slip is in the only received copy. Other minor marked transmission/orthographic differences are documented in `reading.md` / `replay.tsv`.

## Transcription doubts
- 38 / 35 (L04.3) - read: 38 (i in cuidar); checked: image (Quesada 2017 p. 25, 558x523 px), decode
- 91 / 95 (L09.10) - read: 91 (p in capturarlos, the only p); checked: image, decode
- overwritten group (L10) - read: as transcribed; checked: image, decode (lo = 56 54)
- 19 20 (L06 end) - read: 19 20 (es of este); checked: image, decode

## Escalation
- [x] siblings: checked Quesada (2017) p. 25 and surrounding pages in the online PDF for telegrams no. 30/32 and Dulce's telegram of 3 January 1866; only no. 31 is reproduced in facsimile on p. 25.
- [x] clear-pages: read the clear Spanish lead-in and official header on Quesada p. 25 directly; the cipher continues the sentence seamlessly.
- [x] known-keys: checked 19th-century Spanish/Cuban keys in the repository; the 2-digit table of telegram no. 31 was recovered ciphertext-only.
- [x] print: checked Quesada (2017) p. 25 and online catalogue records (`PRIOR_ART.md`); no published decipherment of no. 31 was located (uncited secondary references removed).
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py patino1866 --check`: 98/99 figures exact, 1 marked slip) and 5,000-shuffle control (`control.py`).
- [x] retry: re-checked L04 (`38/35`), L06 end (`19 20`), L08.15 (`introducio[n]`), L09 (`91/95`), and L10 on the 558x523 px facsimile.
- [n/a] physical: 16 of 17 cipher words exact (`16/17 = 0.941`; the Morse slip `introducio[n]` counts as a hole, within the short-text floor); higher-resolution archive photography would only confirm the four blurred figures listed under Transcription doubts.
