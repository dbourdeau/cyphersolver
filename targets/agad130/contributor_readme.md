# AGAD 130: a turning-grille letter on plurality and bought votes, 22 October 1766?

A leaf in French, written through a turning grille (Fleissner), in the papers of Father Betański. It reports that
Petersburg and Berlin allow majority voting only in economic matters, that the King persists in using it without
exception, and, on the verso, that votes have been bought at 500 ducats.

- **Where:** AGAD Warsaw, fonds 338, reference code 1/338/0/1/130, scans 5 (recto) and 6 (verso).
- **Scans:** https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/28223837
- **Ledger:** catalogue 1580 at https://github.com/dbourdeau/cyphersolver lists unit 130 with no decipherment noted.

## What it says

- The Courts of Petersburg and Berlin grant plurality (majority vote) only in economic cases; war and all other
  political matters need unanimity.
- The King persists in using plurality without exception; the clause on old and new taxes, the army, treaties and
  alliances is not fully understood.
- Verso, after a gap: since the 15th many votes have been bought at the rate of 500 ducats.
- Heading "22 me Octob. 17?2"; the content points to the Sejm of 1766 (1767 not excluded). Writer unknown; addressee
  probably Father Betański.

Read it: [French](reading.md), [English](translation.md).

## The cipher

A turning grille of 18 x 18 cells with 81 holes. The verso was written through one position of the grille only, so its
filled cells show where the holes are. Six marks of the verso lie outside the grille (a false start in the last
position, as far as can be seen); one hole is faint. The recto is read in the positions 0, 2, 1, 3.

## Checks

- **Pre-registered test:** the grille taken from the verso scores -2.659 per letter (French bigrams) against a maximum of
  -2.949 for 1,000 random grilles: p < 0.001. The key of letter 446 (no. 131) was tested on the same blocks and fails.
- **Reading:** 388 of 407 letters sure or probable (0.953, the pre-registered count); 50 of 81 words with no marked
  letter (0.617, the project's read bar). Read in part.
- **Reviews:** a third blind look at 67 doubtful cells, two hostile reviews by fresh AI agents, and a blind shape sheet
  answered by Brice Dudout (2 controls correct).
- **Images:** used for study only; none is in this folder.

Brice Dudout (with Claude Opus 5.5 agents), 14 Dec 2026.

## Follow-up: scans 2-3

Scans 2-3 of the same unit hold another letter with a cipher block of 38 rows of 17 cells: a 17 x 17 turning grille.
Its key was recovered on sister letter no. 129, which has three grids of the same kind and a period decipherment, then
frozen and tested on 130 (p < 0.001 against 1,000 random grilles).

- Repnin and Benoît asked the King, in a private audience, to undo the Constitution of [17]6[4] on plurality and to
  annul the confederation, threatening a public declaration and a re-confederation.
- The King refuses his ministers; the Austrian General is believed to flatter him.
- Repnin gave a "republican" dinner attended by "our whole party"; the writer awaits Mokronowski.
- Read in part: 0.955 of letters (sure + probable), 0.637 of words by the read bar.

**Checks:** `python3 s2-3_decode.py --check` reproduces `s2-3_decryption.txt` and checks that the 72 holes cover every
cell but the centre once.
