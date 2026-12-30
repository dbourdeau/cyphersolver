# chomentowski1771: Chomentowski to Teodor Wessel, Biała, 9 April 1771

Status: **read**
Key state: known (the turning grille of the Piasecki letters)

Catalogue entry 4680. Archiwum Państwowe w Łodzi, Teki Wessla, 39/592/0/1.4/144, scans 18 and 19. 387 of 407 words are exact (95.1%), accents aside; a word with a supplied or corrected letter counts as a hole. The margin over 95% is less than one word.

**Method: read after matching with a key from external sources.** The grille is impossiblebearclaw's, found for two other letters to Wessel (`targets/piasecki1771`). Andrew Beling applied it to this letter on 12 December 2026 and gave excerpts. Krzysztof Atlasiewicz transcribed both pages again and gave the continuous text on 29 December 2026 (issue #5129).

## The cipher

The clear text is cut into short groups of letters. A square mask with holes is laid on a grid of 20 by 20 and turned three times; the groups are written into the holes. Each page is one grid. The four positions are taken in the order 3, 0, 2, 1. No sign is replaced.

## Date and persons

- The heading on scan 18 is "z Biały d. 9na Apri: 1771mo Ao". The figure is a 9, so the date is 9 April, not 2 April as the entry had it.
- *Belski* is a title: the marshal of Bełz, Józef Miączyński. *Skilski* is Adam Skilski. *Demurie* is Dumouriez. These are the contributor's.

## Why the reading holds

- The grille comes from other letters. It gives running Polish on both pages, and a sentence runs over the page break (*Y tak dał sobie / Belski wyperswadować*).
- The contributor compared it with 300 random turning grilles; the true one scores best on both pages. This was not repeated in the review.
- W. Konopczyński, *Kazimierz Pułaski* (1931), p. 235 n. 6, quotes one sentence of this letter under the 9th, by the contributor: *gdzie według umowy już Pułaskiego i in. mieliśmy zastać, lecz dopiero w niedzielę w nocy stanęli*. The grille gives the same sentence. The book was not opened in the review.

## Found before

Konopczyński knew the letter in 1931 and quotes a sentence, so its content was known to him. How he read it is not known here. No print of the whole text was found by the contributor.

## Checked in the review (29 December 2026)

- An AI agent read all 800 groups on enlarged strips of scans 18 and 19 against the contributor's grids, knowing the text. Eight groups were changed. The most useful is `ak` for `a` (scan 18, row 2), for *Krakowa*. In row 8 of scan 19 the groups are `sz` and `sk`, so an *s* too many stands before *Skawiny*.
- The doubtful places stand on the scans as the contributor gives them: `wszy`, `że`, `że`, `łut`, `go raz`, `li sta co po wi`. The group read `zie` in row 6 of scan 19 is written over another one.
- The contributor's transcription was made with the context known. It is not a blind check. No person has checked the reading.

## Files

`transcription_4680.txt`, `key.tsv`, `decode.py`, `decryption_4680.txt`, `reading.md`, `translation.md`, `replay.py`. The first pass of 12 December 2026 is kept: `NOTES_first_pass.md`, `transcription_4680_first.txt`, `decryption_4680_first.txt`, `reading_excerpts.md`, `translation_excerpts.md`, `readings.tsv`, `replay_first_pass.py`, `WRITEUP.md` and `verification/`.

## Transcription doubts

- wszy (scan 18, row 3) - read: wszy; checked: image, decode, transcription; clear on the scan, no sense found
- że, że, łut (scan 18, row 1) - read: że, że, łut; checked: image, decode, transcription; clear on the scan, no sense found
- at (scan 18, row 3) - read: at; checked: image, decode, transcription; *przyiechał* needs ł; t and ł are close in this hand
- char (scan 18, row 19) - read: char; checked: image, decode, transcription; the writer's spelling *zchardziałby*
- zie (scan 19, row 6) - read: zie; checked: image, decode, transcription; written over another group
- że (scan 19, row 14, last group) - read: że; checked: image, decode, transcription; it can also be czy; the word [ie]żeli is a hole in any case

## Remaining gaps

- scan 18: "wszy" before "w Łanskoronie" - blocker: needs-physical-access; the group is clear on the scan; a slip of the writer or a word that is not recognised
- scan 18: "że że łut po kiby" after "granicę" - blocker: needs-physical-access; the groups are clear on the scan; one word is not understood
- scan 19: "zie no" (zimno) and "go raz" - blocker: needs-physical-access; the sixth row of scan 19 has an overwritten group; the paper would tell

## Escalation

- [x] siblings: the Piasecki and Morzkowski letters of the same file gave the grille.
- [x] clear-pages: no clear copy was found in the unit.
- [x] known-keys: the grille of `targets/piasecki1771`.
- [x] print: Konopczyński 1931 quotes one sentence; Pułaski 1909 has other letters (8 February and 17 April).
- [n/a] key-rebuild: the grille is complete.
- [x] retry: all groups compared with the scans on 29 December 2026.

## Credit

Grille: impossiblebearclaw (PR #1842, #2021). First transcription and excerpts: Andrew Beling, with AI agents. Second transcription, continuous reading, date and names: Krzysztof Atlasiewicz, with an AI model (issue #5129, CC BY 4.0). Catalogue entry: Daniel Bourdeau, with AI agents.
