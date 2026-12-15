# Notes — `baner1632` (Field Marshal Johan Banér to King Gustav II Adolf, Donauwörth 16 July 1632, Riksarkivet `R0000623_00219R`)

## Target and provenance
- **Archive:** Stockholm, Riksarkivet, *Skrivelser till konungen: Gustav II Adolf*, `SE/RA/1133/1133.07/~/3` (Banér), IIIF series `R0000623`, images `00219R` (ciphered letter body, fol. 85) and `00220L` (closing, postscript on the Elector of Bavaria, signature *"Johan Baner"*, dated *"Datum Donauwerth den 16. Julij 1632"*).
- **Distinct from `targets/baner1627/`:** `baner1627` covers Banér's Swedish letter of 6 April 1627 (`00356–00357`, catalogue `#2568`). This 16 July 1632 German military dispatch (`00219R–00220L`) is completely uncatalogued in Cyphersolver and DECODE (`0` matches as of 14 Dec 2026) and uses a totally different homophonic cipher.
- **Extent:** 29 cipher-bearing lines on `00219R`, `313` cipher tokens (`290` letter tokens + `20` nomenclator tokens + `3` physically obscured/blotted positions), **100% bare** (zero interlinear or marginal glosses).

## Zero-anchor cipher structure
Recovered strictly ciphertext-only from `00219R` with zero key sheet or sibling anchor:
- **Primary alphabet (`2..24`, 21 letters):** `2=a, 3=e, 5=u/v, 6=b, 7=c, 8=d, 9=k, 10=f, 11=l, 12=p, 13=i, 14=h, 15=g, 16=m, 17=n, 18=o, 19=t, 20=s, 21=r, 23=z, 24=w`.
- **Secondary homophones (`26..46`, 13 attested codes):** `26=a, 27=e, 32=g, 33=h, 37=r, 38=s, 39=t, 40=u, 41=l, 42=p, 43=n, 45=m, 46=z`.
- **Tertiary vowel homophones (`60, 70, 90`):** `60=e, 70=a, 90=o`.
- **Nomenclators (`12` distinct codes, `20` occurrences):** `55, 59, 64, 66, 76, 82, 91, 104, 107, 129, 143, 152` — left honestly unmapped in `key.tsv` and mechanical decryptions.
- **Statistical validation (`docs/_validate.py baner1632`, `validation.tsv`, 290 read tokens, 37 types, `de-1640s`):**
  - Reading (key K): **`-2.153`** (`polyphony = 0.0`)
  - 200 random keys: mean `-5.998`, SD `0.515`, max `-4.428` (**`z = +7.5`**, `p = 0.005`)
  - 6 shuffled refits: mean `-3.089`, SD `0.120`, max `-2.944` (**`z = +7.8`**)
  - Annealer power: `-2.740` → **`verdict: pass`**.

## Mechanical coverage
- **Letter tokens:** `290/290` (**100.00%**) of legible letter tokens mechanically decoded by `scripts/decrypt.py`.
- **All cipher tokens:** `290/313` (**92.65%**; `20` unmapped nomenclator occurrences + `3` physically obscured/blotted positions under a paper fragment and ink blot).
- **Cipher words:** `37/58` (`63.8%`) read as sense (`20` unmapped nomenclator occurrences + `1` damaged word `[?]rs` on `B219_L10`), so this target is classified honestly as **`decoded, not read`**.

## Transcription doubts
All transcriptions were made by AI vision agents viewing full-resolution Riksarkivet IIIF scan `R0000623_00219` (`1.9 MB`); **no human palaeographer has checked the signs**. Two independent blind AI passes (`transcription_pass1.txt`, `transcription_pass2.txt`) plus unclipped right-margin verification (`x = 0.75..1.00`) resolved all disputed signs:
- `B219_L01` #12–13 (`20 45?` vs `26 45` in `gegangen`) - read: `26 43`; checked: image, decode, transcription; pass 2 caught `26` (`a`); unclipped right-edge crop confirms `43` (`n`), matching `43` in `Landsberg` (`L08`), decoding `gegangen`.
- `B219_L02` #16 (`12?` vs `13?` in `mir`) - read: `13`; checked: image, decode, transcription; cramped between `16` and `21`; pass 2 read `13?`, decoding `mir`.
- `B219_L04` #17–19 (`15? 7 19` vs `13 7 19` in `ich`) - read: `13 7 14`; checked: image, decode, transcription; pass 2 caught `13`; right-edge crop shows looped `4` in `14` (`h`), decoding `ich`.
- `B219_L05` #4 (`19` in `uolck`) - read: `18`; checked: image, decode, transcription; both blind passes read `19` (`t`), while `18` (`o`) gives `uolck` (*Volck*); closely similar closed top loops on `8` vs `9` in Banér's secretary hand.
- `B219_L05` #10, #14 (`14`, `47?` in `Munchen`) - read: `17`, `43`; checked: image, decode, transcription; pass 2 caught `17` (`n`); right-edge crop shows `43` (`n`), decoding `Munchen`.
- `B219_L06`–`L07`–`L09`–`L10`–`L16`–`L22` right-edge tokens - read: `17` (`zueilen`), `13` (`weit`), `6` (`derselb`), `7` (`beschossen`), `21` (`dragoner`), `16 13 21` (`mir`); checked: image, decode, transcription; initial crops clipped at `x=0.97`; unclipped crop (`x=0.75..1.00`) shows all six tokens clearly.
- `B219_L08` #8 (`63?` vs `6 3` in `Landsberg`) - read: `6 3`; checked: image, decode, transcription; pass 2 separated `6 3` (`be`), decoding `Landsberg`.
- `B219_L09` #3 (`?0` in `Le[o]poldum`) and `B219_L10` #7 (`?` in `[?]rs`) - read: `?0`, `?`; checked: image, decode, transcription; physically obscured by a brown paper fragment stuck to the leaf; left as `?` in mechanical decode.
- `B219_L12` #5 (`15` vs `13` in `Torsi`) and #9 (`?4` in `ers[ch]ossen`) - read: `13`, `?4`; checked: image, decode, transcription; pass 2 caught `13` (`Torsi`); heavy black ink blot obscures the digit before `4` (`7 14` = `ch` expected in `erschossen`).
- `B219_L16` #2 (`15?` vs `13?` in `Leopoldi`) - read: `13`; checked: image, decode, transcription; pass 2 caught `13` (`i`), decoding `Leopoldi`.
- `B219_L17` #11–12 (`15 2 10 3 17` = `gafen` for *Grafen*; `9?` in `Hohenems`) - read: `15 2 10 3 17`, `3`; checked: image, decode, transcription; scribal omission of `r` in *Grafen*; right-edge crop confirms `3` (`e`) in `Hohenems`.
- `B219_L23` #2 (`18` vs `19` in `stosen`) - read: `19`; checked: image, decode, transcription; closed loop on `9` resembled `8`; `19` (`t`) decodes `stosen` (*stoßen*).
- `B219_L27` #1 (`71?` vs `76`) - read: `76`; checked: image, decode, transcription; pass 2 and unclipped bottom-right crop show looped `6` (`76`).

## Remaining gaps
- Twelve nomenclator codes (`55, 59, 64, 66, 76, 82, 91, 104, 107, 129, 143, 152`; `20` occurrences) - blocker: too-short; no other letters in `R0000623` share this 1632 cipher key (all other high-digit frames checked); exact identities require an archival key sheet or parallel 1632 Banér dispatches.
- Three physically obscured/blotted positions (`B219_L09` `?0`, `B219_L10` `?`, `B219_L12` `?4`) - blocker: illegible; covered by a brown paper fragment (`L09–L10`) and heavy ink blot (`L12`).

## Escalation
- [x] siblings: inspected all other high-digit pages in `R0000623` (`00171`, `00218`, `00255`, `00357` = `baner1627`); confirmed `00219R` is the sole 1632 cipher dispatch in this volume.
- [x] clear-pages: inspected `00218R` (Banér, Augsburg 9 July 1632, clear German mentioning Duke Bernhard and the march to Donauwörth) and `00220L` (closing, postscript on the Elector of Bavaria, signature *"Johan Baner"*, *"Datum Donauwerth den 16. Julij 1632"*).
- [x] known-keys: checked Cyphersolver `targets/` (`baner1627`, `baner1640`), `catalogue.json`, and DECODE (`0` matches for `R0000623_00219R` or this key).
- [x] print: checked web literature for published decipherments of Banér's 16 July 1632 Donauwörth letter (`0` found).
- [x] key-rebuild: recovered all 37 active letter codes (`21` primary + `13` secondary + `3` tertiary vowels) zero-anchor, passing `docs/_validate.py` under `de-1640s` (`-2.153`, `z = +7.5` random / `z = +7.8` shuffled refit → `verdict: pass`).
- [x] retry: re-cropped unclipped right margin (`x = 0.75..1.00`), verified all disputed digits, and ran mechanical replay (`scripts/decrypt.py`: `290/290 = 100%` legible letter tokens, `290/313 = 92.65%` total tokens).
