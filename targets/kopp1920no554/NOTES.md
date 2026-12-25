# Viktor Kopp to Georgy Chicherin, SALAMBO dispatch 554, 23 November 1920

Status: read in part. 70 of 150 words as received (0.467); the rest needs a second reception of the wire.

**Read in part.** Key, transcription, reading and translation are by [Harumi-Matsuba](https://github.com/Harumi-Matsuba/kopp1920no554-public) (issue #2888). This folder puts that work into the form of the other Kopp targets, and adds a blind second transcription and a search for a second copy. Kopp reports that Piłsudski has given up his designs in principle but cannot open his programme at home or abroad; that a final peace will weaken him; that the fate of Upper Silesia will be decided by mid-February; and that the Allied decision to settle the German payments only after the plebiscite sharpens the Silesian question. Without the 5 stops the count is 65 of 145 words (44.8%); 78 are restored and 2 are unread. [Russian](reading-ru.md) · [English](translation.md) · [Word ledger](evidence/reading.tsv)

## Witness and transcription

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 1, PDF pp. 20-21. [Scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=20). The form records receipt on 25 November 1920, Nauen to Moscow. The service line reads *nr, 203 w. 222 24. 11.*, the formal line *funkspruch nummer 554 vom 23. november 1920*, then boxed *salambo* and *szest czetyrie dieviat dieviat dieviat* (64999), which closes the wire again.

`ciphertext.txt` has 195 groups, 974 letters, transcribed by Claude and checked by Harumi-Matsuba against independent Codex readings (96.7-98.3% the same letters). `evidence/transcription_corrections.tsv` lists the 11 groups corrected later. For four of them the plaintext chose between two letters typed over each other (groups 25, 34, 93, 148). No person has checked the transcription.

## Key and replay

Ciphertext-only. Harumi-Matsuba annealed widths 15-36 with `fit.cpp` and `model.py` of `kopp1920no551`; only width 21 scored above zero (0.842, best other width -0.14). The indicator gives 999 cells, so 25 letters are lost; an exhaustive search puts all five groups after group 112. On that placement none of 1,000 shuffled orders reaches the recovered one (1003.06 against at most -426.46). We did not run the annealing or this control again.

`key.json` has the order (`wire_block_for_each_plain_column_zero_based`), the 999 cells (47 full rows and 12 letters) and the place of the loss. Run `python3 targets/kopp1920no554/replay.py`: it rebuilds the wire, inverts the order, checks `decryption.txt` and the ledger, enciphers again and prints the count. The ledger form and the replay interface follow Andrew Beling's `kopp1920no627`.

## Reading

`evidence/reading.tsv` holds every word: L as received, R restored, U unread, S a transmitted stop, M the separator X. `evidence/restorations.tsv` lists the 113 changed letters: 31 supplied (25 of them in the lost groups), 54 near confusions in Morse or type, 28 others. A changed letter makes the whole word a hole in the count. Two spans are unread: one letter before *Верхней*, and six before *неблагоприятно*, which leaves the direction of the last negation open.

## Second transcription, 22 December 2026

One Claude Opus run read the two pages from enlarged strips, without the key, the reading or `ciphertext.txt` (`second_transcription/reader.txt`; run `compare.py`). 940 letters are the same, 7 differ, 14 are overtyped letters where the run offers ours as one of two, and 13 cannot be compared.

Five letters that the reading had to change are on the sheet after all, typed over or under the letter in `ciphertext.txt` (`second_transcription/settled.tsv`, each looked at again enlarged). With them *номера*, *остатки* and *Англией* need no restoration: 68 of 145 words (46.9%). The files and the profile keep 65, because the plaintext helped to pick these five for a second look.

## Search for a second copy

No second copy of 554, and no 553, was found in I.301.8.660. Harumi-Matsuba went through parts 1, 6 and 7 page by page and 86 of the 140 pages of part 5. We looked at the page headings of parts 2, 3 and 4 (140 pages each), part 8 (115 pages) and pp. 1-72 of part 5 on contact sheets, with some faint pages enlarged. Nearly all is number traffic of 1921 and 1922. The few letter wires there (part 2 pp. 22, 34-35 and 89, part 4 p. 33) have other dates. The other volumes of the I.301.8 series were not searched.

## Transcription doubts

- g or s (group 34, letter 4; СТОРОНЫ) - read: s; checked: image, decode; the two are typed over each other, the plaintext chose s, the blind run gives g.
- t or c (group 93, letter 5; КОНТРИБУЦИИ) - read: c; checked: image, decode; heavy overtyping, the plaintext chose c, the blind run gives t with a doubt.
- o or v (group 25, letter 4; ВЕРХНЕЙ) - read: v; checked: image, decode; typed over each other, the blind run gives both.
- The five letters of `second_transcription/settled.tsv` - read: as in `ciphertext.txt`, unchanged; checked: image, decode, transcription; a person should confirm them before the ledger changes.

## Remaining gaps

- Restored letters: 113 (`evidence/restorations.tsv`). Five are on the sheet as overtyping; most of the others are reception errors that the scan cannot repair - blocker: needs-physical-access (a second reception of the wire, a British decrypt, or the outgoing copy in the Soviet foreign ministry archive).
- The five lost groups after group 112 - blocker: needs-physical-access. Their place is fitted, their 25 letters come from context.
- The six letters before *неблагоприятно* and the letter before *Верхней* - blocker: needs-physical-access. The letters are clear enough on the sheet but make no word.
- Dispatch 553, which this wire continues - blocker: needs-physical-access. It is not in the parts searched above.

## Escalation

- [x] siblings: four other orders of width 21 are in the repository's JSON keys (`bronski1920no179`, `chicherin1920no278`, `chicherin1920no7276`, `rossia1920`); none is this one.
- [x] clear-pages: header and service text checked on the scan; no clear body.
- [x] known-keys: see siblings.
- [ ] print: the text layer of *Dokumenty vneshnei politiki SSSR* III was searched for Kopp, Piłsudski, *бургфрид* and *плебисцит* (22 Dec 2026) and has no text of this dispatch; *Sovetsko-germanskie otnosheniia* II and *Moskva - Berlin* I were not searched.
- [x] key-rebuild: `replay.py` reproduces every cell.
- [x] retry: blind second transcription of the whole wire, 22 December 2026.

## Credit

Harumi-Matsuba, with AI (Claude Opus 5 and 5.5; OpenAI Codex as independent reader): transcription, key, reading, translation and prior-work check, 20 December 2026; data and texts used here under CC BY 4.0, changed in form only. Andrew Beling (ajbeling), with AI agents: the annealer and language model, the ledger and replay form. Daniel Bourdeau and Cyphersolver: catalogue 11175 and the replay check in issue #2888. Craig Vander Galien and collaborators first read other SALAMBO wires; tttzqw's Stomoniakov work supplied the transliteration model. The clerks of Polish Division II made the intercept. Brice Dudout, with Claude agents (Claude Opus 5.6): this folder, the second transcription and the search of parts 2, 3, 4, 5 and 8 for a second copy.

The LICENSE of the source repository names NARA as the holder; the wire is in Warsaw, as above.
