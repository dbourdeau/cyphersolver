# De la Huerta to General Benito Ramírez, Tuxpan, 22 February 1924: radio message no. 133, "G 102" (contributed)

Status: read in part: 16 of 19 cipher words (84.2%) come straight from the key.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

FAPECFT, Archivo Plutarco Elías Calles, El Colegio de México, [folder 0020_0810](https://repositorio.colmex.mx/concern/archival_documents/8w32r9319?locale=es) and [folder 0020_1739](https://repositorio.colmex.mx/concern/archival_documents/cf95jg201?locale=es). The government radio station at Torreón (F. L. Pineda) took down radio messages of the de la Huerta rebels and sent copies to Calles.

| text | date | from and to | place | cipher words read |
|---|---|---|---|---|
| 8 | 22 February 1924 | Adolfo de la Huerta, Frontera -> General Benito Ramírez, Tuxpan (no. 133) | MX CM_CFCE_0020_0810, PDF p. 27 | 16 of 19 (84.2%) |

Clear words are not counted. A word with a mended letter, a guess or an unread stretch counts as not read, so the share is lower than the sense suggests. The numbers of the texts are those of issue #3492.

## The key

Simple one-way substitution; 17 of the letters are fixed, u and o occur once each and stay open. The indicator "G 102" is the number of cipher letters. The table (`key.tsv`, cipher = plain): b=r c=s d=t e=u f=v g=b h=e j=g l=i p=a r=c s=d t=y v=l w=m x=n y=o

## How it was found

By the contributor: solved on its own from the message. The whole message is connected Spanish; only two names are open.

The five keys of issue #3492 are in five folders: `gonzalez1924` (G), `hegewisch1924` (H), `ramirez1924` (own key), `pardio1924` (Y), `manjarrez1924` (M). This folder is key own key of no. 133.

## Files

`transcription.txt`, `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- `x s` (8, end of the first typed line) - read: x s, marked < > and left out; checked: image, decode; it repeats the start of the next group

## Remaining gaps

- **The names *e?gad* and *Gar?a*** (blocker: too-short). Cipher u and o occur once each in the message and stand in these names. Garza is a likely guess for the second.

## Escalation

- [x] known-keys: the five keys of the issue belong to different correspondents; each text is under the key that reads it.
- [x] siblings: messages 414, 415, 422, 458, 462 and 472 of folder 0020_1739 were added on request.
- [x] siblings: no other message of the issue is in this key. Manero to de la Huerta no. 1 (0020_0810, p. 39, key M) and de la Huerta to Álvarez del Castillo no. 477 (0020_1739, p. 24, another substitution) are not transcribed. *(26 Dec 2026: no. 477 is now transcribed and read in part in [delahuerta1924no477](../delahuerta1924no477/NOTES.md).)*
- [x] clear-pages: no decipherment was found with the text.
- [x] print: Taracena (1960) and Monroy Durán (1924) print other messages of the rebels in clear; seen only in snippets.
- [x] key-rebuild: 17 letters are fixed; u and o occur once each, in two names, and nothing else in the message can fix them.
- [x] retry: key applied again by script (`decode.py --check`) and the typed copy compared with the page in the review of issue #3492; *mensajes* stays a hole (the key gives *mensayes*).

## Prior art

Our own file research/hunt_2026-12-21/digital/held.json (21 December 2026) notes these messages as read during vetting, with the key and a few words, no full text. This folder gives the full text that can be checked.

## Images checked

Text 8: The maintainers opened the page earlier (review of 24 December 2026) and the typed copy agrees.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3492. Filed by the maintainers, who set the reading out again with every mended word in [ ] and counted it. No person is recorded as having compared the text with the image.
