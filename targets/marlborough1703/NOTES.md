# Duke of Marlborough to Count Sinzendorff, 30 November 1703 (cat. 13089)

**Status:** read by the short-text floor (4 cipher words: 3 exact, 1 with a supplied letter, `l'ar[m]ée`; all 30 cipher groups decoded; 9 of 14 distinct codes occur at least twice = 25/30 tokens; the 5 codes that occur once are `probable`).

**Not a first break.** Daniel Bourdeau (23 December 2026) recovered this key and noted a draft reading in `research/hunt_2026-12-23/print_runs2/held.json`. The work in this folder was done without it.

## Source
- **Document:** John Churchill, Duke of Marlborough (St. James's), to Count Philipp Ludwig Wenzel von Sinzendorff (Vienna), 30 November 1703 (O.S.).
- **Printed edition:** George Murray (ed.), *The Letters and Dispatches of John Churchill, First Duke of Marlborough, from 1702 to 1712*, Vol. I (London: John Murray, 1845), p. 214.
- **Digital scan:** Internet Archive, `lettersanddispa02marlgoog`, leaf 248 (`https://archive.org/details/lettersanddispa02marlgoog/page/n248/mode/1up`).
- **Catalogue:** Cyphersolver catalogue `#13089`. No prior decipherment is printed in Murray (1845) or known in DECODE / prior literature.

## Ciphertext (30 groups in 4 passages)
Verified visually against the high-resolution scan of p. 214:
1. **P1 (6 groups):** `J'attends 15, 24, 38, 26, 36, 23, pour vous apprendre le succès de sa négociation`
2. **P2 (9 groups):** `On n'en dira pas le moindre mot à 10, 35, 39, 24, 23, 15, 37, 39, 14, jusques à ce que vous le trouviez à propos.`
3. **P3 (10 groups):** `Je vous suis bien obligé de ce que vous avez fait à la Haye par rapport au 25, 32, 36, 26, 31, 36, 32, 36, 26, 24,`
4. **P4 (5 groups):** `de 37, 39, 35, 36, 36.`

## Cryptanalysis and Key Structure
The 30 groups use 14 distinct two-digit numbers (`10, 14, 15, 23, 24, 25, 26, 31, 32, 35, 36, 37, 38, 39`):
- **P3** (`25, 32, 36, 26, 31, 36, 32, 36, 26, 24`) exhibits a striking internal 3-group repeat `[32, 36, 26]` separated by `31, 36`, ending in `24`, immediately following `par rapport au` and preceding `de 37, 39, 35, 36, 36`. Assigning `25=com, 32=m, 36=e, 26=n, 31=d, 24=t` yields `commendement` (Marlborough's 18th-century French spelling of *commandement*).
- **P1** (`15, 24, 38, 26, 36, 23`) immediately shares `24=t, 26=n, 36=e`, giving `_ t _ n e _` = **Stepney** (`15=s, 38=ep, 23=i/y`), George Stepney, the English envoy to Vienna whose diplomatic negotiation Marlborough awaits.
- **P2** (`10, 35, 39, 24, 23, 15, 37, 39, 14`) shares `24=t, 23=i, 15=s` at positions 4–6 and repeats `39` at positions 3 and 8, uniquely matching **Wratislau** (`10=w, 35=r, 39=a, 24=t, 23=i, 15=s, 37=l, 39=a, 14=u`), Count Johann Wenzel Wratislaw, the Imperial envoy in London.
- **P4** (`37, 39, 35, 36, 36`) is now 100% determined by already-confirmed letters (`37=l, 39=a, 35=r, 36=e, 36=e`), mechanically yielding `laree` = **l'ar[m]ée** (*the army*), with a single `m` (`32`) dropped in the 1845 print (or original encipherment).

### Key confirmation breakdown
- **Confirmed (2+ occurrences, 9/14 codes, 25/30 tokens = 83.3%):** `15=s`, `23=i`, `24=t`, `26=n`, `32=m`, `35=r`, `36=e`, `37=l`, `39=a`.
- **Probable (single occurrence, 5/14 codes, 5/30 tokens = 16.7%):** `10=w`, `14=u`, `25=com`, `31=d`, `38=ep`.
- Counting all codes (confirmed + probable): 30/30 tokens (100.0%) decoded, 4/4 cipher words read (2 exact, 1 i/y, 1 marked `[m]`, 0 unmarked).
- Counting strictly confirmed multi-occurrence codes only: 25/30 tokens (83.3%) cross-confirmed across independent words.

## Verification
- **Key replay (`docs/_replay.py`):** 4/4 cipher words accounted for (2 exact, 1 i/y `Stepney`, 1 marked `l'ar[m]ée`, 0 unmarked = 0.0%).
- **Statistical null control (`control.py`):** 10,000 random value-permutation trials over the exact multiset of 14 plaintext values produce a French bigram score separation of z = 3.13 with 2/10,000 exceedances (p = 0.0003).
- **Historical consistency:** Independently confirmed by the November 1703 diplomatic context (Stepney's mission, Wratislaw in London, Sinzendorff's negotiations at The Hague on the command of the Allied army prior to the 1704 Blenheim campaign).

## Transcription doubts

- `36 36` (P4, end) - read: 36 36; checked: image, decode; the print has *laree* with no 32 (m), so the missing letter is in the print or in the letter itself.
