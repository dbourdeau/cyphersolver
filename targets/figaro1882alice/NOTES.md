# Le Figaro, Alice to Henri, 2 and 7 April 1882 (catalogue 5730, 5733)

Status: no write-up (read from existing decipherment; see Sources)

Two personal notices signed *Anbie* (= Alice) in Le Figaro, 2 and 7 April 1882, in one key. Alice tells Henri that she
will always love him and stay faithful, that she has no money and Madame [?lnaci] is asking for it, and then that she
cannot write because a notice costs eight francs a line. Daniel Navarro Leiva published the key and both readings
(solved 7 Dec 2026); this folder checks them against Didier Müller's crops and adds nothing beyond the check, so it
gets no page (the treatment of the other Le Figaro notices in #2618 and #2707).

Catalogue | Issue | Sources | Reading | Sure words
---|---|---|---|---
[5730](https://cyphersolver.com/solve/5730.html) | [1882-04-02](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18820402) | [crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820402.jpg) · [solution](https://github.com/Dani-Navarr0/Ciphers/blob/cdf17d4ce8fbdca074f8004a14957670184c1dd9/Solved/Le%20Figaro/1882%20Alice%20family/Dimanche%202.4.1882%20-%2018820402.md) | [print](notices/5730/transcription.txt) · [key output](notices/5730/decryption.txt) · [French](notices/5730/reading.txt) · [English](notices/5730/english.txt) | 22/24
[5733](https://cyphersolver.com/solve/5733.html) | [1882-04-07](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18820407) | [crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1882/18820407-G.jpg) · [solution](https://github.com/Dani-Navarr0/Ciphers/blob/cdf17d4ce8fbdca074f8004a14957670184c1dd9/Solved/Le%20Figaro/1882%20Alice%20family/Vendredi%207.4.1882%20-%2018820407-G.md) | [print](notices/5733/transcription.txt) · [key output](notices/5733/decryption.txt) · [French](notices/5733/reading.txt) · [English](notices/5733/english.txt) | 5/7

The signature *Anbie* is not counted (as in the other Figaro folders). Each bracketed word counts as a hole; the
short-text rule (fewer than 40 cipher words, at most two holes) is applied to each notice.

## Key and check

Navarro Leiva's key is a phrase written over the alphabet: the plain letter at position k is the k-th letter of the
phrase ALICE EST BIEN MON GENTIL ..., so A-U are a l i c e e s t b i e n m o n g e n t i l ([key.tsv](key.tsv)). A
phrase letter that stands for several plain letters may carry a printed number for its second, third or fourth
occurrence; only the 7 April notice prints them. Y = second o is his inference from one word (*mnoev*, 5733); V, W, X
and Z do not occur.

Checked here (18 Dec 2026, review of issue #2727): both crops opened; the transcriptions in `notices/` match them letter
for letter. Under the key every word of 5730 except *ic* and *lnaci* gives Navarro Leiva's French, accents as printed
(*ebcène* = fidèle, *négnoct* = réponds); every word of 5733 gives his French except the two printer slips below
(checked by script, every letter of the reading among the letters its cipher letter allows). Navarro Leiva reports
that all 13 printed numbers of 5733 agree with the phrase occurrences; the crop shows them as transcribed, their
letter-by-letter placement was not rechecked here. The decryption files list, for each cipher letter, the plain
letters the key allows; the reading picks one by context, as Navarro Leiva does.

## Transcription doubts

- ic (5730, word 2). read: [je]. checked: image, decode, transcription. The crop clearly shows c; the key gives C/J/T + D. Navarro Leiva reads je, with c printed for e. Counted as a hole.
- lnaci (5730). read: [?lnaci]. checked: image, decode, transcription. A name; its letters allow B/U, L/O/R, A, D, C/J/T and no French word fits. Navarro Leiva's "Blanc" would need lnaoi and is not adopted. Counted as a hole.
- mnoev (5733). read: moye[n]. checked: image, decode, transcription. The last letter is printed v where the key needs o (= n). Counted as a hole.
- cnaoit (5733). read: [f]rancs. checked: image, decode, transcription. The first letter is printed c with the number 2; the phrase has one c only, and F is the second e. Counted as a hole.

## Remaining gaps

- too-short: 5730 [je] (misprint) and the name [?lnaci].
- too-short: 5733 moye[n] and [f]rancs (printer slips).

## Escalation

- [x] known-keys and print. Compared Navarro Leiva's published readings with the two crops and reapplied his key.
- [x] siblings. The two notices share the key and the signature; Navarro Leiva files them together ("1882 Alice family").
- [n/a] clear-pages. These are short newspaper notices.

## Other readers

Issue #2727 (lskarada, 18 Dec 2026) gave the same reading of 5730 from an 11-symbol many-to-one map, which is this key
grouped by cipher letter, with *ic* and *lnaci* open. It was not blind: Navarro Leiva's solution was public from
7 Dec 2026 and the catalogue entry pointed to it. Recorded as a confirmation, not as a credit for the reading. Its count
of 23/24 is 22/24 with both words open.

Craig Vander Galien pointed to Navarro Leiva's file in issue #2435 (15 Dec 2026). The catalogue entry called it "a
partial proposal only"; it is a full reading with one misprint and one name open. That was the catalogue's error.

## Sources

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller cropped and indexed the facsimiles; his crops
are linked only (SHA-256 in the transcription files). Daniel Navarro Leiva, Dani-Navarr0/Ciphers, Solved/Le Figaro/1882
Alice family (README and the two notice files, read at commit cdf17d4; the review of #2727 read the 2 April file at
96bc407f). Checked by the integration of review round 17 (AI agent, Claude, for the maintainers); no human sign check
is claimed.
