# Letter to Barbara Sanguszkowa (?) about an audience in Potsdam, catalogue 445 (DECODE R7531)

Status: read in part, open avenues (90 of 100 cipher words read, measured; key recovered from the ciphertext alone
by Jakub Frąckiewicz, issue #2710).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Documents and credits

- Kraków, Archiwum Narodowe w Krakowie, Archiwum Sanguszków (ASang), teka 406/1. DECODE
  [R7531](https://de-crypt.org/decrypt-web/RecordsView/7531): three images (P1-P3; the record says 4 pages),
  status N/A, cipher type unknown, cleartext Polish, sender "Jakubowski? Wojciech", receiver "Sanguszkowa Barbara",
  dates 1600-1799, no decryption file. [Catalogue 445](https://cyphersolver.com/solve/445.html) (Polish archives
  sweep, Oct 2026; frame check 30 Oct, vetting 2 Nov 2026).
- P1 is headed "x Barbara" (underlined) with a mark like "1" beside it; the right page of P3 is headed "2". P3 is a spread with two columns; P2 has four inked lines of cipher, the
  rest is show-through from P1 (DECODE's catalogue line "about 7 lines" counted the show-through).
- Undated. The text names Potsdam, "Sansusy" (Sanssouci) and the first minister "Graffa de Finkenstein"; Karl
  Wilhelm Finck von Finckenstein became Prussian cabinet minister in 1749 (Deutsche Biographie, cited by the
  contributor), so the letter is after 1749. If the addressee is Barbara Sanguszkowa (1718-1791), it is before 1791.
  The king is not named. Sender and place of writing are open.
- **Credit.** Jakub Frąckiewicz (GitHub KubaFracek): transcription, key recovered from the ciphertext alone, reading
  and English translation, with OpenAI Codex (GPT-6) and earlier GPT-6.2-Sol transcription passes; one AI-assisted
  submission, no independent human check claimed (issue #2710, 18 Dec 2026; work notice #2709). This project
  replayed and counted the result and checked parts of the images (PR review of #2710, 18 Dec 2026).
- No finder credit: R7531 was in DECODE (uploaded by the archive, 2023) before the catalogue lead (issue #969 rule).

## Cipher and key

Two-digit homophonic substitution in a continuous digit stream, paired across line ends, with short clear Polish
phrases written in the stream. 47 pair types: 31 letter types for 23 letters, 16 null types. 770 pairs: 520 letters,
250 nulls (32%). Key in [key.tsv](key.tsv), as posted:

a 69 82 · b 48 · c 24 · d 90 · e 35 77 74 · f 59 · g 64 · h 96 · i 16 44 · k 87 · l 37 70 · m 98 · n 52 ·
o 15 28 26 · p 60 · r 55 · s 12 · t 88 · u 51 58 · w 20 · x 92 · y 49 · z 66 · nulls 10 14 18 22 33 36 40 46 54 61
67 76 83 85 89 99.

How it was found (contributor's account): annealing over the initial alignment (773 slots) under a Polish 4-gram
model (corpus: Wolne Lektury, Sienkiewicz, Pasek), the 43 complete types occurring three times or more variable;
ten starts x 80,000 steps for each of two letter rewards (3.15, 3.8); seeds 467/468 gave the same best key at 3.15.
Then six manual changes (49 a->y, 99 i->null, 58 o->u, 54 w->null, **59 n->f**, 92 r->x; x was not in the search
alphabet) and the singletons 26, 36, 74, 96 set in context. **59 = f is set from context**: it gives the two f's of
"graffa" and the F of "Finkenstein", so the name is partly fitted to the context. Controls by the contributor:
synthetic 773/773; slot shuffle -72.53 against 321.90; P3-only refit 29 of 37 types the same (a sensitivity check,
not a blind test).

Method: key recovered from ciphertext-only. The search saw digits only; the clear inserts helped interpretation and
the context-fitted values afterwards.

## Files

- [transcription.tsv](transcription.tsv): the 64 lines (line, initial, annotated). Annotated marks: {clear words},
  [d] a conjectured or restored digit, (d) a stray digit kept as "?". 1.19's clear words are "do prestania" as written
  (the contributor's annotated column had "do przesłania?", his reading; kept in the reading only).
  [transcription_contributed.tsv](transcription_contributed.tsv) is his table as posted, with groups, carry and output.
- [decode.py](decode.py): `python -I decode.py --check` writes [decryption.txt](decryption.txt) and gives 770 pairs,
  520 letters, 250 nulls, 0 unkeyed, 3 stray digits, 64/64 lines as posted.
- [segmentation.md](segmentation.md): the key output segmented into words, holes marked, the word count and the
  notes on the reading. [reading.md](reading.md): the lightly modernised Polish. [translation.md](translation.md):
  English. [replay.py](replay.py) for `docs/_replay.py` (against segmentation.md): 100 of 100 words exact.
- [validation.tsv](validation.tsv) from [mk_validation.py](mk_validation.py), for `docs/_validate.py`.

## Reading

Order: P3 left (3.1-3.18), P3 right (3.101-3.120), P1 (1.1-1.22), P2 (2.1-2.4). The writer avoided a full
explanation and would rather write to the king than go through a minister. The king is taking the waters at Sansusy
and will not be seen; he asked for the letter to be sent, and the writer gave it to the minister; no decision yet. At
Potsdam no one sees the king; having secured an audience with the first minister Graffa de Finkenstein, the writer
gave him a copy of the letter to the king; the minister asks for the letter itself "do prestania" (the contributor's
reading: *do przesłania*, for forwarding), but the writer keeps for himself the good fortune [of handing it to the
king]. P2: "nie wiem, co się zyska" (I do not know what will be gained).

Count (read bar, strict; [segmentation.md](segmentation.md)): 100 cipher words (P3 left 24, P3 right 33, P1 38, P2 5), 10 holes,
90 read (90.0%). The PR review counted 101 and about 91; the difference is one word of segmentation in P1 ("leczem"
taken as one word here). Lenient (repairs counted): 95 of 100.

Language: lm.best_language on the 520 letters, pl-1790 -2.401, pl-modern -2.583, de-1740s -4.274, la-letters
-4.326, fr-1600-letters -4.624 (PR review).

Key evidence from outside the read text: the clear words, which the search never saw, are joined grammatically by
the cipher output at eight places (*Jeżeli nie {będę} szczęśliwym mówić*, *czas audyencyi {upewniwszy}*,
*listu {do} krola*, *{żąda abym y sam} list na rence iego oddal*, *leczem odpowiedzial {że chce sobie zachować}
szczenscie*, and others); Potsdam, Sansusy and Finkenstein fit the Prussian court (Finkenstein partly fitted).

Statistical validation here (`docs/_validate.py`, pl-1790, order 4; validation.tsv, 770 pairs, 47 types): reading
-2.401 per letter; random keys -5.415 (max -4.773, z 10.8); key annealed onto shuffled ciphertext -3.774 at best
(mean -3.866, z 23.3); annealer on the real text from random keys -2.808. Verdict: pass.

## Transcription doubts

- 8 at 3.14 (P3 left) - read: conjectured, "66 [8]8" for *acz to wie(nkszey)*; checked: image, decode; on P3 the digits after 18 at the end of the row are partly blotted (looked at 18 Dec 2026), so the 8 stays a guess and *to* a hole.
- first digit before 2 at 1.4 (P1) - read: [5], giving *od nikogo*; checked: image, decode; the PR review saw an overwritten sixth digit that looks like 5 under the blot; plausible, kept as a hole (*od*).
- digits after 69 at 1.6 (P1) - read: two 5s under the blot, *darmo tam*; checked: image, decode; a 5 stroke shows under the blot (PR review); kept as holes (*darmo*, *tam*).
- stray 1 at 1.13 (P1) - read: removed, "35 5(1)2" for *audyencyi*; checked: image, decode; the 1 is plainly written between 5 and 2 (looked at 18 Dec 2026), so it is the writer's slip or a misplaced digit; *audyencyi* stays a hole.
- loose 1 at the end of 3.120 and 4 at the start of 2.1 - read: stray digits, "?"; checked: image, decode; P2's first line agrees with the transcription (PR review); the 3.120 digit was not enlarged here; left unjoined.
- clear words at 1.8 - read: "Tu przybywszy y"; checked: image, decode; the PR review agrees on the page, and the cipher joins them (*bawilem*, *u pierwszego*); not counted.
- clear words at 1.19 - read: "do prestania" as written; checked: image, decode, transcription; the PR review and the vetting of 2 Nov 2026 read it so; "do przesłania" is the contributor's reading, not counted.
- P2 lines 2.1-2.4 - read: as transcribed; checked: image, decode; digit by digit in the PR review, all agree (8 with an open top, 7 as a small hook).

## Remaining gaps

- iasnegy (3.2) - blocker: workable; not a word (jasnej?); 64 is g elsewhere; image recheck, asked of the contributor
- to (3.14) - blocker: workable; rests on a conjectured 8; image recheck of the 3.14-3.15 join
- wd (3.111) - blocker: workable; not a word (od?); image recheck, asked of the contributor
- od (1.4) - blocker: workable; conjectured 5 under an overwritten digit; image enhancement
- darmo, tam (1.6) - blocker: workable; second 5 under the blot; image enhancement
- saie (1.7) - blocker: workable; not a word (się?); image recheck, asked of the contributor
- minista (1.9-1.10) - blocker: workable; not a word (ministra); image recheck, asked of the contributor
- audyencyi (1.13) - blocker: workable; read only with a stray 1 removed; image recheck
- kopio (1.14) - blocker: workable; not a word (kopią?); image recheck, asked of the contributor
- joins at 3.120 (loose 1), 2.1 (unmatched 4), P1/P2, and the page order (P1 marked like "1", P3 right "2") - blocker: workable; page order and loose digits on the image
- full digit audit of P1 and P3 - blocker: workable; only P2 and P1 1.4-1.6 checked digit by digit here
- sender, date, place - blocker: workable; DECODE's "Jakubowski?" unconfirmed; Wojciech Jakubowski's ciphered
  letters in AGAD (1/338/0/1/1196, 1/11/0/-/394, named in research/chrome_pass_2026-11/prior_a.json) not compared

## Escalation

- [x] siblings: sanguszko444 (R7532/R7533, teka 408/17) is a dotted letter-and-number system with another table;
  the other Sanguszko records in the repository (asang1662 composite groups, potocka1714, mniszech1714) are other
  systems; no other teka 406 record appears in the repository's DECODE sweep files (research/polish_archives)
- [x] clear-pages: none; the leaves carry only the cipher with clear inserts; no decipherment on DECODE
- [x] known-keys: R7515 (ASang 163/19, numerical homophonic table, a = 5/10/15 by the earlier notes) conflicts
  with this key (15 = o, 10 = null here); R7460/R7461 are sign alphabets; sanguszko444's table is letters and numbers
- [x] print: DECODE, Tomokiyo's unsolved page and Lasry's GL.htm (local copies, no Polish item), two Polish web
  searches (18 Dec 2026), the contributor's searches: no edition or decipherment found
- [ ] key-rebuild: refit with the singletons and 59 frozen out, to test whether f, h and the singletons hold
- [ ] retry: rerun the five non-words after an image recheck of their pairs

## Open avenues

- Page order: P1 carries a mark like "1" and the right page of P3 a "2" (looked at 18 Dec 2026, not checked further). If that is the writer's order, P1's last clear word {ze} would run into P3 right's *krol piie wody* ("że król pije wody"); the contributor's order (P3 left, P3 right, P1, P2) is kept here. Recheck the order on the images.
- Image recheck of the nine hole words and the joins (pairs listed above); the contributor was asked on 18 Dec 2026
  for 3.2, 3.111, 1.7, 1.10, 1.14 and whether 64 in *iasnegy* could be a null.
- A blind second transcription of P1 and P3 against the posted one.
- A refit leaving out 59 and the singletons, to see whether *Finkenstein* comes out without the context value.
- Compare Wojciech Jakubowski's ciphered letters in AGAD (with tables, 1759-69, per the chrome-pass lead) for the
  sender and possibly the same key.

## Prior art

None found (see profile `conditions.prior_solution`). Checked 18 Dec 2026: DECODE R7531 record; catalogue prior_art
(26 Oct, 2 Nov 2026); local Tomokiyo and Lasry copies; repository grep for R7531 (sweep files only); web searches
for teka 406, Jakubowski, Sanguszkowa, Potsdam, Finckenstein.
