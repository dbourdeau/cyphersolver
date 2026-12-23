# ballesteros1908: Luis Ballesteros, Ciudad Juárez, to the 2nd Military Zone, June-July 1908 (catalogue 11489)

**State: decoded, not read (no reading_review yet).** All nineteen cipher telegrams decode to plain Spanish: 274 of 296 cipher
words sure, 20 probable, 2 unresolved (99.3% with probable words). The pre-registered held-out test **failed its absolute bar**
(0.840 < 0.85) while clearing the margin over shuffled keys by +0.403. No person has read the
texts; one compared nine doubtful figures with samples (`review_sheet.tsv`).

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/14710, on
Memórica México: [PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf)
(118 pages, SHA-256 4641a49a4f3b69031eca78687cac22ed84ced402c53601fec0f92510483eedae, downloaded 22 Dec 2026),
[record](https://memoricamexico.gob.mx/swb/memorica/Cedula?oId=Zv2Ju30BSgoot20K-LnN). A folder of the 2nd Military Zone,
Chihuahua, marked "Telegramas en clave que deben tener interés": Telégrafos Federales forms, Ciudad Juárez to the General
en Jefe de la 2ª Zona Militar, signed Luis Ballesteros. Images: Memórica serves the PDF without an account; no reuse licence
was found, so no image or crop is in this folder.

| id | PDF pages | date (no.) | content |
|---|---|---|---|
| 14710-B02 | 2-4 | 17 Jun (8) | revolutionary movement prepared in Galeana district and Juárez |
| 14710-B09 | 9-11 | 25 Jun (11) | four rebels arrested in El Paso, rifles and cartridges seized |
| 14710-B28 | 28-29 | 30 Jun (12) | customs post at Palomas attacked by about twelve rebels |
| 14710-B32 | 32-33 | 1 Jul (26) | fifty bandits round Palomas; wounded prisoner dead |
| 14710-B34 | 34-35 | 1 Jul (22) | a thousand men said to intend to attack Juárez |
| 14710-B44 | 44-45 | 3 Jul | bandits on the road to Ascensión |
| 14710-B46 | 46-47 | 3 Jul (14) | general's commission for Guillermo Espinosa (letter from Clifton) |
| 14710-B54 | 54-55 | 6 Jul (5) | Noriega's force to Casas Grandes |
| 14710-B56 | 56-57 | 6 Jul (10) | rising expected 8-10 July; sixty prisoners |
| 14710-B61 | 61-62 | 7 Jul | fifty armed horsemen bringing dynamite |
| 14710-B63 | 63 | 9 Jul | force for Casas Grandes |
| 14710-HOLD | 65-67 | 7 Jul (23) | armed men crossing the border near Palomas (**held out**) |
| 14710-B68 | 68-69 | 8 Jul (7) | fifty men to Casas Grandes to escort prisoners |
| 14710-B70 | 70-71 | 8 Jul (26) | fresh tracks at Terrero, between Boca Grande and Espía |
| 14710-B84 | 84 | 10 Jul (5) | engine ready, waiting for the rurales (**pencil decipherment of the time**) |
| 14710-B86 | 86 | 10 Jul (4) | carts ready for the Casas Grandes force (**pencil, of the time**) |
| 14710-B88 | 88 | 11 Jul (7) | thirty-three prisoners (**pencil, of the time**) |
| 14710-B89 | 89 | 11 Jul (10) | Méndez arrives with thirty-two prisoners |
| 14710-B97 | 97, 99 | 12 Jul (6?) | troops and thirty-two prisoners sent to Chihuahua |

Other cipher telegrams in the file (from Mexico City signed José M. Mier and G. Cosío, Durango, Parral, Ascensión) are not
part of this target; several are faint carbon copies. They may use the same table.

## Prior art

- Repository (main 69c4edb7, 22 Dec 2026): no target, lead, PR or issue on Ballesteros, exp. 14710 or Palomas 1908
  (`gh pr list --search`, `git grep` on targets/, catalogue.json, research/leads.json).
- Catalogue vetting of 21 Dec 2026 (entry 11489): no DECODE record; nothing in unsolved.htm or GL.htm; no literature found.
- In the file itself: pencil letters of the time over the groups of the three short telegrams of 10-11 July (p. 84, 86, 88),
  the key source; a note at the foot of p. 88 gives "treinta y tres pres.". The other sixteen telegrams have no decipherment.

## The system and the key

Each letter is one number from 1 to 65, groups separated by dots, clear words and stock phrases mixed in. Two or three
homophones per letter, in near-alphabetical blocks (`key.tsv`, frozen K1, 60 values):

b 1-3 · c 4-6 · a 7-9 · ch 10-11 · d 13-15 · e 16-18 · f 19-20 · g 21-22 · h 23-24 · i 26-28 · j 29-30 · l 31-32 · ll 33-34 ·
m 35-36 · n 38-39 · o 40-42 · p 43-44 · q 45 · r 47-48 · rr 49 · s 51-52 · t 53-54 · u 55-57 · v 58-59 · x 60 · y 61-63 · z 64-65.

Not in K1: 37 = ñ (seen once, in the held-out telegram, "pequeños", after the test); 12, 25, 46, 50 never seen (probably
ch, i, q, rr by the blocks). This is not the two-figure family system of Mier y Terán in 1879 (target `mierteran1879`), nor the
1-59 table of Servando Canales in 1878 (catalogue 11485). `key_K0_pencil.tsv`: the 33 values read from the pencil of the time;
K1 agrees with all of them.

## Test (verification/)

`PREREG-11489.md` (SHA-256 95b13921…, RFC 3161 08:16:00 GMT) fixed the held-out telegram (PDF p. 65-66; the telegram ends on
p. 67 with three groups, counted with it), the method and the bar before any transcription. Transcription frozen 08:26:12 GMT,
K1 frozen 08:27:02 GMT, single measurement at 08:27:12 GMT (`MESURE-11489.txt`; a first run at 08:27:07 crashed on a helper
path before computing anything). Lexical coverage of the held-out telegram decoded with K1: **0.840**; 200 keys with the values
of K1 shuffled among its numbers: best 0.437, mean 0.250. Criterion >= 0.85 and >= best + 0.30: **not met** (absolute bar missed
by 0.010). Decoded afterwards, the held-out telegram reads 20 of 21 cipher words sure; the shortfall comes from two stretches the
encipherer wrote twice ("notic-e-alomas", "línea divisori-" repeated across the page turn) and from 37 = ñ, unseen in training.
The manifest was not posted on #1023 before the measurement (no push allowed in this session): the RFC 3161 tokens are the
only external proof of order.

## Reading notes (every probable and unresolved word)

All transcriptions are one pass by a model. Probable words, by telegram:
- Settled by a person on a review sheet (`review_sheet.tsv`, 22 Dec 2026; nine figures, no values shown): *avisó*, *visité*,
  *listos* (B02) and *pistolas* (B09) have 51 = s, and *ataque* (B32) has 45 57 = q u. These five words are now counted sure.
  `transcription.txt` is hashed and keeps the first readings (57, 57, 61, 57?, 43? 54?), so `texts/decryption_*.txt` do too. In
  *avisó*, *visité* and *pistolas* the stroke above the figure may belong to the 5 before it. The 61 of *listos* was the only 61 in the
  transcription, so the key value 61 = y now rests on nothing and is withdrawn (`key.tsv` is hashed and left as frozen).
- B02: *movimiento* (29 = j for i).
- B09: *promueve* (38 n for 58 v?).
- B32: *cincuenta* (53 for 55), *sección* (32 for 39), both figures confirmed on the review sheet, so slips of the cipher; *herido* (43? for 40).
- B34: *conocimiento* (19 for 39, figure confirmed). B44: *bandoleros* (cipher gives "indoleros").
- B46: *Gaudencio*, *Maese* (names, not checked elsewhere), *escribió* ("eescribió"), *verbalmente* (18 doubled).
- B54: *Pavía* (decodes cleanly, place not identified), preceded by ‹74›, a group outside the table (7 4?).
- B68: *cincuenta*, *individuos* (‹72?› and 6 where "a i" are needed), *distrito* (28?).
- B70: *encuéntranse* (one illegible struck group), *gente* (27? for 21). B97: *plaza* (final a omitted).
- B88: the clear words are "Hoy salgo C." (first read as "Hay algo C", corrected on the scan, 22 Dec 2026), then "on {treinta} ‹y› tres
  presos": groups 5 3 / 4 84 uncertain; the note at the foot of the page gives "treinta y tres pres.".
- HOLD: *pequeños* (37 = ñ, new value).
Spellings of the cipher kept: *hullendo*, *dirijense*, *Ascención*.

## Context (not checked against other sources)

The telegrams follow day by day the Juárez end of the rising of June-July 1908 on the Chihuahua border: arrests in El Paso,
the attack on the customs post at Palomas, rumours of a thousand men against Juárez, troops and prisoners moved by the
Sierra Madre railway to and from Casas Grandes. "Sr. Creel" is presumably the governor of Chihuahua, Enrique C. Creel.
