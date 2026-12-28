# obregon1916_cabrera: General Álvaro Obregón, War Ministry, to General José Cabrera, Toluca, August 1916: no ammunition in stock

Status: read. 9 of 11 cipher words are given by the key (81.8%).
Found by Tarruck Wheeler (issue #4760, 28 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [check](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/162, PDF pp. 169-170. The scans are linked, not copied.

| pages | from, to | date | signs | cipher words | not given by the key |
|---|---|---|---|---|---|
| [exp. 162, pp. 169-170](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_162.pdf#page=169) | Mexico City to Toluca | August 1916 (the day is hard to read, about the 27th) | 59 | 11 | 2 |



## The key

Four runs of the 26-letter alphabet, each with a shift: 01-26 from y, 27-52 from w, 53-78 from y, 79-100 (00) from w.

The key comes from another telegram in the same file: War Ministry to General Alejo G. González, no. 864, received at Toluca on 15 September 1916 (PDF p. 223, typed). Someone in the army pencilled the letters over its numbers. By the contributor, 97 of its 104 numbers fit the table. Its text: *Su mensaje cifrado ayer informándome que rebeldes siguen reconcentrándose inmediaciones de esa plaza. Estimo conveniente tome usted la ofensiva sobre ellos desde luego antes de que acaben de reconcentrarse.*

Tables of the same kind with other shifts: [ahsedena1914](../ahsedena1914/NOTES.md), [obregon1914no65](../obregon1914no65/NOTES.md). The folder [cabrera1916](../cabrera1916/NOTES.md) is another matter.

## Test

Made by the contributor, not made again: a program that tries every shift found the same four rows from the August numbers alone; on the numbers shuffled four times it never gave Spanish (234 to 243 below zero, against 106). The pencil letters n, o, h, a, y over the first five numbers of the August sheet agree with the key.

## Words that differ from the key

- R01: 35 26 39 33 50 35 16 33 63 83 gives *exictencia*, read *exi[s]tencia*
- R02: 18 48 69 85 59 74 07 44 50 59 gives *procetente*, read *proce[d]ente*

## What was checked

- The key was run over all 59 signs by script.
- All 59 numbers compared with the scan (PDF pp. 169-170): no difference; the pencil letters over the first five are there. PDF p. 223 was not read again in the review.
- Not searched: the printed literature, DECODE. No person has checked the images or the reading.

## Transcription doubts

- The 59 in *llegará* is open at the top (59 or 54).
- The day of the date.

## Remaining gaps

- none.

## Escalation

- [x] siblings: the telegram of 15 September 1916 (PDF p. 223) is in the same key and was read by the army.
- [x] clear-pages: PDF p. 223 was used for the key.
- [x] known-keys: compared by script with the key files of the repository on 28 December 2026; none is the same.
- [x] print: one web search by the contributor; printed editions were not searched.
- [x] key-rebuild: every sign that has a sure value has it.
- [x] retry: the doubtful signs were looked at again on the scan in the review.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #4760, CC BY 4.0): the telegram, the transcription, the key, the reading and the translation. Files and counts: the review (AI agent).
