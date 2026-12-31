# chiffresvoyellesgilblas1894: Nine letters as digits in Gil Blas, 1894, and Le Journal, 1899 (three notices)

Status: **read in part** (the two notices of 1894 are read; the one of 1899, added on 31 December 2026, is read in part)
Key state: recovered

Not in the catalogue. Gil Blas (Paris), BnF JOD-209, and Le Journal (Paris), BnF JOD-220, personal columns. No image is kept here.

- 9 May 1894, [bpt6k7522369t](https://gallica.bnf.fr/ark:/12148/bpt6k7522369t): 16 of 17 cipher words, read
- 6 October 1894, [bpt6k7521517g](https://gallica.bnf.fr/ark:/12148/bpt6k7521517g): 11 of 11 cipher words, read
- 6 May 1899, Le Journal, headed "R.", [bpt6k7619179n](https://gallica.bnf.fr/ark:/12148/bpt6k7619179n), view 6: 11 of 20 cipher words, read in part

38 of 48 cipher words read (79.2%); the two notices of 1894 alone 27 of 28 (96.4%). Method: key recovered from ciphertext-only. A word with a wrong, missing or supplied letter counts as not read; a word cut short by the writer counts as the key gives it. A text of fewer than 40 cipher words with at most 2 holes is read by the short-text floor.

## Found before

No earlier reading was found in this repository, on Müller's list (Le Figaro only) or on the web.

## The notice of 6 May 1899

chikchikchak sent it in as a folder of its own (PR #5618). It has the same key, so it stands here as the third notice. The contributor's full notes, scripts and results are in `journal1899/`.
The key gives 11 of 20 words exactly. Seven words have a figure where the sense needs s (six times 3, once 5, once 8), and *j'ai mis* is a proposal with one changed sign in each word. If 3 also stood for s, 16 of 20 words would come straight from the key. One notice cannot settle that, so the lower count stands.
`journal1899/scripts/check.py` tries all 362,880 orders of the nine letters: this one makes 11 words, the next best 9.

## The key

1 to 5 stand for A, E, I, O, U and 6 to 9 for L, M, N, R. All other letters are in clear.

## Why the key is right

- The digits follow the alphabet, and two notices by different writers read without a gap.

## Checked in the review (29 December 2026)

Not compared with the scans in the review. Only words with a digit are counted. check.py applies the key and gives decryption.txt. No person has checked the readings.

## Other notices

Two notices headed 9. in Le Journal (10 August and 17 September 1901) use the same nine digits, and two headed Fil. (19 July and 30 August 1902) only the first six. They are cut very short and are not read here.

## Transcription doubts

- none beyond the misprinted words listed below - read: as printed; checked: decode

## Remaining gaps

- 6 May 1899, groups `d13` and `731`, proposed as *j'ai mis* - blocker: too-short; two changed signs, and only one notice
- 6 May 1899, the 7 words with an s printed as a figure - blocker: too-short; a second notice by the same writer would show whether 3 also stood for s
- *votge* (votre) - blocker: illegible; g for 9 or r in the copy

## Escalation

- [x] siblings: see Other notices above; Le Journal of March to October 1899 was searched by the contributor and has no other notice of this kind.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: compared with the keys of the other French newspaper notices here.
- [x] print: Müller's list covers Le Figaro only; nothing found on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: the words left open were tried again with the letters next to them.

## Credit

Bryce Adams (https://bryce.se), with Antigravity (Gemini): copy, key, readings and translations (issue #4972, CC BY 4.0). Counts, comparison with the scans and files: the review (AI agent).

chikchikchak, with an AI agent: the notice of 6 May 1899 (PR #5618).
