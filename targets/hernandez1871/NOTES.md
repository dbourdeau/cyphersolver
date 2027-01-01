# hernandez1871: Pascual M. Hernández, Mexico City, to General Mariano Escobedo, two letters with cipher words on the 1871 elections and General Rocha, August–September 1871 (Catalogue #13037)

Status: **read in part, open avenues** (48 of 56 cipher words = 85.7% exact; in 5 words on vol. 10 p. 65 and 3 words on vol. 11 p. 23 the writer put another sign for *e*, *i*, or *v*; all previously omitted faint words on vol. 11 p. 23 and the name on vol. 10 p. 66 are now transcribed from 300 dpi scans; 5,000-trial Spanish character-trigram permutation control: `Z = +7.99`, `0/5000`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Not a first break (`first_break: false`).** Daniel Bourdeau (23 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico2/held.json`. The work in this folder was done without it.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/14609`, vol. 10, PDF pp. 56, 65–66 (ff. 01835, 01840, 8 September 1871) and vol. 11, PDF pp. 22–24, 27 (ff. 02014–02016, 6 August 1871), via Memórica México.
- **Image conditions:** Clean, legible ink on thin letter paper. Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Key Recovery
- **System:** Pure 1-to-1 monoalphabetic substitution using 21 mixed symbols (digits `1, 2, 3, 6, 7, 9` and lowercase letters `a, b, d, f, g, h, j, k, l, m, q, r, t, y, z`, with `m = ll` as a single glyph for the Spanish digraph *ll* in *caballo*) to conceal sensitive personal names and political words inside clear Spanish letters.
- **Historical context:** Written from Mexico City in August–September 1871 during the fierce struggle over Benito Juárez's re-election and congressional credentials (Juaristas vs. Lerdistas and Porfiristas). Pascual M. Hernández warns Escobedo that Minister of War Ignacio **Mejía** is poisoning General Sóstenes **Rocha** against Escobedo by claiming Escobedo opposed Rocha's promotion to General of **Division** (since the Battle of **Loera**, 1870), while Sebastián **Lerdo** de Tejada condemns Mejía's intrigue.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 21 plaintext values in `key.tsv` evaluated on all 355 tokens under Spanish character-trigram log-likelihood (`es.json.gz`): real = `-8.2582`, null = `-11.9897 ± 0.4671` (max `-9.9797`), **`Z = +7.99`**, **`0/5000`** hits (`p < 0.00020`).

## Transcription doubts
- **Vol. 10 p. 65, first four cipher lines** - read: `dgfq1`, `thzbyg`, `hqgqlfq6qylfkg`, `6y7qz`, `zjhkq[r]y2z1k`; checked: image, decode; the sheet has `q` or `y` where the key has `r` = *e* (*usted, graves, resentimientos, Mejía*) and `q` for `b` = *v* (*aprovechado*). From the next line on the writer makes the sign for *e* large and overwrites one. `transcription.txt` gives the expected signs. Noted in the review of PR #4707.
- **Vol. 10 p. 66 line 1 (`L44`) and vol. 11 p. 23 bottom paragraph (`L45`–`L51`)** - read: as listed here; checked: image (300 dpi contrast-enhanced scans, by the contributor, 2026-12-29), decode; `L44` `7 k l r g` = *Jones*; `L45` `y z h h z y f y h` = `carractcr` (*car[r]act[e]r*, dittography `h h` and `y`-for-`e` slip, contemporary pencil gloss *carater* underneath); `L46` `q 6 j h y g y k l z 9 3 r` = `imprcsconable` (*impr[e]s[i]onable*, `y`-for-`e` and `y`-for-`i` slips, final `r` overwritten in dark ink over `y`); `L47` `z 3 2 z t z 1 k` = `alhagado` (*[hal]agado*, metathesis); `L48` `6 r l k g` = *menos*; `L49` `h r j d t l z l y q z` = *repugnancia*; `L50` `g d` = *su*; `L51` `y z d g z` = *causa*.

## Remaining gaps
- 5 words on vol. 10 p. 65 - blocker: workable; the sign on the sheet is not the one the key needs
- 3 words on vol. 11 p. 23 (car[r]act[e]r, impr[e]s[i]onable, [hal]agado) - blocker: workable; the signs as copied need a repair; compare again with a larger scan

## Escalation
- [x] siblings: no other text in this key was found among the project's Mexican folders (review, 28 December 2026).
- [x] clear-pages: the clear words on the same sheets fit the reading; no decipherment seen there.
- [x] known-keys: compared by script with every key.tsv of the project's Mexican folders (review, 28 December 2026).
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [ ] retry: the bracketed words, from the scan.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` (`#13037` open; hunt draft noted in `PRIOR_ART.md`).
- [x] Transcribed 51 cipher runs (355 tokens) across all 7 catalogue pages in vols. 10 and 11.
- [x] Verified mechanical replay (`0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +7.99`, `0/5000`).

## Open avenues
- Look for more letters of Hernández in vols. 10 and 11.
