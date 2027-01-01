# pienkowski1864: the "unread letter" from the papers of Adolf Pieńkowski, 1863 or 1864: two pastry recipes

Status: read in part · 57 of 69 words and word signs (82.6 %) · 51 of 55 spelled words · every letter of the alphabet used is known

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

A Russian military commission of inquiry in Warsaw kept a certified copy of a letter in unknown signs. Its heading says, in Russian: copy of an unread letter found in the papers of Adolf Pieńkowski, taken at the arrest of Władysław Bogusławski.
W. Polański printed a facsimile in 1925 among the ciphers of the January Uprising. The text is German: a recipe for shortcrust pastry and one for puff pastry. Nothing in it speaks of the uprising.
Whether it is a household note, an exercise or a cover is not known.

## Source

- Warsaw, Archiwum Główne Akt Dawnych, old "Akta tymczasowej Wojskowej Komisji Śledczej" no. 7, "Odpisy szyfrowanych kluczów ...", fol. 11. Present shelfmark not established; it is not known if the sheet survives.
- Facsimile: W. Polański, *Jak przewożono pocztę polską w dawnych czasach* (Toruń 1925), p. 85, [Silesian Digital Library, PDF page 95](https://sbc.org.pl/Content/73994/PDF/73994.pdf#page=95). No image is copied here.
- Date: not stated. Bogusławski was arrested in 1863 and again in 1864 (`research/sweep_2026-12-07_500_poland_uprising`). The folder name takes the later year.
- The sheet is the investigators' copy, so some slips may be the copyist's.

## The cipher

One sign for each letter, commas between the words (`key.tsv`). 241 letter signs, 19 different; c and z share one sign. The dots inside the signs carry no value that we can see.
Two strokes, or one, above a sign make an umlaut; a bar doubles a letter. Two more signs stand for whole words, flour and butter: their values come from the sense. Three signs for quantities are not read. ¾ and ½ are written as fractions.
In `transcription.txt` the letters A to Y are only names for the signs.

## Who read it

Krzysztof Atlasiewicz, with Claude (Opus 5.6), copied the signs from the facsimile, found the key from the ciphertext alone and read the text (issue #4983, 29 December 2026, CC BY 4.0). The lead comes from this project's sweep of 7 December 2026 (Daniel Bourdeau with AI agents), which had guessed Polish.

**Earlier readings:** none found. Polański prints the letter as unread. T. Łaszkiewicz (2024, p. 173 n. 27) gives no reading, according to our sweep. One web search in the review found nothing more. Not checked: the archive file, the philatelic literature, and Halicz's edition of the Traugutt trial (1960-61).

## Checks

`python targets/pienkowski1864/decode.py --test` (from the repository root) writes `decryption.txt`. Of 50 spelled words of three letters or more, 45 are in the German lexicon; the best of 2,000 shuffled keys gives 16, the mean is 3.5.

The review of 29 December 2026 (an AI agent, not a person):
- solved the transcription again without the key (hill climbing, German 4-grams `de-modern`): the same text, except for the letter c or z of the shared sign. Score -562; the same text with its letters shuffled gives -1,403 at best; the English model gives no sense (-1,029).
- compared every sign with the facsimile, knowing the text: no difference in the running text. In the heading "Blätter" the signs are ornamental and we count eight strokes for seven letters, so it stays a hole.

No person has checked the signs.

## Remaining gaps

- The quantity signs N1, N2 (twice) and N3 - blocker: no-key-material; each stands before "f." or before "ganze Eier", and nothing in the text gives the number.
- The word signs for flour (once) and butter (three times) - blocker: no-key-material; the sense gives them, no list does.
- "Blätter" in the heading, "also", "hier" and "hat" - blocker: illegible; unclear or overwritten on the facsimile, the only image known.

## Escalation

- [x] siblings: the alphabet on Polański p. 83 and the key on p. 89 have other signs (seen in the review); the number and prayer keys on pp. 86, 87 and 90 cannot apply (our sweep).
- [n/a] clear-pages: none known.
- [x] known-keys: the key on fol. 14, also from Pieńkowski's papers (Polański p. 89), has other signs.
- [x] print: Polański 1925 and Łaszkiewicz 2024 give no reading; Halicz 1960-61 not seen.
- [x] key-rebuild: solved again from the signs alone.
- [x] retry: signs compared with the facsimile a second time.

## Transcription doubts

- line 10, `<?>D` in "also": first sign - read: a; checked: image, decode; a short hook, not the usual a.
- line 10, "hier": the first and third signs differ only by the foot - read: h, e; checked: image, decode; the spelled word fits the sentence.
- line 11, "hat": the a - read: a; checked: image, decode; overwritten.
- line 5, "Blätter" - read: from the shapes and the sense; checked: image, decode; eight strokes.
