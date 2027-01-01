# condey1876: A. J. Condey, San Luis Potosí, to the Minister of War, 11 February 1876 (Catalogue #13032)

Status: **in progress** (`read in part`: 86/113 cipher words exact = **76.1%**, 27 marked/holes, 0 unmarked; 427/449 mapped letter units exact = 95.1%; 553 total cipher tokens across 29 lines: 454 letter tokens + 99 `w` word separators; 5,000-trial Spanish trigram permutation control: `Z = +16.18`, `0/5000`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11522`, PDF pp. 4–5 (f. 3), via Memórica México.
- **Image conditions:** Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository (`Uso educativo no comercial`).
- **Prior work & sibling keys:** This cipher uses the same key as `palacios1876` (`#4722`) and `tolentino1875b` (Andrew Beling, already in the repository). Within this project, D. Bourdeau (`23/mexico`, 23 December 2026, `catalogue.json` `#13032` `vetting.key_held`) noted this key prior to this independent re-solution and full write-up (`first_break: false`).

## Cipher System & Key
- **System:** Pure 1-to-1 monoalphabetic letter substitution using 23 letter symbols (`ó=a, q=b, r=c, d=d, s=e, u=f, v=g, h=h, x=i, z=j, á=l, b=m, c=n/ñ, é=o, p=p, f=q, g=r, i=s, t=t, j=u, l=v, y=y, m=z`) plus `w` as an explicit word separator (`99` occurrences). The crossed long letter `f` encodes `q` and the plain long letter `j` encodes `u` (matching `palacios1876` and `tolentino1875b`). Three cipher symbols carry Spanish acute accents (`á=l, é=o, ó=a`); three unmapped accent-slip variants (`e`, `í`, `o`, 5 occurrences) appear on the receiving sheets.
- **Historical context:** Sent from San Luis Potosí on 11 February 1876 by A. J. Condey to the Minister of War, reporting a 1:00 a.m. barracks breakout in which a squad rushed the guard of the 6th and 21st detachments, allowing ten men of the 6th and nine of the 21st to escape with rifles and bayonets. Condey reassures the Ministry that there is no sign of political rebellion against the Lerdo government, attributing the desertions to unpaid wages (*la escasez de haberes*).

## Clerk & American Morse Telegraph Slips
Re-reading both sheets (PDF pp. 4–5) strictly letter-by-letter without key bias exposes 27 words with receiving-sheet slips (all preserved verbatim in `transcription.txt` and bracketed in `reading.md`):
- **L04 (`p t f j s t s i`):** `t` for `x` in `p[i]quetes` (read again on the scan in the review, 29 December 2026).
- **L05, L13, L16 (`w i w` -> `s` for `[y]`):** Clerk wrote `i` (`s`) three times for `y`.
- **L06 (`i` for `é`=`o` in `veintiun[o]` and `junt[o]s`), L11 (`i` for `é` in `sest[o]`), L17 (`i` for `é` in `haciend[o]`):** Clerk wrote `i` instead of `é`.
- **L07 (`j é w p s á é t í c w d s w i í á d ó`):** `é` for `c` in `u[n]`; `í` for `é` in `pelot[ó]n` and `s[o]ldados`.
- **L08 (`w t c t s g x e g`):** `t` for `x` and unaccented `e` for `é` in `[i]nteri[o]r`.
- **L10 (`u j v ó d i`) & L11 (`h ó é b q g s i`):** Omitted `é` in `fugad[o]s`; extraneous `ó` in `h[o]mbres`.
- **L12 (`r x é r é w`), L13 (`q ó y c s t ó i`), L15 (`v j i`):** `é` for `c` in `ci[n]co`; omitted `é` in `bay[o]netas`; `v` for `u` in `[f]usiles`.
- **L18 (`x v j o`), L19 (`ó i s u j g é w`), L20 (`é é w`, `w f j ó w s`):** Unaccented `o` in `averigu[a]ción`; `u` for `v` in `ase[g]uro`; `é` for `c` in `[n]o`; `ó` for `s` in `qu[e]`.
- **L24 (`s r h o`), L25 (`r c c t g ó`, `s á w u é q`), L26 (`s i r ó i s u`), L27 (`q ó i d ó c t s`), L28 (`i é i w`):** Unaccented `o` in `sospech[a]`; `c` for `é` in `c[o]ntra`; `u` for `v` in `[g]obierno`; `u` for `m` in `escase[z]`; `d` for `t` in `bas[t]ante`; omitted `t` in `es[t]os`.
- **L28–L29 (`q ó i t ó c t s i w p ó g ó w ó i é r w r ó i é i w s`):** Telegraph dittography repeating *bastantes para* followed by a 4-letter garble (`ó i é r` = `asoc` for *estos*) before *casos*.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 23 letter values in `key.tsv` evaluated on the 449 mapped letter tokens under Spanish character-trigram log-likelihood: real = `-9.2649`, null = `-9.8167 +/- 0.0341` (max `-9.6238`), **`Z = +16.18`**, **`0/5000`** (`p < 0.00020`).

## Transcription doubts
- **L28 end (`ó i é r`):** Clearly written as four characters after `p ó g ó w` (*para*) on PDF p. 5, line 11; decodes `asoc`, a receiving garble following the dittography *bastantes para*.
- **L29 end:** after the last `w` the sheet has a closing stroke, not a letter; it is left out.

## Remaining gaps
- 27 cipher words contain receiving-sheet slips (`86/113` words exact = `76.1%`, `427/449` mapped letter units exact = `95.1%`), plus the L28–L29 dittography/garble — blocker: illegible; the slips stand on the only receiving sheets.

## Escalation
- [x] siblings: the same key is in palacios1876 and tolentino1875b.
- [x] clear-pages: no decipherment on PDF pp. 4-5.
- [x] known-keys: compared with the key tables of the Mexican folders (review, 28 December 2026): palacios1876 and tolentino1875b have the same key.
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [x] key-rebuild: n/a, every sign that recurs has a value.
- [x] retry: both pages compared again with the scan, sign by sign (review, 29 December 2026).
- [x] Checked `catalogue.json` (`#13032`, D. Bourdeau's 23 Dec 2026 key), `palacios1876` (`#4722`), `tolentino1875b` (Andrew Beling), DECODE, Cryptiana, and `AHSEDENA XI/481.4/11522` pp. 4–5.
- [x] Re-read all 29 lines strictly letter-by-letter from 350 DPI crops of PDF pp. 4–5 without key bias, exchanged `f` (`q`) and `j` (`u`), and recorded SHA-256 of the source PDF in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py`, `0.0%` unmarked) and 5,000-trial Spanish trigram permutation control (`Z = +16.18`, `0/5000`).
