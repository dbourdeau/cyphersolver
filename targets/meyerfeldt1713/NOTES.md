# meyerfeldt1713: J. A. Meyerfeldt to the King, Pommeranica vol. 149 (catalogue 451), letter 143535 read in part with the key of the time

Status: in progress (read in part; Brice Dudout with Claude, 24 Nov 2026, corrected 3 Dec 2026; letter 143535, 37 of 67 cipher words sure, 54 read with probable and restored words; under the 95% bar. The printed editions are not yet searched.)

## Source

Riksarkivet (Swedish National Archives), Pommeranica, Skrivelser till Kungl. Maj:t från myndigheter: Generalguvernörer,
vol. 149 (SE/RA/2404/I A 2/149), 1712-1714; catalogue entry 451 ("J.A. Meyerfeldt. Åtskilliga chiffrerade"). Not on
DECODE.

**Images: Riksarkivet, Pommeranica vol. 149, samples supplied by the archive (J. Mispelaere), 24 Nov 2026** (14 views
of this volume, taken 13 Nov 2026; Riksarkivet references RA-FF 2026/93920 and 2026/95675). They were sent for a
research enquiry; no reuse licence was asked for or given, so **no image, crop or derivative is committed** here.
AI analysis was not raised with the archive; the project's method was not presented to it at the time.

Views used: 20261113_143535 (the letter read here), 20261113_143346 and 20261113_143443 (the key). Seen but not read:
143510 (22 Feb 1713, a more cursive hand) and 143523 (10 May 1712 or 1713; line 1 only decoded).

## The letter

View 143535, dated in another hand "d. 15 Januarij", archivist's pencil "1712 el. 1714?". Probably Johan August
Meijerfeldt, governor-general of Swedish Pomerania, to Charles XII. A cipher block (9 lines and a short line), four
lines in clear German, and a second cipher block of 2 lines. No gloss or decipherment of the time on the page.

## Key (`key.tsv`)

A key of the time is in the same volume, twice:
- 143443: the isolated form, one sign per line against its letter, with two trial words in joined signs;
- 143346: the same key in **joined signs on a base line**, above the alphabet a b c d e f g h i k l m n o p q r s t u w
  x y z, with "Signat:" and a dotted circle (signature sign). An archivist's pencil note (Swedish) says the same key
  served for letters among the papers of the Pomeranian government of 1712 and 1713.

The cipher is a joined script on a base line: each letter is a stroke or loop above or below a continuous line, one
form per letter (simple substitution). `key.tsv` gives one shape code per sign, its value and its source. v and w share
the "house"; no sign for j; x and y are struck through or absent and do not occur in the passage. The key was
transcribed and frozen by SHA-256 before decoding (our working files).

## Transcription (`transcription/`)

By Claude for Brice Dudout, 24 Nov 2026, by eye on straightened copies enlarged 2-3x. **Declared deviation: it is not
blind.** The joined forms were identified with the key, and a working reading went on at the same time, so the cut
between joined signs may have been guided by the sense. The transcription and a pre-registration were hashed before
the single decode run. At the time of this transcription there was no held-out validation against controls (a key of the time, no gloss to
test against); see "Held-out measurements, December 2026" below for the later ones.
Block 1 has 272 cipher letters, under the 300 of a measured portion, so no 95% verdict is possible on it alone.

## Blind sign sheet 2411 (`sign_check/`)

The key's k, l and m are all double loops on a stem in the joined form, and v1 of the transcription could not tell k
from m (code DL, decoded (k|m)). Brice Dudout read a blind sheet of 14 questions: 8 k/m/l targets and 2 l controls,
then 3 g/h/s/t/r targets and 1 s control. Options were the key's forms, with no values or readings. The rule
(`sheet-2411-rule.md`, in French, byte for byte, SHA-256 c88aedfe...) was hashed before the thumbnails; the key of the
sheet (`sheet-2411-key.json`, boxes only) was opened after the answers were exported. **Controls 3/3.**

- The double loop splits in three: **DK** (two loops side by side) = k; **DM** (small low loop then large loop) = m,
  the isolated m of 143443, described by the reader as "the reverse of form 2"; **LH** (large loop then small) = l.
  The joined m of 143346 is struck through (the reader's remark at q02) and is not used.
- g (L2, first sign) and t (L6 end) confirmed by the shape; a "slanting H" at L7 (new code HP) gets no value.
- Effect: wegkrigen and können become sure (DK = k); a small a-stroke seen at L10 gives "kan". The three m answers were
  "none / other form": by clause 4 of the frozen rule, DM is a new label without a value until a new sheet offers it as an
  option, so möchten, Regimenter and lamentiret stay {probable} (corrected 3 Dec 2026; as first filed they were counted
  sure, 47 of 68). Results: `sheet-2411-results.tsv`.

## Files

| file | content |
|---|---|
| `key.tsv` | the key of the time, shape codes and values, with the k / l / m split |
| `transcription/143535_block1.txt`, `transcription/143535_block2.txt` | shape codes, one manuscript line per line (v2, after the sheet) |
| `decode.py` | decoder: `python3 decode.py transcription/143535_block1.txt transcription/143535_block2.txt` |
| `decryption.txt` | its output |
| `reading.md` | reading (sure / {probable} / [restored] / ‹unresolved›), translation, count |
| `sign_check/` | blind sheet 2411: rule, key, answers, results, SHA256SUMS |
| `held-out-2026-12/` | held-out measurements of the frozen key on pieces I, N and K of the same volume (Dec 2026): protocols, readings, scripts, scores, fingerprints of the clear copies (the clear texts are not published) |

## Reading and count

See `reading.md`. Letter 143535: 67 cipher words, **37 sure** (55.2%), 14 probable, 3 restored, 13 unresolved; 54 read
(80.6%). Block 1 alone: 48 of 55 read (87.3%). Corrected 3 Dec 2026: "(20)" is figures, not a cipher word; the order of the
crossed ei/ie sign (XB) comes from the sense (six words {probable}); DM = m is not yet validated (three words {probable}). Under the 95% bar: **read in part**. The reading, in German: Muscovite
deserters, very few; some sent to Sweden, the others distributed among the regiments "so that they do not eat the
bread uselessly" until they can be sent safely to Sweden; then, in clear, letters from Stralsund from Major General
Mevius.

## Remaining gaps

- 143535: 13 unresolved words (reading.md) - blocker: illegible; ink blots at L1-L2, L4, L8 and in block 2 on the sample views, and the cut between joined signs in L3 (‹wengen›, ‹lehgen›) and block 2 line 11 is not settled at 2-3x
- 143510 (22 Feb 1713) and 143523 (10 May 1712 or 1713), the other cipher letters among the samples - blocker: not-attempted; 143523 line 1 decoded only ("hier ist {nichts} ‹…›"), 143510 not transcribed (a more cursive hand)
- printed editions and the year of 143535 - blocker: not-attempted; Historiska handlingar and Charles XII's letters not searched; 1712 or 1714 not settled by the text read

## Escalation

- [x] siblings: the 14 sample views of the volume opened; the key found on 143346 and 143443; 143510 and 143523 seen (not read)
- [x] clear-pages: the clear passage of 143535 read; it continues the letter and is not a decipherment of the cipher blocks
- [n/a] known-keys: the key of the time is in the same volume and reads the letter; no other key was needed
- [ ] print: printed Swedish editions (Historiska handlingar, Karl XII:s bref) not searched
- [n/a] key-rebuild: the key of the time is complete for the letters met, apart from x and y, which do not occur
- [x] retry: every doubtful k / m / l and g / h / s / t / r sign retried with the blind sheet of 24 Nov 2026 and regraded (sign_check/)

## Transcription doubts

- double loop k / m / l (143535 L1, L3, L5, L7, L10; block 2 L10) - read: DK = k, DM = m (a form the sheet did not offer: words with DM stay {probable} until a new sheet), LH = l; checked: image, decode, blind sheet 2411 q01-q10 (controls 3/3)
- first sign of L2 (143535) - read: g (DS); checked: image, decode, blind sheet q13; "gehr" is no word, so the word stays {sehr}
- slanting H between ei and l (143535 L7) - read: HP, no value; checked: image, decode, blind sheet q12; the word stays {verteilet}
- slanting loop at the end of L6 (143535) - read: t (LN); checked: image, decode, blind sheet q11; the run after it stays unresolved
- small loop XX before the k of moskowitsche (143535 L1) - read: not identified; checked: image, decode; the word stays {moskowitsche}
- stroke under the line after h (143535 L3, "habe") - read: a (TK), nearly upright; checked: image, decode; the word stays {habe}
- small a-stroke at L10 (143535) - read: a (TK), omitted in v1 and added in v2; checked: image, decode; gives "kan"

## Credit

- Key of the time: Swedish chancery (Riksarkivet, Pommeranica vol. 149).
- Images: Riksarkivet, samples supplied by the archive (J. Mispelaere), 24 Nov 2026; none committed.
- Transcription, decoding and reading: Claude for Brice Dudout.
- Blind reader of the sign forms: Brice Dudout.

## Maintainer review, round 5 (3 Dec 2026, PR #960)

The four points of our 25 Nov review are answered: the six crossed ei/ie words and the three DM words are {probable};
"(20)" is not counted as a cipher word; block 1 is 55 words; `Status: in progress` until the printed editions are
searched. Recounted from `reading.md`: block 1 33 sure, 12 probable, 3 restored, 7 unresolved; block 2 4/2/0/6; the
letter 37 of 67 sure (0.552), as stated. Fixed here: `documents[0].year` 1712 (the date is 1712 or 1714, not 1713;
the folder keeps its name), the credit source (PR #960), and the reading_review (grade B, recorded by the maintainer
review; the contributor's own review kept as an author note).

## Held-out measurements, December 2026

A second supply from Riksarkivet (Sweden), a PDF of 52 pages of Pommeranica vol. 149 (RA-FF 2026/093920), holds
pieces A to N: cipher in the same joined signs, and for pieces F to N a modern copy of the clear German beside the
cipher (`held-out-2026-12/inventory.md`). The key of this folder (`key.tsv`, SHA-256 `756b750d...`) was applied
unchanged, with sign codes read blind, to four portions it was not built from (three pieces, I, N and K), against 200 permuted tables and 200
shuffled strings. Criterion, per reader, fixed before the held-out measurements: similarity S >= 0.65 and S >= best
control + 0.30. Images stay private; the folder holds text only.

The full modern clear text of pieces I, N and K is not published here (modern hand, unidentified author, possibly still
protected); SHA-256, length, scores and one or two alignment lines are published; the complete text is available on request
with the shelfmark and view (`held-out-2026-12/clear-text-fingerprints.md`). Without it the measurements cannot be
replayed from this repository alone.

| Measurement | Portion | Readers | Result |
|---|---|---|---|
| Calibration | piece I (1 Jul 1713), 618 signs | one | S = 0.7267, best control 0.3071, rank 1 of 201 |
| Held-out, first attempt | piece N (16 Dec 1713), page 52, about 450 signs | A, B | A S = 0.4592 (best control 0.2804); B S = 0.5541 (best control 0.2922); **criterion not met**; readers agree on 53% of codes |
| Held-out, second attempt | piece K (28 Nov / 8 Dec 1712), page 33, about 480 signs | A, B | A S = 0.7975 (best control 0.2810); B S = 0.8678 (best control 0.2789); rank 1 of 201 for both; **criterion met for both**; readers agree on 90.0% of codes |
| Held-out, replication (declared after the success on page 33) | piece K, page 34 left leaf, the next page, about 450 signs | A, B | A S = 0.8891 (best control 0.2971); B S = 0.8559 (best control 0.2969); rank 1 of 201 for both; **criterion met for both**: the held-out prediction criterion is met on one more page; readers agree on 93.5% of decoded characters (92.3% of codes); clear text positions 499-952 of 1,349, directly after page 33 (0-498) |

**What this establishes.** On two adjacent pages not used to build it (K, page 33 and page 34 left leaf, about 930 signs
in all), the published key, frozen and never corrected, predicts the modern clear copy for two readers far above the
controls: the held-out prediction criterion is met on each of the two pages (the second a replication, declared after
the first success). The four measurements (I, N failed, K page 33, K page 34) are all kept. **What it does not.** It is not a reading of the letters, not a 95% result on
words, and it covers two adjacent pages of one piece; the first attempt (N, page 52) did not meet the criterion, and K is the second attempt,
declared after that failure, on a piece chosen after it, with a declared change in how the signs were read (crops at
300 dpi). The reference is a modern copy of a decipherment of unknown origin, not a text of the time and not guaranteed
free of errors. The controls are table permutations and string shuffles only. With the key frozen, the failure on N
cannot be split between reading errors and key errors.

**Departures from the protocol.** Neither reader of K saw a separate comma: every small oblique stroke under the line
is coded BS, and one rule hashed before the freeze keeps all BS as read (removing them post hoc gives S = 0.5898 for A,
below the criterion, and 0.6626 for B). The final formula of N was excluded as a formula; including it post hoc gives
0.5188 and 0.6364, still under the criterion. On page 34 left leaf, removing all BS post hoc gives 0.6913 (A) and 0.6710 (B),
above the criterion (descriptive only, no effect on the verdict). Reader A of page 34 states that its second pass was not
independent of its first (same session, first pass remembered), so the agreement between its passes overestimates the
reliability of the reading. N page 52, K page 33 and K page 34 left leaf are used up; a further held-out attempt needs a new portion and a new protocol.

**Hypothesis, not a correction.** In I and K (both pages: on page 34, 26 on t and 21 on h for both readers) the sign read as h (RS) aligns on t about as often as on h, so RS may be ambiguous between t and h, a post hoc hypothesis with no effect on any verdict; GH (z), SB (d),
WW (q) and HO (w / v) also disagree with the clear copies in I and N. To be checked on the key pages; `key.tsv` is
unchanged here. Credit for the images: Riksarkivet (Sweden), Pommeranica vol. 149; none is reproduced.
