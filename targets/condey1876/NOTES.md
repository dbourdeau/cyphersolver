# condey1876: A. J. Condey, San Luis Potosí, to the Minister of War, 11 February 1876 (Catalogue #13032)

Status: **read** (full 2-page cipher telegram; 556 cipher tokens across 29 lines, 457 letter tokens + 99 `w` word separators; 1-to-1 monoalphabetic substitution; 5,000-trial Spanish trigram permutation control: `Z = +17.95`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11522`, PDF pp. 4–5 (f. 3), via Memórica México.
- **Image conditions:** Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository (`Uso educativo no comercial`).

## Cipher System & Key
- **System:** Pure 1-to-1 monoalphabetic letter substitution using 23 letter symbols (`ó=a, q=b, r=c, d=d, s=e, u=f, v=g, h=h, x=i, z=j, á=l, b=m, c=n/ñ, é=o, p=p, j=q, g=r, i=s, t=t, f=u, l=v, y=y, m=z`) plus `w` as an explicit word separator (`104` occurrences). Three cipher symbols carry Spanish acute accents (`á=l, é=o, ó=a`) to distinguish them from unaccented letters.
- **Historical context:** Sent from San Luis Potosí on 11 February 1876 by A. J. Condey to the Minister of War, reporting a 1:00 a.m. barracks breakout in which a squad rushed the guard of the 6th and 21st detachments, allowing ten men of the 6th and nine of the 21st to escape with rifles and bayonets. Condey reassures the Ministry that there is no sign of political rebellion against the Lerdo government, attributing the desertions to unpaid wages (*la escasez de haberes*).

## Clerk & American Morse Telegraph Slips
Several single-letter slips match classic 1876 Mexican federal **American Morse** confusions (`i` = `..`, `o` = `. .`, `y` = `.. ..`, `e` = `.`):
- **L05, L13, L16 (`w i w` -> `s` for `[y]`):** The receiving clerk wrote `i` (`s`) three times where the conjunction `y` stands (`sesto [y] veintiuno`, `fusiles [y] siete`, `fusiles [y] cinco`).
- **L06 (`i` for `é`=`o` in `veintiun[o]` and `junt[o]s`) and L11 (`i` for `é`=`o` in `sest[o]`):** Clerk wrote `i` instead of `é` (`o`).
- **L10 (`u f v ó d i` -> `fugad[o]s`) and L11 (`h ó é b q g s i` -> `h[o]mbres`):** Omitted `é` in `fugados`; extraneous `ó` before `é` in `hombres`.
- **L28–L29 (`q ó i t ó c t s i w p ó g ó w ó i é r` / `w r ó i é i w s`):** Telegraph dittography repeating *bastantes para* followed by a 4-letter garble (`ó i é r` = `asoc` for *estos*) before *casos* and a trailing `s` (`e`).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 23 letter values in `key.tsv` evaluated on the 457 letter tokens under Spanish character-trigram log-likelihood: real = `-9.1939`, null = `-9.8167 +/- 0.0347` (max `-9.6222`), **`Z = +17.95`**, **`0/5000`** (`p < 0.00020`).

## Transcription doubts
- **L28 end (`ó i é r`):** Clearly written as four characters after `p ó g ó w` (*para*) on PDF p. 5, line 11; decodes `asoc`, a receiving garble following the dittography *bastantes para*.
- **L29 end (`w s`):** Trailing single `s` (`e`) after *casos* on PDF p. 5, line 12.

## Remaining gaps
- None; all 23 letter symbols plus `w` word separator are uniquely determined and the entire dispatch reads continuously in Spanish, with only minor receiving telegraph slips bracketed in `reading.md`.

## Escalation
- [x] Checked `catalogue.json`, DECODE, Cryptiana, and `AHSEDENA XI/481.4/11522` pp. 4–5 for any contemporary decipherment (none on the sheets).
- [x] Transcribed all 29 lines directly from 350 DPI crops of PDF pp. 4–5 and verified SHA-256 of the source PDF in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py`, 0 unmarked diffs) and 5,000-trial Spanish trigram permutation control (`Z = +17.95`, `0/5000`).
