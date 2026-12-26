# A dispatch of Van Spaen in the 1806 volume (Nationaal Archief, 2.01.08 inv. 247, view 549)

**Superseded the same day: see `n46/NOTES.md`.** With 5,000 px images, view 549 is the last page of N° 46 of 13 December 1806; the pasted slip is the last leaf of its period clear copy. The 900 px test below stands as recorded.

Status: in progress. **Nothing is read.** Made by a Claude Sonnet 5.6 agent for Brice Dudout, 26 December 2026; no person has checked it.

## The page

https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/247

View 549: the end of a dispatch signed G. C. de Spaen, seven lines of marked numbers on the right page, one faint line partly hidden at the top left, a French closing formula and a pasted slip in French about the troops in Bohemia. No date and no decipherment on the view. The views next to it were not opened.

## Test (frozen before transcription, one run)

`PROTOCOL.md`, `test.py` and then `groups.txt` were hashed on our machine (no third-party time stamp). 125 groups, one reader, one 900 px image.

| key | groups with number and mark in the key | 10,000 random tables, mean / max | marks permuted, mean / max | outcome |
|---|---:|---:|---:|---|
| spaen1807, 93 codes (French, 1807) | 7 | 1.97 / 10 | 4.31 / 12 | **not passed** |
| vanhaeften1798 v5, sure values (Dutch) | 23 | 23.42 / 41 | 23.86 / 38 | **not passed** |

## What points to the 1807 code, without establishing it

Numbers without their marks: 28 of 125 are numbers of the 1807 table. The secondary count of the protocol (descriptive only) had a maximum of 26 over 10,000 random sets. A second control, written **after** the result (`posthoc.py`), shuffles the digits of this page among its groups: mean 13.53, maximum 27, none of 10,000 reaches 28. The same count for the Dutch table is at chance (88, random maximum 101).

So the numbers of this page are probably drawn from the code of 1807, and the marks as copied here are not reliable enough to show it: exact matches (7) are hardly above what permuted marks give (4.3). This is a reading of the cause, not a measure of it. No word is claimed; `decoded.txt` is the literal output of the key and is not a reading.

## Not done, and next step

A larger image of view 549 and of the views before it (start of the dispatch, and a clear copy or decipherment if one is filed there). Then two independent readers for the marks, and the same test under a new protocol. Priority was checked only in this repository (main and local branches) on 26 December 2026; DECODE and open pull requests were not consulted. No image is included; the rights statement of this scan was not checked.

## Files

`PROTOCOL.md`, `FREEZE-1.txt`, `groups.txt`, `FREEZE-2.txt`, `test.py`, `result.txt`, `posthoc.py`, `posthoc.txt`, `decoded.txt`. Run the scripts from this folder.
