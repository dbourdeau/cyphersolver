# Messages in the "clave Manero" to Froylán Manjarrez, Havana, March 1924: two texts (contributed)

Status: in progress. Decoded in part: 34 of 46 cipher words (73.9%) come straight from the key.

FAPECFT, Archivo Plutarco Elías Calles, El Colegio de México, [folder 0020_0810](https://repositorio.colmex.mx/concern/archival_documents/8w32r9319?locale=es) and [folder 0020_1739](https://repositorio.colmex.mx/concern/archival_documents/cf95jg201?locale=es). The government radio station at Torreón (F. L. Pineda) took down radio messages of the de la Huerta rebels and sent copies to Calles.

| text | date | from and to | place | cipher words read |
|---|---|---|---|---|
| 12b | 6 March 1924 | Adolfo de la Huerta, Frontera -> Froylán Manjarrez, Havana (no. 422, second part) | MX CM_CFCE_0020_1739, PDF p. 23 | 28 of 35 (80.0%) |
| 15 | 7 March 1924 | Adolfo de la Huerta, Frontera -> Froylán Manjarrez (no. 472) | MX CM_CFCE_0020_1739, PDF p. 23 | 6 of 11 (54.5%) |

Clear words are not counted. A word with a mended letter, a guess or an unread stretch counts as not read, so the share is lower than the sense suggests. The numbers of the texts are those of issue #3492.

## The key

Simple one-way substitution, called "clave Manero" on the pages; cipher b and k are not fixed, h, m and n do not occur. The table (`key.tsv`, cipher = plain): a=f c=q d=l e=t f=o g=s i=r j=y l=v o=h p=g q=a r=d s=u t=m u=i v=e w=b x=p y=n z=c

## How it was found

By the contributor: the key noted in our own file held.json, with four letters corrected by the contributor (a = f, c = q, j = y, w = b). Both messages give connected Spanish; the clear words Austin, Toledo, acción and the clear end of no. 472 fit.

The five keys of issue #3492 are in five folders: `gonzalez1924` (G), `hegewisch1924` (H), `ramirez1924` (own key), `pardio1924` (Y), `manjarrez1924` (M). This folder is key M ("clave Manero"). Message no. 422 changes key in the middle: its first part is text 12a in hegewisch1924 and its second part text 12b in manjarrez1924.

## Files

`transcription.txt`, `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- None noted by the contributor.

## Remaining gaps

- **Cipher b and k, once each: *[?]oque* and *s[?]etina*** (blocker: workable). Manero to de la Huerta no. 1 of 26 February 1924 (MX CM_CFCE_0020_0810, p. 39) is noted in held.json as being in the same key; it is not transcribed here.
- **Mended words, and the guess *implementos*** (blocker: workable). The slips stand in the radio copy.

## Escalation

- [x] known-keys: the five keys of the issue belong to different correspondents; each text is under the key that reads it.
- [x] siblings: messages 414, 415, 422, 458, 462 and 472 of folder 0020_1739 were added on request.
- [ ] siblings: Manero to de la Huerta no. 1 (0020_0810, p. 39) and de la Huerta to Álvarez del Castillo no. 477 (0020_1739, p. 24) are not transcribed. *(26 Dec 2026: no. 477 is now transcribed and read in part in [delahuerta1924no477](../delahuerta1924no477/NOTES.md).)*
- [ ] retry: a second reader at high zoom for the mended words.
- [ ] print: Taracena (1960) and Monroy Durán (1924) print other messages of the rebels in clear; seen only in snippets.

## Prior art

Our own file research/hunt_2026-12-21/digital/held.json (21 December 2026) notes these messages as read during vetting, with the key and a few words, no full text. This folder gives the full text that can be checked.

## Images checked

Text 12b: The maintainers opened the page on 24 December 2026; the groups agree as far as they can be followed at the size used. Text 15: The maintainers opened the page on 24 December 2026; the groups agree as far as they can be followed at the size used.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3492. Filed by the maintainers, who set the reading out again with every mended word in [ ] and counted it. No person is recorded as having compared the text with the image.
