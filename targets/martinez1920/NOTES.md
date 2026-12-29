# martinez1920: A. Martínez, Teloloapan, to Álvaro Obregón and to Trinidad Mastache, two cipher telegrams of 22 April 1920

Status: in progress. The write-up was held back on 22 Dec 2026: two steps are untried, a separate key table for the copy to Mastache (the review of PR #3164 counts 16 of 19 words with one, against 12) and a same-key search in item 5842 beyond PDF pages 45-50.
State so far: read in part. By the strict count of the read bar 25 of 35 words (71.4%) are exactly what the key gives: 13 of 16 in the copy to Obregón (3 holes, one more than the short-text floor allows, so read in part) and 12 of 19 in the copy to Mastache (63%). 6 more words follow from two declared double values and 4 need a one-letter correction. No code numbers, and the sense is complete in both.
Method: key recovered from ciphertext-only (simulated annealing on the two copies, nothing else given).
Catalogue: 11826.

## The telegrams

Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT), Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inv. 66 (2), fols. 127-128, digitised by the University of New Mexico Libraries: [UNM item 5842 (PDF)](https://econtent.unm.edu/digital/api/collection/fapecft/id/5842/download), PDF 47-48. Two Telégrafos Nacionales forms from Teloloapan, received at Ciudad Bravos (Chilpancingo), Guerrero, on 22 April 1920, both handed in at 9.45 and passed by Capt. E. Corella: no. 3 to General Álvaro Obregón (91 numbers), no. 2 to Lic. Trinidad Mastache (100 numbers). Signed "Atte. A. Martínez".

## What they say, and why it matters

In mid-April 1920 Obregón slipped out of Mexico City in disguise and reached Guerrero, where the state government and its troops came over to him; on 23 April the Plan de Agua Prieta was proclaimed against President Carranza. The day before, Martínez at Teloloapan wires Obregón and Mastache (a Guerrero politician of the movement) that the whole district is "of one accord" and perfectly calm, and awaits orders. The copy for Mastache adds what was not said to Obregón: "Nos falta parque", we are short of ammunition.

## The cipher

One number for each letter, written in two figures from 11 to 41 with no word division: a 11, d 12, s 17 (and 14 once), p 16, b 21, e 22, q 26, t 27, c 31, f 32, i 33, l 34, o 35 (and 41 once), r 36, u 37, y 38. In the Obregón copy m is 15 and n is 25; in the Mastache copy they are the other way round, in all four words where they occur, so the clerk held two versions of the table or misread one. Both copies also write *que* with 35 for q; these values are declared in replay.py.

## How it was read

1. Both copies begin 27-35-12-?-12-33-17-27-36-33-27, so they carry the same text, enciphered letter by letter.
2. Simulated annealing on the 191 numbers with a Spanish quadgram table (no crib) gave *tododistritodeacuerdo ... tranquilidadinalterable ... esperamossusordenesparatodoaquello* on the first runs.
3. The table was set from that text; aligned, the copies show the m/n swap.
4. `control.py`: the key scores -2.423 against a mean of -4.388 and a best of -3.204 for 5,000 shufflings of its letters among its numbers (z = 4.7).

Transcription by Anthropic Claude from the PDF at 300 dpi. One reader, not blind. No check by a person.

## Statistical validation

`docs/_validate.py` (22 Dec 2026), on `validation.tsv` (191 numbers, 20 different numbers; the key's own output, corrections not used; written by `mk_validation.py`), model es-modern: **pass**. The key scores -2.236 per letter; 200 random keys of the same kind average -6.446 (z = 5.1); keys fitted to shuffled text reach -3.421 at best. The test was run after the reading and is not a held-out test. It supports the key, not the open code numbers or the corrected words.

## Transcription doubts

- `ob.p47` "41", fourth number - read: `41`; the Mastache copy has 35 there (*o*); checked: image, decode, the other copy
- `ob.p47` "36" in *acuerdo y* - read: `36`; the Mastache copy has 38 (*y*); checked: image, decode, the other copy
- `ma.p48` "17" in *tranquilidad* - read: `17`; the Obregón copy has 25 there; checked: image, decode, the other copy
- `ma.p48` "36" in *parque* - read: `36`; the sense wants 26 (*q*); checked: image, decode

## Remaining gaps

- second values, 15 n and 25 m in four words of the Mastache copy and 35 q in *que* - blocker: no-key-material; the clerk's table is not known
- corrected words (3) - blocker: no-key-material; the numbers on the forms do not give the letter, and there is no draft in the file

## Escalation

- [x] siblings -; the two copies were read against each other; 11827 on PDF 49 uses the table of the copy to Mastache, with two numbers for each row ([alvarez1920](../alvarez1920/NOTES.md), issue #3464)
- [x] clear-pages -; PDF 45-50 looked at, no decipherment
- [x] known-keys -; not needed, the key comes out of the text
- [x] print -; see PRIOR_ART.md
- [x] key-rebuild -; every number has a value
- [x] retry -; every misfit looked at again on the image

## Reproduce

    python docs/_replay.py martinez1920
    python targets/martinez1920/control.py lang/lexicons/es.json.gz

## Credit

William L. L. Williams V directed the work; Anthropic Claude transcribed, read and wrote it up. The entry was found and vetted by the project's own sweep.

## Independent verification (29 December 2026)

Blind transcription by `kubafracek` (with Google Gemini in Antigravity) from the UNM item 5842 scan, PDF pp. 47-48 rendered at 300 dpi with zoomed line and cell crops, completed before reading any repository files in `targets/martinez1920/`.

- **Agreement with `transcription.txt`:** 190 of 191 cipher groups match exactly (`ob.p47`: 90/91; `ma.p48`: 100/100); total counts match (91 + 100 = 191).
- **One palaeographic discrepancy (`ob.p47`, pos 7):** the form clearly reads **`77`** (not `17`) in `27-35-12-41-12-33-77-27-36-33-27`. Both digits have the same looped top-right corner, flared top-left serif and horizontal mid-crossbar as the `7`s in `27` (pos 1, 8, 11), whereas every `1` on the form (`12`, `41`, `12`) is a plain vertical stroke without crossbar or loop. This matches the catalogue `#11826` vetting read (`77`) independently. Context confirms *distrito* (`17` = *s*), so it is a clerk's slip (echoing the second `7` or the following `27`) rather than a new cipher value. Seen on the form in the review of PR #5128; `transcription.txt` now has 77 (29 Dec 2026).
- **Confirmed doubts and notable digit forms:**
  - `ob.p47`, pos 24 (`36`, *r* in *tranquilidad*): the first digit is heavily overwritten (a `3`- or `7`-like stroke over an earlier rounded figure such as `0` or `6`) before a clear `6`; `36` is sound.
  - `ob.p47`, pos 4 (`41`), pos 22 (`36`, for *y* in *acuerdo y*): both clear on the form.
  - `ma.p48`, pos 22 (`38`, *y* in *acuerdo y*), pos 26 (`17`, for *n* in *tranquilidad*), pos 54 (`14`, *s* in *esperamos*), pos 98 (`36`, for *q* in *parque*): all confirmed as written on the form.
  - `ma.p48` header `Núm.`: a single cursive `2` with a tall upturned terminal flourish (not `21`), confirming "no. 2".
  - Header service lines: `ob.p47` has `94/3, 76 of=` (H.D. `9.45`, H.R. `12.10`); `ma.p48` has `101/4, 04 of=` (H.D. `9.45`, H.R. `11.14`). Both carry `Atte`, `A Martínez` and `Pase / El Cap 1º / E Corella =`.
- **Key pattern confirmed:** `ob.p47` uses `15` for *m* (pos 52) and `25` for *n* (pos 26, 36, 62); `ma.p48` reverses them (`15` for *n* at pos 36, 62, 87; `25` for *m* at pos 52). Both write `35` for *q* in *que* (`ob.p47` pos 80, `ma.p48` pos 75).
- **Scripts re-run:** `python -B docs/_replay.py martinez1920` reproduces (35 words: 25 exact, 71.4%; 88.6% with declared polyphony; 4 marked, 0 unmarked); `python -B targets/martinez1920/control.py lang/lexicons/es.json.gz` reproduces (`-2.423`; 5,000 shuffled mean `-4.388`, best `-3.204`, sd `0.420`, `z = 4.7`, 0 as good).
