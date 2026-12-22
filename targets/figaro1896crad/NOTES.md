# CRAD in Le Figaro, 10 September 1896

Status: no write-up (read from existing decipherment; Mikael Hammarlind's reading, credited in Müller's index, reached Müller a day before Anxo's independent ciphertext-only solution; 167 of 167 letters checked)

[Catalogue 6051](https://cyphersolver.com/solve/6051.html) · [Le Figaro at Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18960910) · [Didier Müller's crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1896/18960910-CRAD.jpg) · [Daniel Navarro Leiva's transcription](https://github.com/Dani-Navarr0/Ciphers/blob/5b0481799d3f5b2713c0e5c915e9ca9d22126dad/Le%20Figaro%20Unsolved/Jeudi%2010.9.1896%20-%2018960910-CRAD.md) · [Issue #2037](https://github.com/dbourdeau/cyphersolver/issues/2037)

## Reading

Figaro m'apprend le grave événement. Si êtes à Paris, vous supplie me le dire et j'irai de suite. Comprendrez combien je désire v[ou]s parler. Je vous aime de toutes les forces de mon âme, de mon cœur et de mon esprit.

I learn of the grave event through Figaro. If you are in Paris, I beg you to tell me and I will come at once. You will understand how much I want to speak to you. I love you with all the strength of my soul, my heart and my mind.

[Transcription](notices/6051/transcription.txt) · [Key](key.tsv) · [Literal output by group](notices/6051/decryption.tsv) · [French](notices/6051/reading.txt) · [English](notices/6051/english.txt)

The notice is a letter of love to someone in Paris, written after news of a grave event. The event, the writer, the reader and the meaning of the heading CRAD are not known. All 167 body letters read. The one editorial step is VS = v[ou]s; the reading file writes it [vou]s so that the replay's alignment marks the expansion (the letters are the same).

## Key

A cycle of 37 Caesar shifts, A = 0, plain = cipher + shift modulo 26, advancing over body letters only (the heading CRAD., the printed numbers and the final stop are outside it). No nulls.

`5 2 3 7 2 4 8 12 2 4 2 8 5 2 6 5 2 4 2 4 5 1 2 2 1 5 3 8 7 2 4 5 6 3 4 5 9` (letters FCDHCEIMCECIFCGFCECEFBCCBFDIHCEFGDEFJ; [key.tsv](key.tsv)).

Each of the 37 positions is used four or five times in 167 letters, so the sense of the French over-determines the key.

The printed numbers are the position in the cycle at which each group starts. Each number after the first equals the one before it plus the previous group's length, modulo 37, in 10 of 11 cases (checked by `replay.py`). The last is printed 17; the rule gives 16. Continuous indexing, the rule the other ten follow, reads the last group (kper) as the end of ESPRIT. Following the printed 17 would turn it into MTGV. This is an open point (below). The reading does not depend on it.

## How the key was found

By Anxo (@jgs), 12 Dec 2026, with OpenAI Codex (GPT-6): the 12 printed numbers give group length plus number minus the next number = 0 0 0 37 0 37 0 37 0 0 36, hence a period of 37. A French frequency search that followed the printed numbers suggested the opening, and reconstructing it through "Si êtes à" fixed all 37 shifts. The contributor then ran a retrospective ciphertext-only search with continuous indexing (the period from the markers, the markers then ignored, no plaintext, opening or key) and a positive control on another French text (seed 6051); the work log and a self-contained script were posted in the issue on 13 Dec.

Reproduced in the maintainer review on 13 Dec: the posted routine, unchanged but for the language model (the repository's fr-gutenberg corpus in place of the contributor's five Gutenberg books), recovers all 37 shifts and the same 167 letters from seeds 1909 and 1 (22 and 20 of 96 starts finishing on the key). The script is [rerun_local.py](rerun_local.py): `python -X utf8 targets/figaro1896crad/rerun_local.py lang/corpora/fr-gutenberg.txt [seed]`. The first reconstruction (step 2 of the log, the frequency search along the printed numbers) has no log; the method category rests on the retrospective run, which uses the markers for the period only.

## Published before?

Yes, a day earlier than the contributor's. Didier Müller's index credits this notice to Mikael Hammarlind (mh), whose reading is the same as this one, and lists Anxo (jgs) separately. The contributor reports that Müller received Hammarlind's solution a day before the contributor's, and asks that the earlier credit be kept. On 22 Dec 2026 the index was queried by date: the row for 10 Sept 1896 prints the same French text, credited to mh, with no key and no date. The day's difference rests on the contributor's report of what Müller said. The index still listed the notice as not deciphered on 8 Dec 2026 (the catalogue vetting). Hammarlind's key was not seen. Whether Müller's Hammarlind is the GitHub contributor of the registry entry `hammarlind` is not checked. The reading was reproduced from the crop before the index was read; it is an independent re-solution, not a first break. Daniel Navarro Leiva listed the notice as unsolved until 21 Dec 2026, then as [decrypted by others](https://github.com/Dani-Navarr0/Ciphers/blob/e66b9ca7591839b3f04c0b76ce95624f79ad9e95/Solved/Le%20Figaro/1878-1896%20decrypted%20by%20others/Jeudi%2010.9.1896%20-%2018960910-CRAD.md), with mh's reading and the same 37 shifts worked out from it. Reinhard's repository (last commit 29 Nov 2026) has the image and records a serious attack without a reading. The HCPortal AI register (local copy, 2,184 records) has no Figaro record.

The method is therefore classed as read from existing decipherment, as for other notices read first by someone else. The recovery of the key from the ciphertext, described above, stands as the contributor's independent work.

## Transcription doubts

- none: the contributor's transcription (six lines, 12 groups, 12 numbers) matched Müller's crop letter for letter in the maintainer review of 13 Dec 2026 (the crop was opened there) and again on 22 Dec 2026 (AI agent), and the decode gives continuous French, so no sign is in doubt. checked: image, decode.

## Remaining gaps

- The last printed number reads 17; the cycle gives 16. No letter is unread. Blocker: needs-physical-access (another exemplar of the issue). Müller's crop is cut from the Gallica scan, so the scan shows the same print; whether the compositor erred or the rule breaks at the end cannot be told from it.

## Escalation

- [x] siblings. No other notice headed CRAD is among the file names of Müller's crops. Daniel Navarro Leiva found on 21 Dec 2026 that the same 37 shifts read two notices headed NE: [6 July 1894](https://github.com/Dani-Navarr0/Ciphers/blob/e66b9ca7591839b3f04c0b76ce95624f79ad9e95/Solved/Le%20Figaro/1894-1895%20NE%20family/Vendredi%206.7.1894%20-%2018940706-NE.md) (catalogue 6115, *Un homme en chapeau de paille a couru derrière votre voiture*) and [3 August 1895](https://github.com/Dani-Navarr0/Ciphers/blob/e66b9ca7591839b3f04c0b76ce95624f79ad9e95/Solved/Le%20Figaro/1894-1895%20NE%20family/Samedi%203.8.1895%20-%2018950803-NE.md) (catalogue 6179, *Les deux hommes étaient là quand êtes partie*). `key.tsv` applied here to Navarro Leiva's transcriptions gives the same letters, 50 and 37. The two crops were not opened here.
- [x] known-keys and print. Müller's index and the repositories of Reinhard and Navarro Leiva were checked for a key and a reading (above).
- [n/a] clear-pages, key rebuild. The whole text reads.

## Reproduction

From the repository root run

~~~
python3 targets/figaro1896crad/replay.py
python3 docs/_replay.py figaro1896crad --check
python3 docs/_check_reading.py figaro1896crad
~~~

Double brackets in the transcription mark cipher groups. Group 5 on line 2 and line 3 (iqoshk-, jczkajayhpc) is one printed group of 17 letters broken across lines at a hyphen; the decryption lists each part. The French restores case, accents, punctuation and apostrophes; the decryption keeps the literal key output.

The contributor used OpenAI Codex (GPT-6) for research, cryptanalysis, programming, translation and drafting, and asked that the credit read Anxo (@jgs). The review that reproduced the key and the reading was made by an AI agent for the maintainers; no human sign check is claimed. Source gallica.bnf.fr / Bibliothèque nationale de France; Didier Müller's public crop is linked only.

Crop SHA-256 and a stored copy of the crop: not held in this folder. No write-up page: the notice was read first by someone else.
