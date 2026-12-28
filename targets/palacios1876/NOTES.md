# palacios1876: General M. Palacios (and General M. Escobedo), San Luis Potosí, to the Minister of War, 21 January – 2 April 1876 (Catalogue #13025)

Status: **read in part** (all 8 available telegrams in the same 1-to-1 monoalphabetic letter key with digraph `ll = ll` and explicit word separator `w`; 839 total tokens / 701 letter tokens across 56 lines; 141/166 cipher words exact = 84.9%, 23 marked sheet slips, 2 unread, 25 holes total, `0.0%` unmarked diff in `docs/_replay.py`; 5,000-trial Spanish trigram permutation control: `Z = +19.83`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares:
  - `exp. XI/481.4/11632`, PDF pp. 2, 3, 5, 6, 7, 10, 23 (ff. 1, 2, 4, 5, 6, 9, 20) — telegrams T1–T2, T4–T8.
  - `exp. XI/481.4/11530`, PDF p. 2 (f. 1) — telegram T3 (19 Feb 1876, received 20 Feb).
  - `exp. XI/481.4/11282`, PDF pp. 2, 3 — listed in catalogue #13025, but `SEDENA_AH_XI_481_4_11282.pdf` returned HTTP 404 on Memórica México on 28 December 2026 and could not be downloaded or transcribed.
- **Image conditions:** Scans are crisp, legible copperplate receiving sheets linked by URL and SHA-256 in `sources.tsv`, not copied into this repository (`Uso educativo no comercial`).

## Cipher System, Shared Key & Prior Work
- **Shared key (`targets/tolentino1875b` & `condey1876`):** The key is identical to `targets/tolentino1875b` (already in the repository, Andrew Beling) and `condey1876` (PR `#4670`).
- **Earlier project note (21 Dec 2026):** The project (`bourdeau`) noted this key on 21 December 2026 (`catalogue.json` `#13025`, `vetting.key_held`, hunt lane `21/digital`); `first_break` is `false`.
- **Independent corroborating evidence (issue `#4766`):** Lieutenant Colonel Ramírez independently sent the 17 March 1876 news (Telegram 7, `XI/481.4/11632` p. 10) in his own cipher (issue `#4766`), confirming the reading of T7.
- **System:** Pure 1-to-1 monoalphabetic letter substitution with 24 single letters, the Spanish digraph `ll = ll` (distinct from single `l = v`, though `Orellana` on T6_L07 uses double `a a` for `ll`), and explicit word separator `w` (26 attested symbols total). Single `c` represents both `n` and `ñ` (*Treviño*, *mañana*).
- **Key:** `a=l, b=m, c=n/ñ, d=d, e=o, f=q, g=r, h=h, i=s, j=u, l=v, ll=ll, m=x, n=z, o=a, p=p, q=b, r=c, s=e, t=t, u=f, v=g, w=<space>, x=i, y=y, z=j`. Notice that six letters (`d, h, p, t, y` and digraph `ll`) map to themselves.
- **Historical context:** During the early months of the Plan de Tuxtepec revolt (January–April 1876), General M. Palacios in San Luis Potosí (and General Mariano Escobedo in T8, 2 April 1876, using the identical key) sent ciphered intelligence to Minister of War Ignacio Mejía tracking Porfirista officers and rebel movements: Donato Guerra in Salinas (21 Jan), Gerónimo Treviño visiting Palacios's house (21 Jan), ex-Lt. Col. Muriel (19 Feb), General Sóstenes Rocha passing through Gogorrón with 11 armed men and barracks leaflets reading *"viva Mejía, muera Lerdo"* (20 Feb), rumors of Rocha marching to Zacatecas and alert to Revueltas (21 Feb), 40 rebel officers including Orellana passing El Maguey (22 Feb), Lt. Col. Ramírez moving against Martínez's bands at Hacienda Buenavista (17 Mar, corroborated by issue `#4766`), and a Porfirista fund-raising commissioner reported by Escobedo (2 Apr).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 25 letter values in `key.tsv` (excluding word separator `w`) evaluated on all 701 letter tokens (705 decoded chars) under Spanish character-trigram log-likelihood (`embedded_es_corpus`): real = `-9.0869`, null = `-9.8135 +/- 0.0366` (max `-9.6085`), **`Z = +19.83`**, **`0/5000`** (`p < 0.00020`).

## Transcription audit & receiving-sheet slips
- All eight telegrams were re-read strictly letter-by-letter against the scans without key bias; every receiving-sheet slip is kept verbatim in `transcription.txt` and bracketed in `reading.md`:
  - **Accents & closing flourishes:** The receiving telegrapher occasionally wrote acute accents over cipher vowels (`ó`, `á`, `í`) and an `e`-like closing flourish at the end of a dispatch (T3_L05, T4_L11, matching the flourish after the signature *Palacios*); these are scribal ornaments and not cipher letters.
  - **T1 (`11632` p. 2):** `r s` for `r x` (*pronunc[i]ados*), `v s v s` for `v s u s` (*ge[f]e*), `d e e` for `d e c` (*Do[n]ato*), single `g` in *Gue[rr]a* and *cor[r]eo*, missing `n` in *fuer[z]a*, `s i t i` for `s m t s` (*e[x]t[e]rminar*).
  - **T3 (`11530` p. 2):** `o e t x v j e` for `o c t x v j e` (*a[n]tiguo*).
  - **T4 (`11632` p. 5):** stray `e` in `d e x r s c` (*d[i]cen*); `b s z x o` decodes verbatim as *Mejía* (*viva Mejía, muera Lerdo*), possibly a genuine slogan or a telegraph slip for *Méjico*.
  - **T5 (`11632` p. 6):** `x o` for `a o` (*[l]a*), `b o c o e o` for `b o c o c o` (*maña[n]a*), `h e i` for `h e y` (*ho[y]*), `e e` for `c e` (*[n]o*), `s i f j x n o i` for `s i f j x i o i` (*pesqui[s]as*).
  - **T6 (`11632` p. 7):** `d x r h l i` for `d x r h e i` (*dich[o]s*), `v s v s i` for `v s u s i` (*ge[f]es*); `u e i` (`fos`) after *rumbo a la* is left unread as `[..]`.
  - **T7 (`11632` p. 10):** `d e j d o` (`[duda]`), `v o j x ll o i` (`ga[v]illas`), `s b w` (`e[n]`), `w l j s c o l x i t o` (`[B]uenavista`), `s m x r t e w` (`[éxito]`).
  - **T8 (`11632` p. 23):** `o u s i o` (`afesa`) before *Juan* is left unread as `[..]`; `z j o e` (*Jua[n]*), `r e c i s u j x g` (*conse[g]uir*), and `g s r j q g i e y` (*[recursos]*).

## Remaining gaps
- `AHSEDENA XI/481.4/11282` (PDF pp. 2, 3) — blocker: HTTP 404 on Memórica México (`SEDENA_AH_XI_481_4_11282.pdf` unavailable on 28 Dec 2026).
- Two brief 3-to-5-letter spans (`u e i` = `fos` in T6_L05 and `o u s i o` = `afesa` in T8_L01) — blocker: garbled/unidentified proper names on the sole receiving sheets.

## Escalation
- [x] Checked `catalogue.json`, `targets/tolentino1875b`, `condey1876` (`#4670`), issue `#4766`, DECODE, Cryptiana, and Narváez (2015); noted the project's 21 Dec 2026 key (`first_break: false`).
- [x] Re-read all 8 available telegrams (`XI/481.4/11632` pp. 2, 3, 5, 6, 7, 10, 23 and `XI/481.4/11530` p. 2) strictly letter-by-letter without key bias, keeping every sheet slip in `transcription.txt` and bracketing every corrected letter in `reading.md`.
- [x] Verified mechanical replay (`docs/_replay.py`, 141/166 = 84.9% exact, 23 marked, 2 unread, `0.0%` unmarked diffs) and 5,000-trial Spanish trigram permutation control (`Z = +19.83`, `0/5000`).
