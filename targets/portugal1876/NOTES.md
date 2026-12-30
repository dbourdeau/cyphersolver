# portugal1876: Pablo Portugal and F. Villalpando, Juchipila, to General Ceballos, Sept–Oct 1876 (Catalogue #13029)

Status: **in progress** (read in part: 95 of 139 cipher words = 68.3% exact, 44 words with a corrected letter; 546 of 588 signs exact; the slips stand on the sheets; 5,000-trial Spanish trigram permutation control: `Z = +15.28`, `0/5000`).

**Not a first break (`first_break: false`).** Daniel Bourdeau (23 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico/held.json`. The work in this folder was done without it.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/10831`, PDF p. 850 (21 Sept 1876, Pablo Portugal) and `exp. XI/481.4/10832`, PDF pp. 501–502 (22 Oct 1876, F. Villalpando), via Memórica México.
- **Image conditions:** Crisp 220 DPI renders and zoomed crops of all three Zacatecas state telegraph sheets; one ink blot on p. 501 line 3 obscures ~4 letters of *una providencia*. Linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Key Recovery
- **System:** Mixed digit-and-letter 1-to-1 monoalphabetic substitution (`1=e, 2=d, 3=i, 4=a, 5=j, 7=o, 8=r, a=c, c=t, e=m, g=v, h=u, i=n, j=z, m=b, n=ch, o=s, p=g, s=ñ, t=q, u=y, v=p, x=l, y=v, z=h`), shared identically across both telegrams without word divisions.
- **Independent corroboration:** General Ceballos's clear-text follow-up telegram to Colonel Mariano Cabrera in Zacatecas on the verso of Villalpando's sheet (`10832 p. 502`: *"Enemigos personales de Villalpando lo amagan desde esa por la prensa, calumniándolo"*) independently confirms the deciphered content of Villalpando's cipher telegram (*"mis enemigos marcharon a Zacatecas ... porque en el periódico del estado se me amaga ... me consiga de Cabrera licencia"*).

## Clerk Slips & Paleographic Notes
- **Clerk confusion of `p` (`g`) for `h` (`u`) on p. 850:** On `10832 pp. 501–502`, `h`=`u` (*acubierto, suplico, durante, Portugal*) and `p`=`g` (*enemigos, tengo, amaga, consiga, encargado, Portugal*) are strictly distinct. On `10831 p. 850`, the Guadalajara telegraph clerk repeatedly substituted `p` for `h` (`u`) in *Jes[u]s, R[u]balcaba, q[u]e, [p][u]ede, com[u]nico, s[u], consec[u]encias*, while retaining `h`=`u` in *cuñado* and *Rodríguez*. Every instance is bracketed in `reading.md`.
- **Ink blot on `10832 p. 501` line 3:** An ink blot obscures the letters between `u` and `7 y 3 2 1 i a 3 4` (*[una pr]ovidencia*).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 25 plaintext values in `key.tsv` evaluated on the 588 mapped tokens of `#13029`: real = `-9.1685`, null = `-9.8011 ± 0.0414` (max `-9.5191`), **`Z = +15.28`**, **`0/5000`** (`p < 0.00020`).

## Remaining gaps
- 44 words with a corrected letter - blocker: workable; on 10831 p. 850 `p` stands for both *g* and *u*: check on the scan whether some are `h`
- blot of about four letters on 10832 p. 501 line 3 - blocker: illegible; [una pr]ovidencia is a guess

## Escalation
- [x] siblings: no other text in this key was found among the project's Mexican folders (review, 28 December 2026).
- [x] clear-pages: the clear words on the same sheets fit the reading; no decipherment seen there.
- [x] known-keys: compared by script with every key.tsv of the project's Mexican folders (review, 28 December 2026).
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [x] retry: 300 dpi blind re-check of all `p` and `h` tokens on `10831 p. 850` (2026-12-29) confirmed that all 13 `p` tokens (2 for *g* in *Brígido*, *grandes*; 11 for *u* in *Jesús*, *Rubalcaba*, *que* ×3, *puede*, *comunico*, *V.*, *su*, *su parte*, *consecuencias*) have a straight descender below the baseline and no ascender loop, whereas all 3 `h` tokens (`a h s 4 2` in L5 *cuñado*, and `h h 1 j` in L6 *Rodríguez*, where the clerk even wrote `h` for `p`=*g*) have a tall looped ascender and no descender. Zero `p`/`h` transcription errors; the clerk genuinely swapped `p` and `h` on p. 850.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, PRs, and issues (no prior write-up).
- [x] Downloaded `SEDENA_AH_XI_481_4_10831.pdf` and `SEDENA_AH_XI_481_4_10832.pdf` and recorded URLs and SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py --check`, `0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +15.28`, `0/5000`).
