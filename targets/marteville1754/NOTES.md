# marteville1754: Louis de Marteville, Stockholm, to Elbert de Hochepied, Constantinople, 8 October 1754

Status: **read** (64 of 64 cipher words, strict count)
Key state: known, the original code volume

Nationaal Archief, The Hague, 1.02.20 (Legatie Turkije), inv. 227, [scan 0066](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/227/file/NL-HaNA_1.02.20_227_0066) right to [scan 0067](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/227/file/NL-HaNA_1.02.20_227_0067) right. The letter is in French and ends in 119 numbers: one line at the foot of the left page of scan 0067 and ten on the right page. The coded part is Dutch. Not in our catalogue. Entry 2535 lists two other letters of Marteville partly in cipher (1752, Huis Rosendael), not tried here.

Method: read after matching with key from external sources.

## The key

The code volume of the embassy, inv. 164, scans 0009-0039, in a cover marked "Cyffer met Swart".

- Letters: 24 tables, numbered 13 14 15 16 17, 42 43 44 45 46, 72 73 74 75, 99 100 101 102 103, 128 129 130 131 132. A table number in the text says which table holds from there on. Each next table moves the alphabet one letter. key.tsv has table 13; decode.py makes the others.
- Words: numbers in alphabetical order, in four runs. b = bar over the number; 1' and 2' = tick over the first or second figure. key.tsv has the 43 entries that the letter uses.

## Checked in the review (30 December 2026)

- The ten lines of the right page against the [scan](https://service.archief.nl/iip/iipsrv?IIIF=eb/d1/0a/85/df/80/40/3b/89/b9/a6/c0/4e/51/b6/b1/bd2cd0bf-edc4-4e75-9c23-e22274d0c532.jp2/2330,240,2120,1300/1500,/0/default.jpg): every number agrees. The second number of line 8 is corrected by the writer; b860 is right by its shape.
- Letter table 13 against the [scan](https://service.archief.nl/iip/iipsrv?IIIF=09/e7/d2/e6/43/16/41/67/81/aa/e1/cf/dd/e4/38/2f/8b5a2f42-9a77-4488-99e3-976b29920125.jp2/0,0,3820,1360/1500,/0/default.jpg): agrees.
- Our own script gives the posted text. `docs/_replay.py`: reproduces.
- One web search: no print of the letter found.
- Not checked: the last line of the left page; the entries of the word book (scans 0022-0039); the control letter of 1753; the French part. No person has checked the reading.

## Transcription doubts

- 0067R.8, second number, a corrected figure - read: b860 (om het); checked: image, decode

## Remaining gaps

None.

## Escalation

- [x] siblings: seven other letters of 1753 and 1754 in the volume have their decipherment beside them, by the contributor's record.
- [x] clear-pages: the French part does not repeat the coded part.
- [x] known-keys: the original code volume.
- [x] print: no print found by the contributor's two searches and one in the review.
- [x] key-rebuild: not needed.
- [x] retry: not needed.

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: the find, the match with the code volume, transcription, reading and translation (issue #5524, text CC BY 4.0). Strict count and comparison with the scans: the review (AI agent).
