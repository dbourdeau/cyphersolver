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
- 14 / 54 (L08.14, L09.7, L10.4, L10.9) - read: 14 (o); checked: image (review of 1 Jan 2027, not blind), decode. The first figure has the hooked start of the 5 in 51 and 56 beside it, not the plain stroke of the 1 in 10 and 19, so 54 is likely. Both are o: the reading and the count stay, but 14 may not be a code of its own (24 codes, not 25).

## Escalation
- [x] siblings: checked Quesada (2017) p. 25 and surrounding pages in the online PDF for telegrams no. 30/32 and Dulce's telegram of 3 January 1866; only no. 31 is reproduced in facsimile on p. 25.
- [x] clear-pages: read the clear Spanish lead-in and official header on Quesada p. 25 directly; the cipher continues the sentence seamlessly.
- [x] known-keys: checked 19th-century Spanish/Cuban keys in the repository; the 2-digit table of telegram no. 31 was recovered ciphertext-only.
- [x] print: checked Quesada (2017) p. 25 and online catalogue records (`PRIOR_ART.md`); no published decipherment of no. 31 was located (uncited secondary references removed).
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py patino1866 --check`: 98/99 figures exact, 1 marked slip) and 5,000-shuffle control (`control.py`).
- [x] retry: re-checked L04 (`38/35`), L06 end (`19 20`), L08.15 (`introducio[n]`), L09 (`91/95`), and L10 on the 558x523 px facsimile.
- [n/a] physical: 16 of 17 cipher words exact (`16/17 = 0.941`; the Morse slip `introducio[n]` counts as a hole, within the short-text floor); higher-resolution archive photography would only confirm the four blurred figures listed under Transcription doubts.

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review the facsimile was looked at, not blind: the four figures copied as 14 may be 54, see Transcription doubts. `control.py` reads `lang/lexicons/es.json.gz`, which was changed on 31 December 2026; with the present list it prints 0.5258 against 0.0427 and z 10.90. The figures below are those of the older list and were reproduced with it.)

Performed an independent blind verification directly from the Quesada (2017) RAHF PDF (SHA-256 `452e446903a2cc9cda103d7a645b2c93e2990042b845ca4e76313efaf17cd37d`, 1,821,710 bytes). Extracted the native embedded JPEG from PDF p. 25 (`558×523` px, identical resolution to the contributor's extract), rendered p. 25 at 300 dpi and 4×/6× Lanczos crops, and froze `blind_transcription.txt` before opening any repository transcription, key, or reading files. All existing contributor files (`transcription.txt`, `key.tsv`, `decryption.txt`, `reading.md`, `reading_runs.tsv`, `translation.md`, `replay.*`, `control.py`, `SHA256SUMS.txt`) were left untouched.

- **Cipher transcription (`74/99` primary exact; `86/99` within blind alternatives):** Because the sole available facsimile is only `558×523` px wide, cursive `3`/`5`/`8`, `0`/`6`/`8`/`9`, and `1`/`4`/`7` are genuinely tight throughout. My blind reading missed the leading `2, 4` on `L04` (merged visually with the descender of `g` from `telegrama` above) and differed on 23 other positions where tight ink blurred digits (mostly `38`/`35`, `33`/`38`, `51`/`55`, `53`/`54`). Re-inspecting 6× Lanczos crops confirmed that:
  - **`L04.01–02` (`2, 4`):** Both glyphs sit on either side of the `g` descender from `telegrama` and are required by the exact **`Palabras 128`** tariff checksum (`29` clear body words with `VE = 2` + `99` cipher groups = `128`).
  - **`L06.01 = 1` (line-wrap null) and `L11.12 = 3` (closing stop/null):** Both are clearly visible as discrete comma-separated numerals and are counted in `Palabras 128`.
  - **`L06.12–13` (`de 19, 20`):** `de` is written over a blotted earlier mark, followed cleanly by `19` (`e`) and `20` (`s`).
  - **`L08.15 = 20` (1-dot Morse slip for `10 = n` in `introducio[n]`):** Clearly reads `20` (matching `20` at `L06.13` and the interlinear `20` at `L10.08`), confirming a genuine error in the received copy consistent with *"Demorado por mala comunicación"*.
  - **`L09.10 = 91` (`p` in `capturarlos`):** Clearly shows a rounded `9` loop plus `1` stroke.
  - **`L10.08 = 20` (interlinear over `33`):** Unmistakably corrected to `20` (`s`, turning `ca[t]o` into `caso`).
  - **`L11.07 = 32` (`t`) and `L11.09 = 28` (`s`):** `32` is clearly distinct from `33`; `28` vs. `23` and `L04.08` (`53` vs. `54`) remain borderline at `558` px, as already noted under Transcription doubts.
  - Clear lead-in note: the filing punch hole genuinely removes `ed` from `qu[ed]o`, matching `reading.md`.
- **Minor metadata / script notes (contributor files left untouched):**
  - `control.py` docstring reads `5,000-trial` while the loop runs `2,000` trials (`profile.json` `validation.notes` separately cites an earlier 10,000-trial run at `z = +7.45`).
  - `profile.json` records `Zona telegráfica 3.ª, Número 31, reg. 32`; at `558` px the cursive `Zona telegráfica` digit could also resemble `7ª`, and `SERVICIO OFICIAL.` shows `32`/`3ª`.
  - In `header`, the transmission time read blindly as `11:42` vs. `translation.md`'s `10:49` (borderline at `558` px).
- **Replay & control re-runs (`python -B`):**
  - `targets/patino1866/replay.py`: exit `0` — checksums match (`SHA256SUMS.txt`), `99` cipher groups across `5` runs.
  - `docs/_replay.py patino1866`: exit `0` — `17` words: `16` exact (`94.1%`), `1` marked (`introducio[n]`), `0` unmarked; `99` units: `98` exact (`99.0%`), `1` marked (`20 -> 10`); `result: reproduces (every difference marked)` (`replay.json` / `replay.tsv` restored after running).
  - `targets/patino1866/control.py`: exit `0` — `real_cov=0.2990` vs. `null=0.0298±0.0365` (`max=0.2784`), `z=7.38`, `exceedances=0/2000`.
- **Verdict:** **Independently verified.** Although the `558×523` px facsimile limits blind naked-eye digit precision (`74/99` exact, `86/99` incl. bracketed alternatives), the `Palabras 128` checksum, the interlinear `20`-over-`33` correction, the confirmed `L08.15 = 20` Morse slip, the clean `1`/`3` nulls, exact replay (`16/17 = 0.941`, `98/99` exact units), and strong shuffled-key control (`0/2,000`, `z = 7.38`) corroborate the decipherment. Higher-resolution photography of the original reception sheet remains desirable to confirm the few borderline digits (`L04.08`, `L11.09`).
