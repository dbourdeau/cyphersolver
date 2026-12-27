# Otilio and Enrique González, Frontera and Galveston, February 1924: three rebel radio messages (contributed)

Status: in progress. Decoded in part: 69 of 89 cipher words (77.5%) come straight from the key.

FAPECFT, Archivo Plutarco Elías Calles, El Colegio de México, [folder 0020_0810](https://repositorio.colmex.mx/concern/archival_documents/8w32r9319?locale=es) and [folder 0020_1739](https://repositorio.colmex.mx/concern/archival_documents/cf95jg201?locale=es). The government radio station at Torreón (F. L. Pineda) took down radio messages of the de la Huerta rebels and sent copies to Calles.

| text | date | from and to | place | cipher words read |
|---|---|---|---|---|
| 1 | 27 February 1924 | Otilio González, Frontera -> Enrique González, Galveston (no. 32) | MX CM_CFCE_0020_0810, PDF p. 38 | 49 of 60 (81.7%) |
| 2 | 28 February 1924 | Enrique González, Galveston -> Otilio González, Frontera | MX CM_CFCE_0020_0810, PDF p. 43 | 12 of 18 (66.7%) |
| 3 | 19 February 1924 | Galveston -> Adolfo de la Huerta, Frontera | MX CM_CFCE_0020_0810, PDF p. 18 | 8 of 11 (72.7%) |

Clear words are not counted. A word with a mended letter, a guess or an unread stretch counts as not read, so the share is lower than the sense suggests. The numbers of the texts are those of issue #3492.

## The key

Letters are swapped in 13 pairs (a-n, b-g, c-u and so on), the same for enciphering and deciphering. The table (`key.tsv`, cipher = plain): a=n b=g c=u d=r e=k f=s g=b h=w i=q j=v k=e l=z m=y n=a o=x p=t q=i r=d s=f t=p u=c v=j w=h x=o y=m z=l

## How it was found

By the contributor: solver run on message 1 alone; every letter came out in a swapped pair; the key then applied unchanged to messages 2 and 3. Message 1 agrees with the known course of events: de la Huerta left Frontera in March 1924 by way of Ciudad del Carmen (Plasencia de la Parra 1998, cited by the contributor; not opened by the maintainers).

The five keys of issue #3492 are in five folders: `gonzalez1924` (G), `hegewisch1924` (H), `ramirez1924` (own key), `pardio1924` (Y), `manjarrez1924` (M). This folder is key G.

## Files

`transcription.txt`, `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- None noted by the contributor.

## Remaining gaps

- **Message 3: *rseertonoh* and *rciertonua*, and both broken ends** (blocker: workable). A second look at p. 18 for the missing ends; no other copy known.
- **Mended words in messages 1 and 2, and the guesses *hasta* and *dólares*** (blocker: workable). The slips stand in the radio copy; the original of the sender is not in the folder.

## Escalation

- [x] known-keys: the five keys of the issue belong to different correspondents; each text is under the key that reads it.
- [x] siblings: messages 414, 415, 422, 458, 462 and 472 of folder 0020_1739 were added on request.
- [ ] siblings: Manero to de la Huerta no. 1 (0020_0810, p. 39) and de la Huerta to Álvarez del Castillo no. 477 (0020_1739, p. 24) are not transcribed. *(26 Dec 2026: no. 477 is now transcribed and read in part in [delahuerta1924no477](../delahuerta1924no477/NOTES.md).)*
- [ ] retry: a second reader at high zoom for the mended words.
- [ ] print: Taracena (1960) and Monroy Durán (1924) print other messages of the rebels in clear; seen only in snippets.

## Prior art

Our own file research/hunt_2026-12-21/digital/held.json (21 December 2026) notes these messages as read during vetting, without the key and a few words, no full text. This folder gives the full text that can be checked.

## Images checked

Text 1: The maintainers opened the page earlier (review of 24 December 2026) and the typed copy agrees. Text 2: The maintainers opened the page earlier (review of 24 December 2026) and the typed copy agrees. Text 3: The maintainers opened the page earlier (review of 24 December 2026) and the typed copy agrees.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3492. Filed by the maintainers, who set the reading out again with every mended word in [ ] and counted it. No person is recorded as having compared the text with the image.
