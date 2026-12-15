# Unsigned "cipher letter", Great Salt Lake City, 21 July 1858 (Beinecke, WA MSS S-4203 Un21) — catalogue 793

**Outcome (7 Dec 2026): not a cipher on the evidence. The two pages are a letter drill, not a hidden text.**
59% of page 2 and 30% of page 1 are runs of the alphabet in order (2,108 letters, 945 in runs, 45%). Page 2
ends in rows of a single letter (198 letters in rows of five or more, up to 30). The letters left between the runs
(1,163) do not behave like English, enciphered or not. Their IC is 0.0515, against 0.066 for English. A hill-climb
that recovers 87% of a same-length English control under simple substitution and 94% under 26-symbol
homophonic substitution finds nothing in them (best -8.29 and -7.37 per letter, against -6.9 and -5.7 for the
controls). The only sense is a few English words in clear (come, down, meet, soon, shine, thomas). The heading
is in a fluent copperplate hand; the body is lowercase only, in a slow, rounded hand. A writing exercise or
imitation of a letter by someone learning to write fits all of this; who wrote it is not known.
Outcome method: not applicable (not a cipher).

## Target

- Beinecke Rare Book and Manuscript Library, Yale Collection of Western Americana, WA MSS S-4203 Un21. Catalogued
  "Undecoded cipher letter"; 1 item, 2 pages. Quicksearch record 99155432663408651. Bought from a dealer about
  fifty years before 2020 and long uncatalogued (Alford's account on Schmeh's blog).
- Heading: "Great Salt Lake City July 21st 1858" (read from the image; the "st" is superscript). No signature, no
  address, no recipient. An embossed stationer's stamp at the top left of page 1 (unreadable at this resolution).
- Images: Klaus Schmeh, "Can you decipher an encrypted letter from the Utah War?", Klausis Krypto Kolumne,
  11 Dec 2020, images supplied by Kenneth L. Alford (BYU). Files `Utah-Cryptogram-1.png` (988 x 1166) and
  `-2.png` (854 x 1000), downloaded 7 Dec 2026 into `img/` (git-ignored). The Beinecke original is not online.
- Catalogue entry 793 (Beinecke sweep, Oct 2026), vetted 2 Nov 2026 (verdict open).

## Prior work

- Schmeh (2020): unsolved. He tried a sequential "next unused letter" idea and pattern words for LMNMOP and
  thought he was on the wrong track. Two comments: SpideyFan (13 Dec 2020) suggested nulls with plaintext
  fragments ("utah", "dad i", "ahead"); Cord (22 Mar 2022) asked about the embossed stamp and the handwriting. No
  transcription, key or reading anywhere (blog read in full 7 Dec 2026; web searches 7 Dec 2026 found nothing
  newer). Not on DECODE; no Tomokiyo or Lasry entry (vetting of 2 Nov 2026).
- No source found has called it a writing exercise; that explanation is this project's.

## Transcription

- `transcription.txt`: both pages line by line (23 + 25 lines), made here from the blog images on
  7 Dec 2026, with line labels and the dark-ink brackets marked `)`. `ciphertext.txt`: the same letters, one line
  per manuscript line, no marks: 2,108 letters, 26 distinct, IC 0.0511 (measured with
  `docs/_check_profile.py --measure --letters`).
- The writer's q and z look like g (a cursive q with a tail, and the "ʒ" z, clear on p. 2 l. 3 "w y ʒ a m b").
  Inside alphabet runs they are transcribed by position: q after p, z after y.
- Dark ink over the brown text: brackets after many runs, underlines (e.g. p. 1 ll. 14 to 16) and a strike-through
  of an alphabet run (p. 1 l. 13). Whether this was the writer, a teacher or a later reader is not known.

## Transcription doubts

- c/e, n/u, v/r, i/e, l/b at single positions throughout (low-resolution copy) - read: best guess from the image;
  checked: image (2x crops); they change single letters in the leftovers, not the share in runs or the
  same-letter rows, and the controls below have margins far larger than a few percent of misread letters.
- g/q/z glyph outside alphabet runs - read: q (transcribed as the writer's q-shape); checked: image; the
  substitution tests are blind to which letter it stands for.
- "lmnmo" vs "lmnnmo" (p. 1 l. 1) - read: lmnmo, as Schmeh; checked: image, Schmeh's line-1 crop.

## Analysis (7 Dec 2026; `analyse.py`, `anneal.py`, `control.py`, `words.py`)

1. **Alphabet runs.** A run is four or more letters each 0 to 3 places further along the alphabet than the one
   before. 945 of 2,108 letters (45%) are in runs: page 1, 324 of 1,063 (30%); page 2, 621 of 1,045 (59%). Almost
   every line contains one (47 of 48; 13 start with one), e.g. p. 1 l. 1 "abcdlmnmopstvwxyzzrs", l. 8 "lmmnopqrstuvwxyzqrsab", p. 2 l. 3
   "jimnopklmopqyzhkllmnopp...nopqrstuvwyzamb". The runs skip letters (most often n, j, o, p, i, x), double them ("lmmn") and restart ("opqklm"); b to g are rare inside runs.
2. **Same-letter rows.** Most of page 2 lines 14 to 24 end in rows of one letter: i, q (written like g), h, j, y, a, m, n, o, w, r. 198
   letters are in rows of five or more; the longest is 30 a's (p. 2 l. 18).
3. **The leftovers** (1,163 letters outside runs): IC 0.0515; commonest letters e a o n m q t h i l d r s.
   A cipher system that adds runs as nulls would leave a residue with the statistics of its own ciphertext; this one
   has neither English's IC (0.066) nor a flat one (0.038).
4. **Monoalphabetic** hill-climb (en-modern 5-gram model, 8 restarts x 40,000 swaps): best -8.07 per letter
   (no frequency penalty) and -8.29 (with penalty), gibberish; English of the same length scores -5.5.
5. **Homophonic** (any of 26 symbols to any letter, with a unigram-frequency penalty, 6 restarts): best -7.37,
   decode mostly runs of e/t, no words.
6. **Matched control** (`control.py`): 1,163 letters of English letter prose written for the test,
   enciphered both ways. Same solver, same settings: mono 87% of letters right (-6.93), homophonic 94% right
   (-5.65). So the solver would have found an English substitution or homophonic text of this length.
7. **Words in clear.** come, down, meet, soon, shine, thomas occur in the leftovers; the same 44-word list hits
   0.34 times on average in 2,000 shuffles of the same letters. The list was drawn up after reading the text, so
   the figure is only indicative. Others are near-words ("favher", "dad", "colon"). No sentence forms.
7a. **Periodic polyalphabetic** (the Kane/Patterson keyed table named at vetting is a Vigenère-type system): the mean column IC is flat for periods 1 to 20, 0.050-0.053 for the whole text and for the leftovers (7 Dec 2026), where a periodic key would rise towards 0.066 at its period. A running key from English text would give an IC near 0.04 and would not produce alphabet runs. Ruled out.
8. **Nulls with plaintext** (SpideyFan, 2020): the leftovers between runs do not read as English or as an
   enciphered English text (items 3 to 7), so no message hides between nulls.
9. **Schmeh's sequential idea** (each new letter replaced by the next unused letter of the alphabet): the
   beginning "abcd" fits any sequential scheme, but the same runs restart on almost every line and on page 2 run
   into rows of one letter, which no sequential scheme produces.

## Conclusion

Not a cipher on the evidence. Nearly half of the letters are the alphabet written in order, the second page turns
into rows of single letters, and what is left carries no language under substitution or homophonic tests that solve
matched controls. A few clear English words appear, as a beginner might write between drills. The fluent heading
next to a lowercase-only body suggests that someone else may have headed the sheet, or that it was copied; this
is not checked by a palaeographer. A code of whole words in which each run stands for a word, or a meaningless
pseudo-letter, cannot be excluded in principle; nothing in the text points to either.

Utah War context: Johnston's army marched through Salt Lake City on 26 June 1858 (Alford's summary on Schmeh's
blog). Nothing in the document ties it to the war beyond its place and date.

## Remaining gaps

- Beinecke original at full resolution - blocker: needs-physical-access; the analysis rests on the blog copies
  (about 1,000 px); single letters may change, the run and row structure will not.
- Identity of the writer and of the bracket marks - blocker: needs-physical-access; paper, ink and the embossed
  stamp need the original.

## Escalation

- [x] siblings: none known; the Beinecke record is a single item, no related cipher in WA MSS S-4203 or on DECODE.
- [n/a] clear-pages: no clear copy or second page beyond the two images.
- [x] known-keys: Kane/Patterson's 1858 Bible-keyed table (vetting note), a Vigenère-type system: no period 1-20 in the IC (item 7a), and it cannot produce alphabet runs and same-letter rows.
- [x] print: Schmeh 2020 blog and comments; web searches 7 Dec 2026: no reading or other explanation.
- [n/a] key-rebuild: no key exists; monoalphabetic and homophonic solves fail while matched controls succeed.
- [n/a] retry: nothing unread to retry; the outcome is "not a cipher".
