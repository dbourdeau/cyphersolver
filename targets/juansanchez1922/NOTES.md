# juansanchez1922: Juan Sánchez to [Félix Díaz], 26 November 1922 (CEHM-Carso DCXXI.7.677.2)

Status: no write-up

This letter was first read by George Lasry on The WWI Cipher Repository in December 2026 (his file of 30 Dec 2026,
`research/ww1ciphers_lasry_2026-12-30b`, message 15945). Here it is re-read from our own transcription of the scan,
as a check. Others read it first, so by the project rule (the Perwich 1670 precedent, `targets/perwich`) there is
no page.

Outcome: read from existing decipherment.

## Sources

- CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz), `DCXXI.7.677.2`, one typed page, "26 de noviembre de 1,922",
  signed Juan Sánchez (in ink), no addressee named. The clear letter fills the page; the 11 cipher words (54 numbers)
  are his address, typed under the signature, with the clear written above each word in ink by a period hand.
  Scan: https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/677/2/DCXXI.7.677.2.0001.jpg (0002 is 404).
  Saved in `scans/` (git-ignored), fetched 30 Dec 2026 by curl.

## Key

No key in this repository matches. Checked:
- `targets/sanchez1922` (F. Sánchez, January 1922): a Gronsfeld key 313 over letters (Narváez 2015), not a number
  table; it has nothing in common with this letter.
- Every `.tsv` in `targets/` and `key*.tsv` in `research/` scored on the 15 values the ink glosses give: the best are
  `hernandez1917/key.tsv` and `huerta1920/key_TGUZ.tsv` (9 of 15), whose tables run a = 08 with k kept (l = 19,
  m = 20 ...), so they part from this one at l. Not the same key.

The key is therefore George Lasry's statement of it (his file: numbers 8 to 32 for the letters a to z without k and
w), written out in `key.tsv`. The period ink glosses give 16 of its 25 values independently (every value used here),
so the reading rests on the glosses as well as on his rule. Outcome recorded as read from existing decipherment.

## Results

| Letter | Cipher words | Read | Numbers | Agree with his | Transcription differs |
|---|---|---|---|---|---|
| DCXXI.7.677.2 | 11 (54 numbers) | 11 (100%) | 54 | 54 | 0 after re-check (1 before) |

Transcription difference: word 07, fourth number. We first keyed 12 (giving *doleres*); his file has 22. Re-read at
3x the scan has 22, as he has: verdict his (our keying slip, corrected in `transcription.txt` with a note).

## Files

- `transcription.txt`: our transcription, made before his groups were opened (one correction, noted).
- `key.tsv`: the rule written out, with the values the glosses confirm marked.
- `decode.py`: writes `decryption.txt` and `words_DCXXI.7.677.2.txt`; `--check`.
- `compare.py`: comparison with his groups; writes `comparison.tsv`.
- `reading.md`: the Spanish, our English, and a short account of the clear letter.

## Remaining gaps

None in the cipher. Not checked: who Juan Sánchez was, and whether "Mariscal" and Ignacio Muñoz are known agents -
blocker: not-attempted (outside this task).

## Escalation

- Known keys: sanchez1922 and every key table in the repository checked; none matches.
- Clear pages: the one page read; the ink glosses read and compared.
- Re-check: the one difference re-read at 3x.
