# The Kaliningrad bottle post — the blocker is transcription, not cryptanalysis

Status: in progress. Updated 7 Dec 2026 (issue #1402, Anton Zaytsev): a full transcription and a claimed plaintext (the GDR song "Einheitslied") are filed under `contributor_antalez/`; the claim is not yet checked here (section below). The text under this line is the state of 15 Sep 2026.

Found in 2015 by roadworkers at Baltiysk, the former Pillau, in a brown Soviet-era bottle: two sheets
of lined notebook paper in blue ink, roughly a thousand characters in seven sections. It is number 19
on Schmeh's Top 50, and it is the only entry on that list with enough ciphertext for statistics.

## Why it was worth attacking

Two things put it near the top of the queue. It has more text than anything else still open there.
And it carries an unfinished lead: a commenter said in February 2021 that the plaintext comes from
the **1876 Russian Synodal Bible** and promised the method, then never posted it, and the blog closed
twenty-two months later. A named crib against a digitised text is a testable proposition.

## What stopped it

**There is no transcription.** The cryptogram exists only as two photographs. Everything published
about it — the index of coincidence of 0.054, the 37-character alphabet, the frequency count — was
derived by readers from those images, and none of them published the character string they worked
from.

Transcribing it here was attempted and abandoned on honest grounds. The ink is faint, the hand is
cursive, and the reverse side bleeds through badly enough that contrast enhancement makes some lines
worse rather than better. The fatal problem is that cursive `n`, `u`, `v` and `w` are barely
separable in this hand, and the published alphabet contains all four plus primed variants of several.
An error rate of even a few percent over a thousand characters would wreck any substitution analysis,
and would do so invisibly — producing a plausible-looking failure rather than an obvious one.

## What is observable, and one thing that seems unremarked

From the images at full resolution:

* The alphabet is **a b c d e f g h i k l m n o r s t u v w z** plus **d' f' h' l' m' n' n" r' s' t'
  z'**, plus **ö ü ê**, and an underlined e and n. **No j, p, q, x or y.**
* The primed consonants are worth noting: **d' l' n' s' t' z'** is exactly the set that carries the
  apostrophe when Russian palatalised consonants are transliterated into Latin. That is independent
  support for the Russian hypothesis, and it suggests the apostrophes are part of the plaintext
  transliteration scheme rather than cipher decoration.
* Running through the text are **dotted initialism groups**: `z.s.f.d.`, `c.f.`, `z.f.b.`, `s.n.c.`,
  `z.b.n.`, `n.t.d.` Short, full-stopped letter groups of two to four, scattered through running
  text. I did not find these discussed in any of the published commentary. In a Bible-derived text
  they would be a natural place for book-chapter-verse references, which would make them the best
  available crib — a Synodal Bible citation has a rigid shape.

## Status

Not attempted beyond this, because the input does not exist in a usable form. The productive first
step is not cryptanalysis but a careful transcription from the originals or from higher-resolution
photographs than the two published ones, ideally by someone who can handle the hand. Until that
exists, the 0.054 coincidence index and the 37-character alphabet are the only numbers anyone has,
and they are not enough to work with.

Images: `Kaliningrad-Cryptogram1.png`, `Kaliningrad-Cryptogram-2.png`, and a reader's frequency count
in `Kalinigrad-Frequencies.png`.


## A transcription and a claimed solution (issue #1402, Anton Zaytsev, GitHub antalez, 7 Dec 2026, round 20)

Anton Zaytsev (with AI tools for coding, transcription checks and tests, as he words it) published on 7 Oct 2026
(`github.com/antalez/baltiysk-bottle-note`, MIT for the code; Klaus Schmeh reported the result on 10 Oct 2026) a transcription of both
sheets (v3.4, 978 letters, made from the two blog photographs, the 2015 d3.ru transcription, Thomas Ernst's of 2017, the *Strana
Kaliningrad* print scans and scans from S. I. Aleshnikov, BFU, who holds the originals) and the claim that the note is not a
substitution: it is the GDR youth song **"Einheitslied"** (*Freundschaftskantate der Jugend*, words Herbert Keller, music Andre Asriel),
cut (probably with its title in front) into six consecutive pieces of about 169 letters, each written into a 13 x 13 square with its
letters jumbled; apostrophes mark word-final consonants, a circumflex a word-final e; "eimat" below the last square is the start of
"Heimat". Found by a letter-count sieve over about 1,700 GDR songs and other candidate texts, which the Synodal Bible claim of 2021
did not survive. His figures, per square (square size, letters of the song piece missing from the square): S1 166 (5 missing), S2 169
(**0**; 168 of 169 used, one extra l), S3 162 (10), S4 169 (3), S5 169 (4), S6 143 (8); against 8.9 million letters of German news the
best freely chosen window leaves 19-33 letters unaccounted for per square (S2: 21), the song leaves 1 for S2 and 8-13 for the others.
The song lyrics are copyrighted and are not reproduced anywhere in his repository or here. Dotted consonant groups (`r.s.f.d.`, `c.f.`,
`f.t.`, `r.l.b.`, `s.n.c.`, `r.l.n.`, `d.s.z.`, `n.t.d.`, `n.r.n.`) are open, probably numbers in a 10-consonant code. The letter order inside
a square is not recoverable (he measures consecutive song letters 2-3 cells apart more often than chance, z about +5, but repeated letters
allow many equal paths), so his own class is "read (text identified)".

Filed here as received: `contributor_antalez/transcript_v3.4.txt`, `NOTATION.md`, `partition_with_title.txt` and `null_test.txt` (his result
files, which carry no lyrics). Not filed: his code, README, dashboard and the per-letter results.

**Checked here** (`contributor_antalez/check_counts.py`, output `check_counts.out`): the transcript has 26 lines and 978 letters
(dotted groups included, `eimat` excluded), as he says. The six sections cut at the underlined letters his notation names (after lines
5, 9, 13, 17, 22 and 25) have 184, 165, 159, 165, 188 and 117 letters with the dotted groups (176, 159, 156, 162, 185 and 114 without),
**not** his 166, 169, 162, 169, 169 and 143: the totals agree and the cumulative cut points do not (his 166, 335, 497, 666, 835 against
184, 349, 508, 673, 861). So the section sizes cannot be reproduced from the filed transcript and notation alone; his boundaries must
rest on something not in the file (a cut inside a line, or letters left out). **Not checked, and blocking the claim:** whether the
pieces of the song fit the squares at all, because the lyrics host (lieder-aus-der-ddr.de) is blocked from the review environment and
the text is not in the repository; the transcript against the photographs (the two published images are in this folder, the cursive
n/u/v/w problem stated above is untouched by his notation); the null test (needs the news corpus); and the letter-count sieve. The
leftover pairs he reports (e/l, n/u) are read as copying slips from a handwritten copy.

**What stands:** a transcription now exists, which was the blocker recorded above; the statement that the cipher is a substitution
that needs a key is contested by him (a hand-made anagram of a known text), and the claim is open to a person with the lyrics: sort the
letters of each section and compare with the song's pieces. Class stays "not read" and the method "not solved" until that is done;
whether "read (text identified, order lost)" meets the read bar (README Conventions: every letter read) is the maintainer's decision.
Catalogue/Top 50: ledger rows for Schmeh no. 19 owe an update when decided; no page exists.

## Remaining gaps

- Check of the claimed plaintext (lyrics of "Einheitslied" against the six sections) - blocker: not-attempted (lyrics host blocked from the review environment; text copyrighted)
- Section sizes 166/169/162/169/169/143 not reproduced from the filed transcript (184/165/159/165/188/117 at the underlines) - blocker: not-attempted
- Letter order inside each square (anagram) - blocker: no-key-material (not recoverable by his own account)
- Dotted consonant groups (nine) - blocker: no-key-material
- Transcript against the originals (Aleshnikov, BFU) - blocker: needs-physical-access

## Escalation

- [ ] siblings: none known
- [x] clear-pages: none on the sheets; the song text is the proposed plaintext
- [ ] known-keys: n/a
- [ ] print: lyrics of Einheitslied (Keller / Asriel) not seen here
- [ ] key-rebuild: the order inside the squares
- [ ] retry: after the check of the lyrics
