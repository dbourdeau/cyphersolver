# TAMIS v0.1 — visual first pass for finding cipher pages in digitised volumes

TAMIS (from the French *tamis*, "sieve"; blind sorting on thumbnails) is a cheap first pass over long digitised archive volumes, often hundreds of images each. It finds the pages that hold cipher, so that a human or a deciphering pipeline looks only at those. It needs only the volume's images and a vision-capable model.

It is the first, visual stage before any transcription or deciphering work in a sweep (see [`research/SWEEP.md`](../../SWEEP.md)).

## Stages

1. **Crible (sieve)**, run with `tamis_planches.py` and `CONSIGNE-CRIBLE.txt`. The script builds contact sheets of 48 numbered thumbnails per volume. A model reads each sheet blind and marks a cell H (cipher clearly visible) or L (possible: dense, dark or unusual page).
2. **Loupe (magnifier)**, run with `tamis_loupe.py` and `CONSIGNE-LOUPE.txt`. The flagged pages are shown 4 per sheet at higher resolution. Each page gets a verdict: C (cipher), G (cipher glossed with its plaintext), K (key or nomenclator), N (numbers that are not cipher) or P (plaintext).
   - The Loupe looks at the H pages.
   - It also looks at **all L pages** when the volume has no H, or as soon as the Loupe confirms cipher in the volume. Short cipher passages by the same hand often show up only as L.
3. **Check.** A person looks at every C, G or K page at full resolution before reporting it. A recurring false alarm is an address or endorsement panel with text from the back of the page showing through, rotated.

## Use

```
python3 tamis_planches.py <image_folder> <sheet_folder> 48
#   then run the model on sheet_folder/planche_XX.jpg with CONSIGNE-CRIBLE.txt
#   (at most about 20 sheets per run); results go to crible_sonnet.tsv
python3 tamis_loupe.py <sheet_folder> <image_folder> [--queue queue.tsv] [--avec-L]
#   then run the model on sheet_folder/loupe/planche_XX.jpg with CONSIGNE-LOUPE.txt
```

Python 3 with Pillow and NumPy is required. Files are read and written as UTF-8. Blank-looking pages are not discarded: they go on separate check sheets (`vides_XX.jpg`, sheet `V<n>` in `index.tsv`) to be looked at too. The Crible answers file `crible_sonnet.tsv` has four tab-separated columns, `planche`, `case`, `vue`, `H|L` (a fifth column is ignored); the Loupe stops if a view does not match its cell. Be gentle with archive servers: one request every few seconds, and stop at the first 403 or 429.

## Limitations

1. **Results are valid for TAMIS v0.1 only.** Every result belongs to the TAMIS version that produced it. Later versions will add checks and catch more cipher, so a volume where nothing was found may be swept again and change status. Always record the version with a result.
2. **TAMIS judges page layout on a thumbnail.** It found letters fully or largely in cipher, cipher tables and keys in the field test below, but no miss rate by type of piece has been measured (the field test gives only the totals). It is **not suited to very short cipher passages inside a plaintext letter** (a few words or lines), which are usually missed. In the field test below, all 5 known pieces it missed were of this kind.
3. **"Nothing found by TAMIS vX" does not mean "no cipher in this volume".**

## Field test (1–2 Dec 2026, status at 2 Dec 23:00)

TAMIS was run end to end on 53 target volumes (≈ 32,300 page views) and 12 witness volumes with no cipher (≈ 3,600 views).

- 24 of the 53 target volumes (45 %) yielded at least one cipher piece that was new to us; 15 more contained only already-known pieces, used as recall checks; 14 gave nothing. Leaving out the volumes chosen because they held a known piece, 24 of 38 (63 %).
- The first pass keeps about 10 % of views for a closer look.
- False positives on witness volumes: 7 flagged views out of ≈ 3,600 (0.2 %). Not stated by the author: whether this is counted after the Loupe, and how the witness volumes are known to hold no cipher.
- Recall on known pieces: 6 of 11 found. All 5 misses are short cipher inside a plain-text page (isolated cipher words, a single line, a key strip, or inline number groups in a letter), which are not visible at thumbnail size. Reading such volumes page by page at about 1,100 px finds them, at a much higher cost.
- "New" means not in the cyphersolver catalogue, `research/leads.json` nor our files. In at least 7 of these volumes the new cipher carries a contemporary interlinear decipherment, so it is uncatalogued rather than unread.
- The volumes were chosen where cipher was expected, so the 45 % is not a rate for random volumes.

## Open items (maintainer review, round 12, 5 Dec 2026)

The code was corrected in review (short pages kept on check sheets, last number of the file name as the view with the file name as key, sheet size rounded up, Crible answers read from column 4 and checked against the cell, crop guarded on bright pages, UTF-8, `--pas-de-coupe` with a sheet size, download with a time limit to a temporary file). The field-test figures above are the author's own and are **not checked by us**; they cannot be, for want of the following, still to come from the author:

- a table of the 53 target volumes and 12 witness volumes (shelfmark, number of views, result; unpublished finds may stay out);
- found and missed counts by type of piece for the 11 known pieces;
- the stage at which the 0.2 % is counted, and how the witness volumes are known to have no cipher.
