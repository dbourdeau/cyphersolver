# palacios1876: General M. Palacios (and General M. Escobedo), San Luis Potosí, to the Minister of War, 21 January – 2 April 1876 (Catalogue #13025)

Status: **read** (all 8 available telegrams in the same 1-to-1 monoalphabetic letter key with digraph `ll = ll` and explicit word separator `w`; 835 total tokens / 697 letter tokens across 56 lines; 5,000-trial Spanish trigram permutation control against `es.json.gz`: `Z = +8.73`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares:
  - `exp. XI/481.4/11632`, PDF pp. 2, 3, 5, 6, 7, 10, 23 (ff. 1, 2, 4, 5, 6, 9, 20) — telegrams T1–T2, T4–T8.
  - `exp. XI/481.4/11530`, PDF p. 2 (f. 1) — telegram T3 (19 Feb 1876, received 20 Feb).
  - `exp. XI/481.4/11282`, PDF pp. 2, 3 — listed in catalogue #13025, but `SEDENA_AH_XI_481_4_11282.pdf` returned HTTP 404 on Memórica México on 28 December 2026 and could not be downloaded or transcribed.
- **Image conditions:** Scans are crisp, legible copperplate receiving sheets linked by URL and SHA-256 in `sources.tsv`, not copied into this repository (`Uso educativo no comercial`).

## Cipher System & Key
- **System:** Pure 1-to-1 monoalphabetic letter substitution with 24 single letters, the Spanish digraph `ll = ll` (distinct from single `l = v`, though `Orellana` on T6_L07 uses double `a a` for `ll`), and explicit word separator `w` (26 attested symbols total). Single `c` represents both `n` and `ñ` (*Treviño*, *mañana*).
- **Key:** `a=l, b=m, c=n/ñ, d=d, e=o, f=q, g=r, h=h, i=s, j=u, l=v, ll=ll, m=x, n=z, o=a, p=p, q=b, r=c, s=e, t=t, u=f, v=g, w=<space>, x=i, y=y, z=j`. Notice that six letters (`d, h, p, t, y` and digraph `ll`) map to themselves.
- **Historical context:** During the early months of the Plan de Tuxtepec revolt (January–April 1876), General M. Palacios in San Luis Potosí (and General Mariano Escobedo in T8, 2 April 1876, using the identical key) sent ciphered intelligence to Minister of War Ignacio Mejía tracking Porfirista officers and rebel movements: Donato Guerra in Salinas (21 Jan), Gerónimo Treviño visiting Palacios's house (21 Jan), ex-Lt. Col. Muriel (19 Feb), General Sóstenes Rocha passing through Gogorrón with 11 armed men and barracks leaflets reading *"viva Mejía, muera Lerdo"* (20 Feb), rumors of Rocha marching to Zacatecas and alert to Revueltas (21 Feb), 40 rebel officers including Orellana passing El Maguey (22 Feb), Lt. Col. Ramírez moving against Martínez's bands at Hacienda Buenavista (17 Mar), and a Porfirista fund-raising commissioner reported by Escobedo (2 Apr).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 25 letter values in `key.tsv` (excluding word separator `w`) evaluated on all 697 letter tokens under Spanish character-trigram log-likelihood (`es.json.gz`): real = `-8.2852`, null = `-12.4332 +/- 0.4750` (max `-10.2479`), **`Z = +8.73`**, **`0/5000`** (`p < 0.00020`).

## Transcription doubts & telegraph slips
- **Accents & closing flourishes:** The receiving telegrapher occasionally wrote acute accents over cipher vowels (`ó`, `á`, `í`) and an `e`-like closing flourish at the end of a dispatch (T3_L05, T4_L11, matching the flourish after the signature *Palacios*); these are scribal ornaments and not cipher letters.
- **Minor receiving-sheet slips (all bracketed in `reading.md`):**
  - T1: `r s` for `r x` (*pronunc[i]ados*), `v s v s` for `v s u s` (*ge[f]e*), single `g` in *Gue[rr]a* and *cor[r]eo*, missing `n` in *fuer[z]a*, `s i t i` for `s m t s` (*e[x]t[e]rminar*).
  - T4_L09: stray `e` in `d e x r s c` (*d[i]cen*); `b s z x o` decodes verbatim as *Mejía* (*viva Mejía, muera Lerdo*), possibly a genuine slogan or a telegraph slip for *Méjico*.
  - T5: `x o` for `a o` (*[l]a*), `b o c o e o` for `b o c o c o` (*maña[n]a*), `h e i` for `h e y` (*ho[y]*), `e e` for `c e` (*[n]o*).
  - T6_L05–L06: `d x r h l i` for `d x r h e i` (*dich[o]s*), `v s v s i` for `v s u s i` (*ge[f]es*); `u e i` (`fos`) after *rumbo a la* is left unread as `[..]`.
  - T8: `o u s i e` (`afeso`) before *Juan* is left unread as `[..]`; `r e c i u j x g` (*cons[eg]uir*) and `g s r j g i e y` (*recurso[s]*) have single-letter telegraph slips.

## Remaining gaps
- `AHSEDENA XI/481.4/11282` (PDF pp. 2, 3) - blocker: HTTP 404 on Memórica México (`SEDENA_AH_XI_481_4_11282.pdf` unavailable on 28 Dec 2026).
- Two brief 3-to-5-letter spans (`u e i` = `fos` in T6_L05 and `o u s i e` = `afeso` in T8_L01) - blocker: garbled/unidentified proper names on the sole receiving sheets.

## Escalation
- [x] Checked `catalogue.json`, DECODE, Cryptiana, and Narváez (2015).
- [x] Transcribed all 8 available telegrams (`XI/481.4/11632` pp. 2, 3, 5, 6, 7, 10, 23 and `XI/481.4/11530` p. 2) directly from high-resolution scans and recorded URLs and SHA-256 hashes in `sources.tsv` (honestly documenting `XI/481.4/11282` HTTP 404).
- [x] Verified mechanical replay (`docs/_replay.py`, 0.0% unmarked diffs) and 5,000-trial Spanish trigram permutation control (`Z = +8.73`, `0/5000`).
