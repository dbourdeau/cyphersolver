# Fourteenth-century chanceries in printed editions sweep (30 Dec 2026)

Lane: printed editions of 14th- and early 15th-century diplomatic papers on archive.org, searched as text for mentions of cipher (Aragon, Avignon, the Schism and
Constance, Venice, Florence, the German diets, archive journals). Asked for by Daniel Bourdeau; done with Claude. PARES was left out.
**177 of 236 listed volumes had text and were searched. Three leads, four key leads, no ciphertext seen.** Vetted 30 Dec 2026: lead 2 open; leads 1 and 3 held back.

## Route

`archive.org/stream/<id>/<id>_djvu.txt`, one lane, 3 s apart (`scripts/stream.py`). No 403 or 429. `/download/` redirects to hosts blocked here.
Words searched (`scripts/grep.py`): cifra, zifra, cyfra, xifra, chiffre, dechiffr-, Geheimschrift, cipher, cypher, cryptogra-, permutatio alphabeti, alphabetum, littera(e) secreta(e)/occulta(e),
unaufgelöst, notis arcanis; English and Irish catalogue words as well in the second batch (`scripts/g4.py`). OCR errors will have hidden some mentions. `volumes.tsv` lists every volume.

## Leads (`candidates.json`), best first

1. **The enciphered documents of John XXII (1316-1334)**, Vatican Archive, A.A. Arm. C 1163-1174 and 1191. F. Bock, "Einführung in das Registerwesen des avignonesischen Papsttums",
   Quellen und Forschungen 31 (1941), pp. 82-83 and 90-91. **It is not known whether they are already read**: Bock's own study of them ("Die Geheimschrift in der Kanzlei Johanns XXII.", Römische
   Quartalschrift 42, 1934, 279-303) could not be opened. He also says A. Mercati published drafts for such letters in the pope's own hand.
2. **Sienese envoys, Aug-Nov 1433**, Siena, Concistoro letters: at least five originals "zum Teil chiffriert" (Deutsche Reichstagsakten XI, pp. 24-27, notes): two from Rome about 4 Aug, Cione di Battista
   Orlandi from Voghera on 8 and 15 Sept and from Milan on 8 Nov. The filed Sienese key DECODE R4746 carries the date 1433 (`research/siena2308/README.md`): the first key to try.
3. **Gabriel Johannis de Leodio, prisoner at Bologna, to Gregory XII, 1413**, partly in secret writing (Finke, Acta Concilii Constanciensis IV, p. XXXVII). The letter may not survive.

### Vetting, 30 Dec 2026

- **Lead 2 (Siena 1433): open, needs scans from the archive.** Not on DECODE, not in Tomokiyo's list, no decipherment found. The August and September letters should be in Concistoro, Carteggio 1930 (Kovács cites that
  volume for June to 28 Sept 1433); November probably in 1931. Proske's *Der Romzug Kaiser Sigismunds* could not be opened (amad.org: certificate error).
- **Lead 3 (Bologna 1413): held back** until the archive confirms that the cipher text itself survives.
- **Lead 1 (John XXII): not settled.** Checked in its own session (draft PR #5300, `vetting_2026-12-30_john_xxii`): probably the old bundle Arm. C fasc. 78, mostly keys and already in print. Bock 1934 is still needed.

## Key leads (`key_leads.json`)

Bonanat Sapera's jargon code c. 1325 (printed); Pascual Cirera's cover names c. 1334 (explained in print); Rinaldo degli Albizzi's ciphers of 1413 and of 1425-26 (mentioned, not printed) and cover names of 1429 (printed).

## Evidence of cipher traffic, no text found

- Gregory XI to the count of Savoy, 13 Dec 1372 (Reg. Vat. 244N f. 135 no. 333; Reg. Vat. 268 f. 97): register entry pointing to a cipher letter (Bock p. 83).
- Gregory XI to Niccolò II d'Este, 8 July 1375 (Reg. Vat. 244J f. 9 no. 15; Reg. Vat. 271 f. 38; Theiner, Codex diplomaticus II no. 581): Este had named someone "per cifras". Este's letter not traced.

## Met again, already in the project

- Letter of 21 Dec 1415 in Acta Concilii Constanciensis IV: `targets/comuel1415`, `targets/benedict1399`. Guasti II 457: catalogue 337. The Dieci cipher of 1406.

## Left out

Every other hit was a numeral, a sum, "secret letters" as a register class (litterae secretae, John XXII to Gregory XI), a monogram, or later than 1450. Barone, "Contributo allo studio dell'arte crittografica" and
similar titles in journal bibliographies were not followed up.

## What is left

- **Bock 1934 and Mercati**: decides lead 1. roemischequartalschrift.digitheo.de was allowed on 30 Dec 2026 but dropped the connection four times; the web-fetch tool could not resolve it.
- **59 volumes without text**, marked in `volumes.tsv`: most Römische Quartalschrift volumes, Rubió i Lluch, Documents II, 13 volumes of Nuovo archivio veneto, a Boletín de la Real Academia, Cronaca della guerra di Chioggia.
- Not listed at all: the registers in PARES, and the letters of the later 14th-century Venetian Senate outside the calendars used here.
