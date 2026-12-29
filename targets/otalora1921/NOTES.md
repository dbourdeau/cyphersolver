# otalora1921: Consul Manuel Otálora to President Obregón, Barcelona, 29 July 1921

FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inv. 71, f. 20 (catalogue 11828). [Scan, UNM item 5852, p. 20](https://econtent.unm.edu/digital/api/collection/fapecft/id/5852/download#page=20). Linked, not copied.

Status: read (short-text floor, 29 December 2026, issue #4955: 32 cipher words, 2 holes; until then read in part).

30 of 32 cipher words are sure in both readings; one is probable (*uno*) and one needs a letter repaired (*ca[m]ino*). [Spanish](reading.md) · [English](translation.md)

## Key
Obregón had asked on 26 July when the review would first appear and what had been arranged with its director, and told the consul to use the *clave Relaciones*. The clerk's worksheet of that cable (f. 18) shows the key word BURLA over the clear text and the cipher, 141 letters. All 141 fit one rule: number the alphabet FABULIVEROSCDGHJKMNPQTWXYZ from F = 0, then add key letter and clear letter modulo 26. The answer uses the same square with the key word **LUCIR**, found by letter frequency column by column.

`decode.py` replays the worksheet, the search over periods 1 to 12 and the control; output in `RESULT.txt`.

## Second reading
The second reader is the same model as the first (Claude Opus 5.6), working from the scan and the frozen `key.tsv`; the comparison rule was hashed before the scan was opened. It was not fully blind to the method: before solving, it had seen the formulas in `decode.py` (key and clear positions added modulo 26, the reverse to decipher), but not the key word or the text. It then found LUCIR again. Its 32 groups (161 letters) are identical to the first transcription. Strict agreement: **30 of 32 words (93.75 %)**, under the 95 % line. The class was *read in part* until 29 December 2026; the README floor for texts of fewer than 40 cipher words allows 2 holes, so it is now *read*, with the floor used. The two gaps are *cada uno* (H of KLHXM is typed over another letter: probable) and *ca[m]ino* (repaired). No word differs between the two readings. Files: `verification/`.

## Limits
- There was no protocol before the first reading.
- The control was made after the reading. It is not a pre-registered test, and no part of the cable was held out.
- Both readers are the same model, so they can share errors. No person has checked the transcription. Group KLHXM has an overstruck second letter: it was first read I (*cadb uno*) and then L on an enlarged view (*cada uno*), with the reading known.
- The catalogue entry counts 35 groups; the scan shows 32, the last of six letters.
- The clear text does not name the review or its director. Letters of 1921 in a [Colegio de México file](https://repositorio.colmex.mx/downloads/nv9354614?locale=es) discuss aid through Otálora to the writer José María Vargas Vila and his *Némesis*. That is a likely identification, not a proven one.
- The key alphabet begins FABULI..., with later letters VEROS; the word or phrase behind it is not known.

## Statistical validation (22 Dec 2026, at the write-up)
`docs/_validate.py` on 161 letters with the five alphabets of LUCIR (`validation.tsv`): **underdetermined**. The reading scores -2.317; random keys average -5.950, but a key fitted to the real text reaches -2.184. The text is too short for five alphabets. The evidence stays the worksheet of f. 18.

## Transcription doubts
- `H` in KLHXM - read: H, typed over another letter; checked: image, enlarged view, decode
- `D` in *ca[m]ino* - read: D; the sense wants B; checked: image, decode

## Remaining gaps
- *uno* in *cada uno* - blocker: illegible; the letter is typed over another
- *camino* - blocker: no-key-material; the cable gives *caaino* and no draft is known

## Escalation
- [x] siblings - the square comes from the cable of 26 July (f. 18); it does not read catalogue 11831
- [x] clear-pages - the worksheet on f. 18 gives clear text, key word and cipher
- [x] known-keys - the square of f. 18 with the new key word LUCIR
- [x] print - see Prior work
- [x] key-rebuild - all 26 letters of the square are placed
- [x] retry - second reading, 161 of 161 letters the same

## Prior work
None found on 22 December 2026; sources in `profile.json`. No claim of priority. MI-8 papers of 1916 mention a "Clave Relaciones" (`research/nara_triage_e`); they were not seen.

## Not solved with this square
Calles to Arturo M. Elías, 29 January 1927 (catalogue 11831, marked "clave Relaciones TOKAXI"), does not read with it. Its letters show a period of 5.
