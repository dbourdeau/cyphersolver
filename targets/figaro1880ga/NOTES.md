# The G. A. notice in Le Figaro, 16 October 1880

A personal notice signed G. A. in the classified columns of *Le Figaro*, written in Roman numerals and Arabic figures. Arabic figures stand for the first ten letters (1 = a ... 10 = j) and Roman numerals for the other sixteen (I = k ... XVI = z). A full stop ends each word; Arabic figures written together (45, 39, 53) are read one figure at a time. The house number 67 is in clear.

| Notice and source | Reading and limits | Texts |
|---|---|---|
| [5575 · 1880-10-16](https://www.apprendre-en-ligne.net/crypto/Figaro/1880/18801016-GA.jpg) · [Gallica issue](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18801016) | *Rue de Monceau 67. Merci. Où écrire ?* "67 rue de Monceau. Thank you. Where should I write?" Read: every one of the 25 cipher signs gives its letter under the rule, with no emendation. | [Print](notices/5575/transcription.txt) · [Decryption](notices/5575/decryption.tsv) · [French](notices/5575/reading.txt) · [English](notices/5575/english.txt) |

The decryption gives, for each cipher word, the rule's value of every sign and the literal word.

## Key

| Arabic | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| letter | a | b | c | d | e | f | g | h | i | j |

| Roman | I | II | III | IV | V | VI | VII | VIII | IX | X | XI | XII | XIII | XIV | XV | XVI |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| letter | k | l | m | n | o | p | q | r | s | t | u | v | w | x | y | z |

The notice uses ten of the 26 values: 1 a, 3 c, 4 d, 5 e, 9 i, III m, IV n, V o, VIII r, XI u ([key.tsv](key.tsv), the full rule; `replay.py` checks that the file is the rule).

**How the key was found.** The key was recovered from the notice alone. The two kinds of numeral suggested two alphabets, and the rule that the Arabic figures run from a and the Roman numerals continue from k gives French at once. The review tested every combination of starting letter and direction for the two alphabets (2,704 pairs). No other pair gives an output near this one. Bryce Adams wrote the test again and posted it (issue #4965, MIT licence); the maintainers ran it on 29 December 2026: this rule gives 6 of 6 French words, and no other pair gives more than 2.

## Transcription doubts

- VIII‑XI (line 1, first word) - read: VIII XI; checked: image, decode, transcription; a short stroke joins the two numerals in the print (a broken rule or hyphen); taken as a separator; *rue*.
- III (line 1, start of the third word) - read: III; checked: image, decode, transcription; the third stroke is damaged at its upper left (corrected 29 December 2026 after Bryce Adams, issue #4965; earlier "the first stroke") and a blind reading of the crop gave II1; II (l) would give *lonceau*; III (m) gives *Monceau*.
- XI (line 2, *V XI.*) - read: XI; checked: image, decode; the X carries a stray mark; *ou*.
- 67 (line 1) - read: 67, clear; checked: image, decode; under the rule it would give *fg*, which is no word; a house number after *Rue de Monceau*.

## Remaining gaps

- none: every cipher sign is read under the rule, with no emendation and no unread sign.

## Escalation

- [n/a] There is no gap to close. The G. A. notices of June and July 1888 in Müller's archive are abbreviated clear French (*rl2*, *tatts*), read by aureleindicia/figaro-cryptogrammes, and do not use this cipher.

## Sources and verification

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller cropped and indexed the facsimile and lists it as not deciphered. [Source index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Prior-art checks](PRIOR_ART.md) · [Crop hash](SHA256SUMS.txt)

The [key](key.tsv) replay: `python docs/_replay.py figaro1880ga --check` applies the key to the transcription and compares the output with the French reading. `python3 targets/figaro1880ga/replay.py` checks that key.tsv is the stated rule and that the decryption and validation files are the key's output. The repository's French statistical test reports "too short" for this notice (25 signs).

## Outside check, 29 December 2026

Bryce Adams, with Antigravity / Gemini, copied the notice from Müller's crop before opening the files here, by their account: all 25 cipher signs, the clear 67 and the full stops agree (issue #4965). On the print the line breaks inside *merci* (after VIII). The check was made by an AI model under a person's direction.

## Credits and AI disclosure

Under Craig Vander Galien's direction, Google Gemini 4 Neon recovered the key and the reading from the notice. OpenAI Codex (GPT Astra) reviewed them as a second model: a blind transcription of the crop, the test of all 2,704 alphabet pairs, and the novelty check against earlier readings. Anthropic Claude Opus 5.5 rechecked the transcription against the crop and the prior art on 11 December 2026 and prepared this folder. No reading review is recorded here; the maintainers add it. Craig Vander Galien takes responsibility for the submission.
