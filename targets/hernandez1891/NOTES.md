# Bernardo Reyes to Major Alejandro F. Hernández, 4 December 1891

Status: read. The 13 numbers are a name, *Silvestre Ruiz* (2 of 2 cipher words).
Key state: letter table; f, j, k, ñ, q, x and y have no number.

CEHM-Carso, Fondo DLI, [DLI-1.7.4072](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/7/4072/DLI-1.7.4072.0001.jpg), Reyes's copybook, page 353, Monterrey to Sabinas Hidalgo by way of Villaldama, catalogue 10753.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md) · [decode.py](decode.py) · [check of the key](check_telegram.tsv)

## What it says

Silvestre Ruiz is on his way to Monterrey and will arrive the next day. Two faint lines in clear stand before the cipher; the archive's card says that they are about a false report of bandits.

## Key and evidence

The key comes from Hernández's own telegram to Reyes, Saltillo, 8 August 1893 ([DLI.18.3579.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/18/3579/1/DLI.18.3579.1.0001.jpg)), and its translation of the time ([DLI.18.3579.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/18/3579/2/DLI.18.3579.2.0001.jpg)). A letter is a tens figure of its row and a last figure:

| Tens | 3 | 7 | 5 | 9 | 2 | 4 | 1 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| 1, 7, 9 | a | b | c | d | e |  | g | h | i |
| 2, 5, 6 |  | l |  | m |  | o | p |  | r |
| 3, 4, 8 | s | t | u | v |  |  | z |  | n |

The review copied the telegram from the scan: all 57 numbers agree with the translation (the n of *conmigo* was left out by the writer). Three numbers of the letter are not in the telegram: 37 (t) and 39 (v) follow from their row; 31 (z) follows from the order of the row and from the name in clear.

The name is in clear in the same copybook. On 3 December Reyes orders Major Mancilla to pick up Silvestre Ruiz at Parás and send him to Monterrey at once ([DLI-1.7.4081](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/7/4081/DLI-1.7.4081.0001.jpg)); on 31 December he writes to Hernández about Silvestre Ruiz and his force ([DLI-1.7.4602](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/7/4602/DLI-1.7.4602.0001.jpg)). Both were read on the scan in the review. A third letter, DLI-1.7.4262 of 19 December, was not opened.

The contributor's chance test (100,000 shuffles and 100,000 random keys, none as good) was not repeated.

## Prior work

None found. The key of [reyes1890](../reyes1890/NOTES.md) had been tried on this letter without a result; it is another key.

## Transcription doubts

- 85 (u) - read: 85; checked: image, decode; a stroke of the line above runs into the 5, and one of the contributor's copies had 83. The review reads 85. The name in clear settles the word.
- 27 (l) - read: 27; checked: image, decode; it is faint; the review reads 27, as the contributor does.

## Remaining gaps

- none in the cipher. The two clear lines before it are not copied in full.

## Escalation

- [x] siblings: DLI.18.3579.1, the telegram with the key
- [x] clear-pages: its translation; letters 4081 and 4602 in clear
- [x] known-keys: reyes1890 tried before, not the key
- [x] print: none found
- [x] key-rebuild: the letter table
- [n/a] retry: nothing left open

## Provenance and licence

Tarruck Wheeler with Claude, issue #4295, CC BY 4.0. Check on the scans and `decode.py`: the maintainers' AI agent. No person has checked the figures. The scans belong to CEHM-Carso and are linked, not copied.
