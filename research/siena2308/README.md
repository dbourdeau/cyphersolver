# Siena, Concistoro 2308: the cipher file of the Sienese government (collection index)

Archivio di Stato di Siena, Archivio del Concistoro 2308, "Cifrari e lettere cifrate": fasc. 1 "Cifrari" (the filed
keys, DECODE R4746-R4789) and fasc. 2 "Lettere in cifra" (the letters, DECODE R4790-R4814, plus R1858). This folder is
the collection index, not an entry: each key has its own entry under `targets/`, following George Lasry's consolidated
report "The cipher documents of Concistoro 2308, fasc. 2" (17 Oct 2026, sent by email to Daniel Bourdeau), which asks
for one entry per key. Site index page: `docs/siena1421.html` (URL kept from the former bundle entry).

Until 18 Oct 2026 this was the entry `targets/siena1421/` (catalogue 336, "the unread pieces"). It was split into the
entries below and moved here; its profile was deleted (a survey has none). Its transcriptions moved to the entries they
belong to; the shared solvers, the transcribed filed keys, the fasc. 1 key index and the access notes stay here.

## The pieces, by key (the report's contents page, A-I)

Piece numbers are the pencil numbers on the sheets (Meister's numbering). "Lasry" = George Lasry's report of 17 Oct 2026.

| Heading (report) | No. | DECODE | Entry | Outcome |
|---|---|---|---|---|
| **A. The Neapolitan royal key of 1413** | 20, 23 | R4808, R4811 | [`targets/siena2023/`](../../targets/siena2023/NOTES.md) | key recovered ciphertext-only (Lasry with CTTS and Claude) |
| **B. A Neapolitan court cipher of 1413** | 12 | R4790 (+ R1858 p. 7) | [`targets/siena12/`](../../targets/siena12/NOTES.md) | key recovered ciphertext-only (Lasry with CTTS and Claude) |
| **C. The filed key R4755 (Lucca, 1431)** | 6?, 24 | R4795, R4812 | [`targets/siena1431/`](../../targets/siena1431/NOTES.md) | key recovered ciphertext-only (Lasry), then filed key R4755 found |
| **D. Fifteenth-century Sienese ciphers, one key each** | 4 | R4793 | [`targets/borghesi1456/`](../../targets/borghesi1456/NOTES.md) | key rebuilt from a fragment on the letter (this project) |
| | 14 | R4802 | [`targets/siena14/`](../../targets/siena14/NOTES.md) | key recovered ciphertext-only, in part (this project) |
| | 19 | R4807 | [`targets/siena19/`](../../targets/siena19/NOTES.md) | not solved (Lasry: 1440s, "names only") |
| | 21 | R4809 | [`targets/siena21/`](../../targets/siena21/NOTES.md) | not solved |
| | 25 | R4813 | [`targets/siena25/`](../../targets/siena25/NOTES.md) | key recovered ciphertext-only, 96% (this project) |
| **E. A Florentine cipher of 1478** | 11 | R4800 | [`targets/siena11/`](../../targets/siena11/NOTES.md) | key recovered ciphertext-only (Lasry with CTTS and Claude) |
| **F. The imperial chancery cipher of 1496** | 18 | R4806 | [`targets/siena18/`](../../targets/siena18/NOTES.md) | key recovered ciphertext-only (here, and independently by Lasry) |
| **G. Sixteenth-century Sienese ciphers** | 17 | R4805 | [`targets/siena17/`](../../targets/siena17/NOTES.md) | key recovered ciphertext-only, c. 85% (Lasry) |
| | 15 | R4803 | [`targets/siena15/`](../../targets/siena15/NOTES.md) | key partly recovered, 75 of 240 signs (Lasry) |
| | (unnumbered) | R4794 | [`targets/siena5/`](../../targets/siena5/NOTES.md) | key recovered ciphertext-only (Lasry) |
| **H. Pieces with an interlinear or separate plaintext** | 9 | R4798 | [`targets/siena9/`](../../targets/siena9/NOTES.md) | key from the decipherment below the lines (Lasry) |
| | 13, 16 | R4801, R4804 | [`targets/siena13/`](../../targets/siena13/NOTES.md) | key from the clear copy no. 16 (Lasry with CTTS and Claude Fable 5.1) |
| | 10 | R4799 | [`targets/siena10/`](../../targets/siena10/NOTES.md) | deciphered at the time, interlinear |
| | 7 | R4796 | [`targets/siena7/`](../../targets/siena7/NOTES.md) | key recovered ciphertext-only, 28 Dec 2026 (this project); read in part |
| | 8 | R4797 | [`targets/siena8/`](../../targets/siena8/NOTES.md) | deciphered at the time: the memorandum on the sheet is the decipherment (aligned here 18 Oct 2026; Lasry had it unsolved) |
| **I. Cleartext pieces and pieces not photographed** | 5, 3, 22-23 | R4791, R4792, R4810 | (none) | clear letters; R4810 = no. 22, drafts with numbers as code words, its clear drafts are the key |
| | 29 | R4814 | (none) | fragment of a key / word list ("Ungaria", "Giovan[ni]", "Lodyo") |
| | 1 (1421), 2, 26-28 | - | (none) | in Meister's count of 1902, not photographed; needs the Archivio di Stato di Siena |

Headings D, G and H are not keys: under them each piece has its own key (D says so; for nos. 7 and 8 of H the sign
values contradict each other). The report's general line "Pieces under one heading share a cipher key" holds for A, B, C,
E and F.

Open in the fascicle: nos. 19, 21 (no key, too short), the unread parts of nos. 7, 14, 15, 17 (see their entries), and
no. 1 of 1421 with nos. 2 and 26-28 (not photographed). Catalogue item 336 now covers only these unsolved pieces.

## 20 Oct 2026: George Lasry's keys checked on this project's transcriptions

`verify_lasry.py` (written in `targets/siena1421/` on main the same day, moved here at the merge; run from the
repository root with `no17`, `no11`, `r4794`, `r4794b`, `no20`): his key tables are images of signs cut from the
photographs, so each of his signs was matched by shape and occurrence count to the sign names of the project's own
24 Sept transcriptions (made before his work and independently of it). Our tokens are deciphered with his key,
without fitting, and aligned (edit distance) with the plaintext of his decryption; a token agrees when his key gives
it the letter it aligns with. The identifications are commented in the script. Rerun at the merge: same figures.

| piece | our transcription | tokens | agree | entry |
|---|---|---|---|---|
| no. 17 | `targets/siena17/project_attempt/no17.txt` (agent A) | 283 | **92.9%** (89.0% before three signs were re-identified by count) | [siena17](../../targets/siena17/NOTES.md) |
| no. 11 | `targets/siena11/transcripts/no11.txt` (agent B) | 378 sign units | **94.4%** (66.7% with eight signs unidentified) | [siena11](../../targets/siena11/NOTES.md) |
| R4794 (unnumbered) | `targets/siena5/project_attempt/r4794.txt` | 160 | 83.8%; **93.1%** with r and h added (his table has no H and no R column) | [siena5](../../targets/siena5/NOTES.md) |
| no. 20 | `targets/siena2023/project_attempt/no20.tok` (agent C) | 1,128 | **71.1%** one letter per sign of ours, 78.6% allowing two, by EM from the shared sign names; **control** (his no. 23 plaintext) 14.8% / 23.0% | [siena2023](../../targets/siena2023/NOTES.md) |

His readings of nos. 11, 17 and R4794 come out of our own transcriptions with his keys at 93-94%, and our no. 20
transcription carries his no. 20 reading far above the control. Not checked: nos. 12 and 13 (no transcription of
ours), no. 9 (46 tokens), no. 15 (his partial reading), no. 23 (same key as no. 20). No. 18: see
`targets/siena18/NOTES.md` (his printed passage equals our reading; keys compared sign by sign). No. 8: a second,
independent alignment with the memorandum agrees with `targets/siena8/decode.py` (`targets/siena8/NOTES.md`).

His recoveries of pieces of 160-393 signs show that the 24 Sept survey's "too short" was too pessimistic for this
fascicle; it now stands only for nos. 19 and 21, where he failed too (no. 7 gave way on 28 Dec 2026).

## Disagreements between the report and this repository

- **No. 8**: Lasry lists it as unsolved, a link with the memorandum above "possible but speculative"; this project's 24
  Sept inventory had it "read at the time". Aligned sign by sign on 18 Oct 2026: the memorandum's paragraphs 5-7 are the
  slip's decipherment (`targets/siena8/NOTES.md`). Put to him.
- **No. 12**: DECODE R1858 is marked "Decrypted" with no document attached; this project took that status on trust on
  24 Sept. Lasry's reading of 17 Oct is the first decipherment found (`targets/siena12/NOTES.md`).
- **No. 5?** (R4794): the 24 Sept inventory gave no. 5 to R4791 (a clear letter, pencil "1460?") and read the slip's
  pencil number as an erased 4 or 5; Lasry's report called the slip "No. 5?", and on 18 Oct 2026 he withdrew that:
  R4794 is unnumbered. Slug `siena5` kept.
- **Nos. 22-23**: the inventory numbered R4810 "22-23"; Lasry lists R4810 among the cleartext letters and R4811 as no. 23.

## Files here

- `decode/views.jsonl`: DECODE metadata of the busta's records. Images are git-ignored (ASSi images, not public
  domain); in the main checkout they were downloaded to `targets/siena1421/decode/img/` and should be moved to
  `research/siena2308/decode/img/`.
- `keys/R4750.txt`, `R4753.txt`, `R4754.txt`, `R4756.txt`, `R4757.txt`, `R4762.txt`, `R4764.txt`: filed keys of fasc. 1
  transcribed on 24 Sept 2026 for sign-by-sign tests.
- `homsolve.py`, `homsolve2.py`, `homsolve3.py` (null-aware), `sylsolve.py` (signs for letters or bigrams),
  `wordsolve.py` (word-divided), `prep.py`: the shared solvers (run from the repository root; they load `lang/`).
- `transcripts/no22.txt` (R4810, the drafts), `transcripts/no29.txt` (R4814, the fragment).
- `verify_lasry.py`: George Lasry's keys of nos. 17, 11, R4794 and 20 run on the project's own transcriptions (20 Oct 2026, section above).

## Access: the whole filza is on DECODE (found 24 Sept 2026)

The 23 Sept scan (`research/oldest/scan_2026-09-23/italy.md`) had only the Yale Ilardi reel 1503 (13 key frames). DECODE
holds the whole busta, photographed in the ASSi reading room (owner 32, created 2020-11-24 and 2023):

- **R4746-R4789 = fasc. 1 "Cifrari"** (cover "Concistoro 2308, Fasc. 1, Pezzi 46", divider sheets "Secolo XV" /
  "Secolo XVI"), DECODE names `Concistoro_2308_01` ... `_43`, record type key (R4787 = type 3, 10 pp.). R4761 is
  not Siena (a Kurtz 1639 record in the id gap); R4783 has no image.
- **R4790-R4814 = fasc. 2 "Lettere in cifra"** (cover "Concistoro 2308, Fasc. 2, Pezzi 25" on R4790 p. 3),
  DECODE names `Concistoro_2308_44` ... `_68`, all dated "1500-1599" (a placeholder), status N/A, no transcription
  or decryption attached.
- **R1858 "Siena keys and ciphers"** (8 pp., status "Decrypted" but no document attached): photos of key sheets
  (the 1454 Milan key, "Cifra cum frate Bernardino", the 1475 key, R4747's slips) and a second photo of no. 12.

Meister (1902, pp. 50-51) counted 29 pieces and dated no. 1 to 1421, no. 4 to 1456, no. 11 to 1478, no. 17 to 1528;
these anchors hold, so the pencil numbers are his numbering. The fascicle cover says 25 pieces.

## Key index (fasc. 1), as read from the images on 24 Sept 2026

| DECODE | heading / identification | date |
|---|---|---|
| R4746 | alphabet + Duca di Milano, Serenissimus, Niccolò Fortebraccio; "Dns Antonius ... 1433" (Meister's "Siena Beispiele 1") | 1433 |
| R4747 | three small slips (pencil 2, 3, 4/5): a 20-cell number table of words; **slip 3 = signs for whole phrases about "Tartaglia"** (the condottiere Angelo Tartaglia, executed Feb 1421), so c. 1419-21, contemporary with the lost no. 1; slip 4 "Cu Leonardo" (Senesi, Fiorentini, S. Rinaldo, Paola, Gente d'arme, Genovesi, Re d'Aragona, Papa, Denari) | c. 1420 |
| R4748 | "Cifra cum fratre Bernardino": Papa, Duca di Milano, Niccolò Piccinino, Fiorentini, Conte Francesco, Re d'Aragona, Veneziani, Bolognesi, Sanesi, Conte d'Urbino, Antipapa Felice | 1439-44 |
| R4749 | "Cifra con ... Antonio et con Francesco ...": Aluise dal Verme, Sacramoro, Niccolò and Francesco Piccinino, Obizo, Papa Felice | c. 1440-44 |
| R4750 | "a messer Leonardo e messer Antonio, ambasciatori a Milano, 1454"; Latin-word nomenclator (Rex Aragonum gallus, ambasciatore fiorentino storpsi ...) | 1454 |
| R4751 | "Cifra mandata a Lodovico di Salimbene potestà di Casole" (Senenses Stella, Casole Felix ...) | 1450s |
| R4752 | "Cifra de m. Antonio Bichi 1478 Rom." | 1478 |
| R4753 | Latin nomenclator, vowels in capital-letter groups (Imperator 62, Papa 84 ... Imperatrix 20, Rex Portugalie 66) | c. 1452 |
| R4754 | "Cifra data a ... Antonio Petrucci" (Latin code words: florenus, Culmen, Ventus ...) | 1450s |
| R4755 | "Cifra cum Christofano ..." (Papa, Fiorentini, Veneziani, Duca di Milano, Niccolò Piccinino, Conte Francesco, Lucca, Pisa, Pistoia, Siena ...): the key of nos. 6 and 24 (`targets/siena1431/`) | c. 1431-40 |
| R4756 | "Lucensibus": Papa, Cardinales, Rex Aragonum, Dux Calabrie, Dux Mediolani, Florentini, Marchio Ferrarie, Senenses, Lucenses, Comes Jacobus Piccininus, Dominus Sigismundus | 1450s |
| R4757 | "Data domino ... Venetiis" | 15th c. |
| R4758 | "Cu d(omi)no Antonio de Petrucciis" (Senesi = papa, Fiorentini = dux, S. di Piombino = Rex, Balduccio = mons); a second slip (pencil 16), "Cifra con li signori di Siena di messer Antonio", docketed "Cu(m) Leonardo", has its own alphabet (seen 28 Dec 2026) | 15th c. |
| R4759 | "cu ipso magistro ..." Papa, Duca Valentino, Re de' Romani, Re di Francia, Pandolfo | c. 1500-03 |
| R4760 | "Cifra con m. ..." 1536 | 1536 |
| R4762 | "Data a Luca di Niccolò mandato a Napoli ambasciadore" (Conte Everso, Conte Jacomo, Pitigliano, Patriarcha, Orsino ...) | c. 1455-58 |
| R4763 | long nomenclator (Lombardia 12 ... ; Alessandro Sforza, Corrado da Fogliano ...) | 1450s-60s |
| R4764 | "Cifra con m. Bernardino Buoninsegni oratore a S. M.tà" | 16th c. |
| R4765 | Spagna, Imperador, Re di Francia, Re d'Inghilterra ... | 16th c. |
| R4767 | "Cifra con m. Aglo Venturi" (nulls = the numbers 1-40) | 16th c. |
| R4768 | "Cifra di m. Mercanto ... oratore" | 16th c. |
| R4770 | Papa, Re di Francia, Re di Napoli, Maximiliano, Roano, Ligni, Valentinois, Ascanio, Montepulciano, Ponte a Valiano | c. 1499-1500 |
| R4771, R4781 | "Fano": Papa A ... Duca di Ferrara I, Giovanni Bentivoglio, Franciosi, Mons. di Trans, Roccabertino | c. 1500 |
| R4772 | "D. Mattheus Marinus doctor ... Io. de Gonzaga" | c. 1500 |
| R4773 | "Cifra con Girolamo Tosta" (all-numeric; Duca di Castro, Balìa) | 1540s |
| R4775 | Letter-key "die 4 augusti 1502" | 1502 |
| R4776 | syllabic table, "cifra con ... Donna ..." | 16th c. |
| R4778 | numeric nomenclator (Papa 33 ... Senesi 53, Re Federico 58) | c. 1500 |
| R4779 | "Cifra Giusti" (Papa 2 ... Siena 29) | c. 1500 |
| R4780 | "Capitano ... Pandolfo" (Bolognesi Sinagoga, Fiorentini Hebreus) | c. 1500 |
| R4782 | Papa, Re di Francia ... Bologna, Pisa, Giovanni Bentivoglio, Mons. di Legni, Leonardo Bellanti, Card. di Siena, Trocces, Card. di Capua | c. 1500-03 |
| R4785, R4786 | 16th-c. code books (Latin cover words), "Cifra con la Cesarea M.tà, Rep. Senese" | 16th c. |
| R4787 | titles book 1496 (not a key) | 1496 |
| R4788 | genealogy + numeric columns | ? |
| R4789 | alphabet + nulls + duplicates | ? |

Keys tested sign by sign and their results are recorded in each entry; `docs/keys.json` carries them as "tried" edges.

## Solver calibration (24 Sept 2026)

`homsolve2.py` breaks a synthetic Italian homophonic cipher of the same size (2,673 tokens, 58 signs, 3% nulls)
perfectly (-1.74/token). The real nos. 6/24 and 20/23 stayed at -2.9/token under every variant tried (Italian, Latin,
Catalan, Spanish; f-groups merged; 'p p' merged or dropped; crossed or superscripted signs as nulls; null-aware
homsolve3). George Lasry later recovered both keys (nos. 6/24: R4755; nos. 20/23: siena2023), so the failure was in the
transcriptions and the systems (nomenclator signs, look-alike signs merged or split), not in the solver's reach.

## History

- 24 Sept 2026: busta found on DECODE, inventoried, keys indexed, every letter transcribed by subagents (agents A-K),
  filed keys compared; nos. 25, 18, 14 and 4 broken here.
- 14 Oct 2026: split under the one-key rule (George Lasry); nos. 25, 18, 14, 4 to their own entries, nos. 6/24 to his
  siena1431.
- 17-18 Oct 2026: George Lasry's consolidated report; nos. 20/23, 12, 11, 17, 15, 5?, 9, 13/16, 10 to their own entries;
  nos. 7, 8, 19, 21 to their own entries (no. 8 found deciphered by the memorandum on its sheet); this folder moved from
  `targets/siena1421/` to `research/siena2308/` as the collection index.
- 20 Oct 2026: his keys checked on the project's own transcriptions of nos. 17, 11, R4794 and 20 (`verify_lasry.py`); no. 8
  aligned a second time, independently, with the same result.
