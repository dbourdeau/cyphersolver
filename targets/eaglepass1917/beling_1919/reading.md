# eaglepass1917 (N1175) — reading (Spanish), Piedras Negras / Eagle Pass to Gen. M. M. Diéguez, 14 June 1919

Marks: a plain word comes out of `../key.tsv` on `transcription.txt` letter for letter, uncorrected. `{word}` is a word
with one or more telegraphist/encipherer slips read from the sense: a hole under the README read bar. Word division,
accents, and punctuation are ours; the cipher has none. Clear framing text from p. 88 is shown in italics outside the
replay markers.

## Reading

*Cónsul Presidio encárgame dígale:*

Ángeles {que} se {encuentra} a inmediaciones {de} Juárez intenta {regresar} {al} sur para atacar {Chihuahua} {esperando} informaciones {de} {simpatizadores}

*fue[rzas] existen[tes] en la plaza. Clave treinta y uno. El Cónsul de México, G. Mueguine. Nota: Procedente Eagle Pass.*

## Reading with the emended letters marked

The cipher passage only, with each difference from `../key.tsv` marked in `[ ]` (deleted extra cipher letters sit beside
the adjacent bracket, matching the convention of `../reading.md`). This is the span `../replay.py` compares with the
mechanical key output.

<!-- replay -->
Ángeles q[u]e se e[n]cuen[t]ra a inmediaciones d[e] Juárez intenta [r]eg[r]esar [a]l sur para atacar [Chihuahua] esperan[d]o informaciones d[e] simp[a]tizad[o]res
<!-- /replay -->

## Holes: the nine cipher words with telegraph or enciphering slips (1-based letter positions in `transcription.txt`)

| Positions | Word | Key gives | Cipher typed | Expected cipher | Notes |
|---|---|---|---|---|---|
| 8-10 | que | qqe | DDP | DBP | `D` (-..) for `B` (-...); one-dot Morse slip |
| 13-21 | encuentra | ezvcuenra | PIOSBPWYX | PWSBPWTYX | `IO` for `W` (`n`), omitted `T` (`t`) |
| 36-38 | de | dce | QSP | QP | Extra `S` (`c`) inserted after `Q` (`d`) |
| 52-59 | regresar | iegiesar | ZPLZPCXY | YPLYPCXY | Both `Y` (`r`) received as `Z` (`i`); American Morse `Y` (`.. ..`) vs `Z` (`... .`) |
| 60 | al | l | G | XG | Omitted `X` (`a`) |
| 73-86 | Chihuahua | chihuahahuahua | SKZKBXKXKBXKBX | SKZKBXKBX | Telegraphist repeated `hihua / hahua / hua` (`kzkbx kxkbx kbx`); confirms `K = h` five times |
| 87-95 | esperando | esperanlo | PCEPYXWGV | PCEPYXWQV | `G` (`l`) for `Q` (`d`) |
| 109-112 | de | dcke | QSHP | QP | Extra `SH` (`ck`) inside `QP` (group crossed out and retyped `qshpczf` above the line on p. 88) |
| 113-129 | simpatizadores | simpystizadcores | CZFERCTZIXQSVYPC | CZFEXTZIXQVYPC | `RC` for `X` (`a`), plus extra `S` (`c`) after `Q` (`d`) |

## Newly confirmed predictions of the `TIRANO` fold

Three cipher letters that never occurred in the 17 April 1917 telegram (`occurrences: 0` in `../key.tsv`) appear in clear
Spanish words here and match the 2026 `TIRANO` fold predictions unchanged:

- **`I = z`** — twice: in `Juárez` (`JB XYPI`, pos. 42) and `simpatizadores` (`ERCTZI`, pos. 122).
- **`J = j`** — once: in `Juárez` (`QSPJB`, pos. 39).
- **`K = h`** — five times: in `Chihuahua` (`KZKBX KXKBX KBXPC`, pos. 74, 76, 79, 81, 84).

Cipher `H` (`k` by the fold) appears once only inside the corrupted group `QSHPCZF` (pos. 111) and remains unconfirmed.

## Count (19 cipher words, 129 cipher letters)

- With the typed `y` correction stamped over pencil `i` in `xsx[y/i]s` on p. 88: **10 of 19 cipher words exact (52.6%)**,
  9 holes (all transparent telegraph/enciphering slips); 62 of 129 letters in exact words; 110 of 129 letters exact under
  alignment.
- Reading the underlying pencil `i` (`xsxis`, matching Col. Allende's typed relay on pp. 86-87) turns `atacar` into a
  hole (`ataca[r]`): **9 of 19 cipher words exact (47.4%)**, 10 holes.
- Every word is identified and the sentence runs continuously into the clear continuation on the sheet; under the 95%
  word bar this witness is `decoded, not read` (52.6%), and `read in part` across the two witnesses in the folder.
