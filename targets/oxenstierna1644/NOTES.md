# oxenstierna1644: Axel Oxenstierna to his son Johan, Stockholm, 7/17 June 1644 (APW II C 1 no. 182; catalogue 11833)

Status: decoded, not read (6 of 13 cipher words sure, 46.2%; the manuscript and Gjörwell's edition are still to be compared). The two cipher runs that the editors of the Acta Pacis Westphalicae left unread, noting that the Stockholm keys fail, are in the letter table of `spens1626` and `rusdorff1625` with every number lowered by 5. The second run ends in plain Latin: *cuius ingenium mihi est notum*, "whose nature is known to me".

Contributed by Brice Dudout (L'Europe chiffrée), 22 Dec 2026, with Claude Opus 5.6 agents. The letter table is Viktor Kvant's (`spens1626`) and George Lasry's (`rusdorff1625`); only the shift and its use here are new.

## Document

Riksarkivet, Stockholm, Oxenstiernska samlingen, A. Ox. Slg. B II, printed in Acta Pacis Westphalicae II C 1, no. 182, p. 251 (APW digital, https://apw.digitale-sammlungen.de/search/display.html?mode=comfort&id=bsb00056722_00283_dok0182). A Swedish letter with two runs of numbers, 10 and 39 groups. We worked from the print only.

## Key

Letters: 24 places repeated three times, 11-34, 35-58, 59-82. In `spens1626` the same order starts at 16. Place by place:

    11 a  12 g  13 n  14 t  15 b  16 h  17 o  18 u  19 c  20 i  21 p  22 -
    23 d  24 k? 25 q  26 x  27 e  28 l  29 r  30 -  31 f  32 m  33 s  34 -

22, 30 and 34 are empty in Kvant's table (w?, y?, z? in Lasry's). 84 and 85 fall just after the letters; in this Swedish text they may be ä and ö. `key.tsv` has every code with its basis.

## Test

`verification/PROTOCOL.md` was written and hashed before the run (hash kept on our machine only). Every key table of this repository with enough one or two digit letter values (469 tables, 5,606 table-and-shift pairs) was tried on both runs.

- The best margin over shuffled keys came at a shift of 5, for three tables that are copies of the same letter order: `rakoczi1632`, `spens1626` and `rakoczi1632b`. In the raw score, long word codes of other tables score higher; they give no sentence.
- `spens1626` at shift 5 scores 0.492; its next best shift gives 0.214.
- Control that keeps the period of 24 and shuffles only the letters: 0 of 20,000 reach the real score (best 0.378). On the last 25 groups alone: 0.964 of the letters fall in Latin words, against 0.568 at best.
- With 5,606 tries a chance hit was expected, and the protocol asked for words of one language in both runs. That is met only in part: the first run gives Swedish *draga*, the second Latin inside a Swedish sentence. The weight rests on the Latin clause: 25 letters in a row, no letter changed.

`screen.py` and `control.py` are the scripts as run, with local paths replaced by `./`.

## Transcription doubts

- `1152` and `3540` - read: as printed; checked: decode; four digits where all other groups have two or three. Perhaps two groups each (11 52, 35 40).
- `38 38` - read: as printed; checked: decode; gives a double t after *störs*.
- `84`, `85` - read: as printed; checked: decode; outside the letter table.

## Prior work

Catalogue 11833 (vetted 21 Dec 2026: no solution found in DECODE, Cryptiana or Lasry's results). Searched again on 22 Dec 2026: issues and pull requests of this repository ("Johan Oxenstierna", "11833", "Acta Pacis") and `targets/`: nothing on this letter. One web search the same day found no reading either; DECODE, Cryptiana and HCPortal were not searched again. The older Gjörwell edition, pp. 129-134, cited by APW, was not opened and may have a reading.

`oxenstierna1635` (PR #3130), `oxenstierna1633` and `salvius1635` were tried first and give nothing.

## Remaining gaps

- 1152, 169, 203, 3540 - blocker: open-codes (other letters of Axel to Johan Oxenstierna in this key may gloss them).
- 24, 84, 85 - blocker: too-short (one case each).
- The manuscript - blocker: workable (not looked at; the print may have run groups together).
- Gjörwell's edition - blocker: not-attempted.

## Escalation

- [x] known-keys: all numeric key tables of this repository screened
- [ ] siblings: other letters between Axel and Johan Oxenstierna, 1643-1647, not searched for cipher
- [ ] print: Gjörwell not opened
- [ ] clear-pages: none known
