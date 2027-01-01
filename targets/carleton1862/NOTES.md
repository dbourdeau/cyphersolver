# carleton1862: Brig. Gen. James H. Carleton to Brig. Gen. Joseph R. West, Santa Fe, 16 December 1862 (NARA RG 107, M492 roll 24, Exhibit C)

Status: read in part (19 of 22 cipher words, 86.4%, and 89 of 92 cipher letters, 96.7%, from image-allowed shapes under the Caesar +1 key, with 3 single-letter fair-copy clerk slips `of`, `ovtjoftt`, `Bucvsh` counted as holes; strict ink-preferred shapes alone give 17 of 22 words, 77.3%, and 87 of 92 letters, 94.6%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

National Archives (US), Record Group 107, Microfilm Publication M492 (*Letters Received by the Secretary of War, Irregular Series, 1861-1866*), roll 24, NAID 450684326, frames 0094-0095. Public domain scans retrieved from `catalog.archives.gov`; linked in `sources.tsv` and not included here.

The document is Exhibit `C`, enclosed in Brig. Gen. James H. Carleton's letter of 23 February 1863 to Adj. Gen. Lorenzo Thomas reporting Maj. David Fergusson's intelligence mission to Chihuahua, Mexico. The War Department clerk's fair copy bears the heading `Head Quarters Department of New Mexico / Santa Fe, N.M. December 16. 1863.` (an obvious clerk slip for 1862, since the enclosing packet is dated 23 February 1863 and West carried out the instructions on 3 January 1863). Two passages of the confidential letter are enciphered in plain sight:

1. Nineteen words immediately after the clear clause `the use of the cipher:` (Passage 1, 77 cipher letters).
2. Three underlined words in the closing warning after `Be on your guard against` and `also against` (Passage 2, 15 cipher letters).

## The key and method

Pure ciphertext-only recovery. Each plaintext letter is shifted forward by one position in the 26-letter English alphabet (`a -> b`, ..., `z -> a`; decoding shifts `-1`, `key.tsv`). Twenty-one distinct cipher letters appear across the 92 cipher letters; all 26 positions are fixed by the uniform shift.

Worked example (Passage 1, opening five words): shifting each cipher letter back by one position (`-1`) turns `Uif` -> `The` (`U->T`, `i->h`, `f->e`), `tqjft` -> `spies`, `jo` -> `in`, `Tbo` -> `San`, `Boupojp` -> `Antonio`.

`python3 decode.py --check` applies `key.tsv` mechanically to `transcription.txt` and reproduces `decryption.txt`. `python3 control.py` scores the mechanical decode with the repository's general English character language model (`lang/lm.py`, `en-modern`, order 5 with spaces) against all 25 wrong Caesar shifts (real `-2.3519` per char vs max wrong shift `-7.9535`, 0/25 beats) and 1,000 random monoalphabetic permutations (mean `-9.1791`, sd `0.5804`, `z = 11.76`, 0/1000 beats).

## What it says

Passage 1 warns West about prospective intelligence contacts in Confederate-held San Antonio, Texas:

> The spies in San Antonio will [be] a delicate [business] to handle: They may play off at our expense.

Passage 2 warns West against two named individuals:

> Be on your guard against old Rhotan :- also against [Amburg].

Both passages align directly with Brig. Gen. Joseph R. West's follow-up correspondence to Maj. David Fergusson at Mesilla on 3 January 1863 (*Official Records*, ser. 1, vol. 15, pp. 634-635):

- West's verbal instructions (p. 635) direct Fergusson *"To make, if practicable, an arrangement with persons connected with San Antonio, Tex., or residing at that point, to communicate intelligence of military movements on the part of the Texans."*
- West's accompanying letter of the same day (p. 634) transmits Carleton's warning *"referring to the suspicion of fraud in the alleged ownership of a certain steam engine by Elsberg and Amberg, of Santa Fe"* (the Santa Fe mercantile partners Gustave Elsberg and Jacob Amberg, whom Carleton placed under oath-of-allegiance restrictions on 15 December 1862, the day before this letter).
- The person named `old Rhotan` (`pme Sipubo`) has not been identified in the *Official Records* volumes searched.

## Transcription doubts

Two separate visual transcriptions were made from enlarged grayscale crops of frame 0094; the second reader worked blind, without knowledge of the key or context, and listed every letterform allowed by the ink (`work/readers.tsv`). At 2x native zoom, `fygfotf` Pos 3 and heavily re-inked `tgjft` Pos 2 show the same leftward-curving lower hook seen in `pgg` (whereas `q` in `qmbz` has a straight slanted descender with no hook), so both may be additional Washington fair-copy `g`-for-`q` slips rather than identical letterforms. Counting from the ink's preferred shapes alone gives **17 of 22 words (77.3%) / 87 of 92 letters (94.6%)**; resolving those two blind-listed `{g, q}` shapes under the shift established by the other 17 words gives the main count of **19 of 22 words (86.4%) / 89 of 92 letters (96.7%)** (3 clerk-slip holes: `of`, `ovtjoftt`, `Bucvsh`).

- Passage 1, Word 2 Pos 2 (`tqjft`) - read: `q` (`spies`); blind reader preferred `g` with `q, y, p, j` as visual alternatives; 2x native zoom shows a leftward-curving lower hook in the blotted ink (like `g` in `pgg`, vs straight slanted stem of `q` in `qmbz`); checked: image, decode, transcription
- Passage 1, Word 19 Pos 3 (`fyqfotf`) - read: `q` (`expense`); blind reader preferred `g` with `q` as visual alternative; 2x native zoom shows the same leftward-curving lower hook as `g` in `pgg` (possible clerk `g`-for-`q` slip); checked: image, decode, transcription
- Passage 1, Words 2-4 (`tqjft jo Tbo`) - read: `tqjft jo Tbo` (`spies in San`); heavily re-inked over a smudge, with blind visual alternatives `T/I/F/J`, `b/6/h/k/l/d`, and `o/a/e/c`; checked: image, decode, transcription
- Passage 1, Word 10 Pos 2 (`ovtjoftt`) - read: `v` (`ovtjoftt` -> `[business]`); first reader had `r`, blind reader identified `v` (with `r, u` as cursive alternatives), matching `v` in `pvs` and `Bucvsh`; checked: image, decode, transcription

## Remaining gaps

- **Three single-letter clerk copyist slips in the War Department fair copy (`of` for `cf` -> `[be]`, `ovtjoftt` for `cvtjoftt` -> `[business]`, `Bucvsh` for `Bncvsh` -> `[Amburg]`), plus two curved `g`-hook forms (`tgjft`, `fygfotf`)** (blocker: needs-physical-access). The surviving witness is a Washington clerk's fair copy (M492 roll 24, frame 0094) that twice misread Carleton's lowercase `c` as `o`, once misread `n` as `u`, and appears to draw a curved `g`-hook in `tgjft` and `fygfotf`. Locating Carleton's original sent letter to Gen. West (or Department of New Mexico letterbook draft) in NARA RG 393 would settle whether these letters were miscopied by the clerk or written that way by Carleton.
- **Identification of `old Rhotan` (`pme Sipubo`)** (blocker: needs-physical-access). All six letters of `Sipubo` are crisp on frame 0094 and decode mechanically to `Rhotan`, but the individual was not found in *Official Records* ser. 1 vol. 15 or vol. 50 pt 2. Departmental provost-marshal or Santa Fe correspondence in NARA RG 393 would be needed to identify him.

## Escalation

- [x] siblings — checked adjacent frames of Exhibit C and the enclosing 23 February 1863 packet in NARA M492 roll 24 (frames 0094-0095 and Exhibit D); no second copy or sibling enciphered text of Exhibit C is filed there.
- [x] clear-pages — inspected the full text of frames 0094-0095; clear text surrounds both cipher passages, with no interlinear, marginal, or appended decipherment.
- [x] known-keys — checked all 26 Caesar shifts and contemporary War Department cipher conventions; the uniform Caesar +1 shift is established directly by the 17 uncontested cipher words.
- [x] print — searched *Official Records* ser. 1 vol. 15 (pp. 634-635, 681-687 print related exhibits and West's 3 Jan 1863 instructions while omitting Exhibit C), ser. 1 vol. 50 pt 2, and web indexes; no printed clear text found.
- [x] key-rebuild — all 26 alphabet positions are fixed by the uniform +1 shift; re-checking every cipher letter at 2x native zoom confirmed that the three fair-copy clerk slips (`of`, `ovtjoftt`, `Bucvsh`) and two curved `g`-hook forms (`tgjft`, `fygfotf`) are in the Washington clerk's ink.
- [x] retry — re-read every doubtful sign and slip on enlarged crops against the fixed shift; settling the three clerk-slip holes and identifying `old Rhotan` requires physical access to Carleton's original sent letter or NARA RG 393 Department of New Mexico letterbooks.

## Prior art

No earlier reading found. Checked full text of *The War of the Rebellion: Official Records of the Union and Confederate Armies*, Series I, Vol. XV (Internet Archive `cu31924079609586`, where Exhibits A, B, D, and E of Carleton's 23 February 1863 packet and West's 3 January 1863 instructions appear on pp. 634-635 and 681-687, while Exhibit C is omitted) and Series I, Vol. L, Part II (Internet Archive `in.ernet.dli.2015.164477`, which also confirms Carleton's use of a personal cipher in 1862), plus web searches for the cipher strings and decoded sentences. Not checked: NARA RG 393 Department of New Mexico letterbooks, William A. Keleher's *Turmoil in New Mexico*, or Aurora Hunt's biography of Carleton.

## Provenance and licence

Contributed by Andrew Beling, with AI agents, 29 December 2026, CC BY 4.0. No person has collated the transcription against the archival scan yet.
