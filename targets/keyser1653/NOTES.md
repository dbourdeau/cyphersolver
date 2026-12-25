# Nanningh Keyser (Copenhagen) to States of Holland / Johan de Witt, 25 January 1653 N.S. (Nationaal Archief 3.01.17 inv. 1531 & 1.01.02 inv. 8464)

Status: read (2 of 2 bare cipher words exact from the known 1653 States General key, 100%; 25 December 2026).

**AI-reviewed only.** Craig Vander Galien directed the project and has not yet checked these scans or readings by eye. Figures were confirmed both by an internal blind check (Gemini 4 Carbon, 25 Dec 2026) and by an independent archival witness (`1.01.02 inv. 8464:0200R`).

Two unglossed cipher words (`13,19; 17,33,56,16;` -> **de elue**, *the Elbe*) in a First Anglo-Dutch War maritime-blockade dispatch of Dutch envoy Nanningh Keyser from Copenhagen (15/25 January 1653). While the rest of the blockade sentence (*voor*, *'t rift*, *Maelstrant*, *in Sweden*) carries contemporary interlinear glosses on `3.01.17 inv. 1531:0019R`, `de elue` was left bare — and the parallel States General Verbaal copy (`1.01.02 inv. 8464:0200R` ll. 17–19) keeps the entire 7-word clause in bare cipher, confirming all six digits cleanly without the crossed-out smudge present between `33,` and `56,16;` on `1531:0019R`.

This target uses the same 1–66 homophonic key as `targets/beuningen1653` (Van Beuningen, Sweden) and `targets/beverningk1653` (Beverningk, London, citing R. Fruin, *Brieven van Johan de Witt* I, 1906, p. 72), kept in its own folder for a separate writer, post, and inventory following `beverningk1653`.

## The system and the key

- **Key (`key.tsv`):** the 1653 States General 1–66 alphabetical homophonic cipher (`1–8 = a`, `9–10 = b`, `11–12 = c`, `13–14 = d`, `15–19 = e`, `20–21 = f`, `22–23 = g`, `24–25 = h`, `26–30 = i`, `31–32 = k`, `33–34 = l`, `35–36 = m`, `37–38 = n`, `39–43 = o`, `44–45 = p`, `46–47 = q`, `48–49 = r`, `50–51 = s`, `52–53 = t`, `54–58 = u/v`, `59–60 = w`, `61–62 = x`, `63–64 = ij/y`, `65–66 = z`) plus three-digit nomenclator codes. All six tokens of `13,19; 17,33,56,16;` (`13=d, 19=e, 17=e, 33=l, 56=u, 16=e`) are `gloss_direct` in `targets/beuningen1653/key.tsv` as well as in Keyser's own glossed words on `1531:0019R`.
- **Bonus Denmark nomenclator confirmation on the same folio:** Paragraph 2 of `1531:0019R` (glossed) and `8464:0200R` (clear) independently confirm `131 = vlote van Denemarcken / armade bij Denemarcken`, `133 = de Sont`, `135 = de Coninginne van Sweden`, `137 = d'armade van Sweden / de Sweetse vloote`, and `157 = Engelandt`. (Note that Keyser's Denmark-theater `133 = de Sont` is grammatically singular and does not resolve plural `133:` in Van Beuningen's 20 March 1654 Uppsala letter.)
- **Clear-copy audit:** no clear copy found in 1.01.02 inv. 8464 (25 Jan 1653 SG copy keeps 'de elue' in bare cipher on 0200R); parallel 1.01.02 inv. 12586.41, 12586.38, 7249, 11121 not checkable online.

## Checks

- **Two independent archival witnesses:** `3.01.17 inv. 1531:0019R` (6/6 bare digits locked pre-key and confirmed by Gemini 4 Carbon blind check) and `1.01.02 inv. 8464:0200R` (6/6 matching bare digits on 3600 px scan, confirming the ink without the crossed-out false start).
- **Mechanical replay (`docs/_replay.py keyser1653 --check`):** 2 of 2 words exact (`100%`), 0 unmarked differences.
- **Statistical validation (`docs/_validate.py keyser1653 --write`):** records `too short` (6 tokens). On the clean DBNL 17th-century Dutch bigram LM (small-sample sanity check only), `0/65` cyclic shifts (`z = +2.55`) and `0/1,000` homophone-preserving permutations (`z = +2.39`) exceed the real key.

## Transcription doubts

- `17,33,[crossed-out],56,16` (`1653-01-25` W02, `1531:0019R` L6–7) - read: `17, 33, 56, 16` (`elue`); checked: image, decode, transcription; `1531:0019R` has a struck-out smudge at the end of line 6 between `33,` and `56,16;`, and the parallel States General witness `1.01.02 inv. 8464:0200R` L17 prints `13,19; 17,33,56,16;` cleanly with zero smudge, confirmed by internal blind check (Gemini 4 Carbon).

## Files

- `key.tsv`: 1653 States General 1–66 key plus Keyser's Denmark nomenclator codes `131, 133, 137`.
- `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`: figures, mechanical decode, Dutch reading (`⟦...⟧`), and English translation.
- `replay.py`, `replay.tsv`, `replay.json`, `validation.tsv`, `PRIOR_ART.md`, `profile.json`.
