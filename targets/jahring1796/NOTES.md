# jahring1796: an unsigned cipher note among the letters of Hofrat Jähring, Darmstadt, 1796

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (dudout), 25 Dec 2026, with Claude agents. Status: in progress (73 of 91 words sure, 80.2%; the full-size scan has not been used).

## Document

HStAD (Hessisches Staatsarchiv Darmstadt), D 4 Nr. 487/5, image 003, right page: a small sheet of 15 lines, wholly in cipher,
Latin letters and figures mixed. No clear text, date or signature on the sheet. The left page of the same image is the end
of a clear German letter signed Jähring. The date July 1796 is that of the bundle as given to us; we did not see it on the
sheet. The writer and the addressee of the note are not established. The neighbouring volume 487/4 is in targets/jahring1792.

The work was done on screen captures of the archive's viewer (note about 700 pixels wide), not on the full-size scan. The mouse pointer
lies on the captures near two signs (L03 and L11). The images are not in this folder and their terms of use were not checked.

## System

Simple substitution: every letter is moved one place forward in an alphabet without j (a to b, i to k, z to a). The vowels
also have figures: 3 = a, 5 = u, 6 = e, 7 = o, 9 = i. So a, e, i, o and u each have two signs. A stroke over a sign doubles it (mutter, kommen,
succession, alles). A large round sign standing apart (0) and a cross (+) come after words and look like separators or nulls.
Groups mostly follow the words. This is not the Porta table of jahring1792.

The last paragraph speaks about the cipher: since one letter "or in our way of writing" another occurs so often, 4 could be
used for variation. The two cited signs are n and a round o or 0. If the letters are cited as they stand, plain n is cipher o, which
is the key; if they are themselves in cipher they give m and n, which is again the key (m is written n). n is far more
frequent than m, so the first is likelier, and 4 would be a second sign for n. We do not see 4 used that way for certain: in L09
"4 a Procent" the figure 4 makes sense by itself.

## Transcription

Two model agents copied the sheet separately, without the hypothesis or each other's copy: 422 of 431 signs agree (0.979, v and
r counted as one shape). The differences were settled on the image by a third agent, which knew the hypothesis. Hashes in verification/.

## Key and test

The hypothesis of a one-letter shift came with the task. The deciding agent recognised most words by eye while comparing the copies, before
the protocol was written, held-out lines included. To limit this, the key was fitted by program on lines 1-7 only (207 signs), with a
trigram model of German, and no value was set by hand.

| hypothesis (lines 1-7) | mean log-probability per trigram |
|---|---|
| shift of one letter, alphabet without j | -2.305 |
| free one-to-one substitution, 300 random starts | -2.305, the same key |
| next best shift (none) | -4.278 |
| "constantinopolitanus" (Porta, Vigenère, Beaufort, variant), best of 320 settings | -4.781 |

Departure: a first protocol (verification/PROTOCOLE.md) let several letters share one value in the free substitution. That search
collapsed onto a few frequent letters (-2.089, no sense) and the rule would have chosen it. A second protocol
(PROTOCOLE-v2.md) corrected this after the first fit was seen and before anything was measured on lines 8-15.

One measurement on lines 8-15 (213 signs) with the frozen key, against 200 keys with shuffled values:

| measure | frozen key | best control |
|---|---|---|
| letters agreeing with the expected reading | 0.910 | 0.305 |
| letters covered by words of a German word list | 0.662 | 0.272 |
| mean log-probability per trigram | -2.546 | -4.440 |

The bar (0.85 and best control + 0.30) is passed. Limits: the reference reading was written by the agent that knew the hypothesis;
the freeze was local, so this is not a registered test under tools/holdout. After the measurement the collapsed key of the first protocol was
also run on the same lines, for information: 0.380 against 0.375, no pass.

The fit gave 3 = r and 5 = e. After the test they were changed to a and u by sense (aufgibt, auch,
Geschäft, auf, kan, wäre, Veränderung). These two values are therefore not covered by the test.

The word list is targets/becker1865/verification/lexicon_de_v1.txt. The trigram text (German novels from Project Gutenberg, 1.5 MB) is not
included; its hash is in the freeze files.

## Earlier work

Not found: no entry for 487/5 in unsolved.htm, catalogue.json, research/leads.json, targets/ or the pull requests and issues (25 Dec 2026);
two web searches gave only finding-aid entries for the Jähring letters. DECODE was not consulted (no account); Cryptiana was not read page by page.

## Remaining gaps

- L12: the abbreviation before "bezahlen" - blocker: workable; seen only on screen captures, not on the full-size scan
- L04: the blotted sign in "sein" - blocker: workable; the same
- L13: which letters are cited, and whether 4 is n or m - blocker: too-short
- c or e in L01 and L06, and the slips listed in reading.md - blocker: workable; the full-size scan could settle some of them
- The writer, the addressee and the date - blocker: not-attempted; the other images of 487/5 are not described here

## Escalation

- [ ] siblings: 487/4 is `targets/jahring1792`, another cipher; the other images of 487/5 are not described here
- [ ] clear-pages: only the left page of image 003 is described (the end of a clear letter signed Jähring)
- [x] known-keys: the key of jahring1792 (constantinopolitanus) was tried and fails
- [ ] print: two web searches only; DECODE not consulted, Cryptiana not read page by page
- [x] key-rebuild: fitted by program on lines 1-7, tested on lines 8-15
- [ ] retry: the doubtful signs on the full-size scan
