# tolentino1876: General Francisco Tolentino, Tepic, to the Minister of War, 28 February – 21 March 1876 (Catalogue #13027)

Status: **read** (all three telegrams in the same monoalphabetic letter key with digraph `rr = o`; 486 cipher tokens across 27 lines; T2 and its repeat T3 read cleanly word for word; T1 reads in the main with 4 short garbled telegraph spans marked; 5,000-trial Spanish trigram permutation control: `Z = +18.00`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11632`, PDF pp. 12, 15, 17 (ff. 11, 14, 16), via Memórica México.
- **Image conditions:** Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository (`Uso educativo no comercial`).

## Cipher System & Key
- **System:** Pure 1-to-1 monoalphabetic letter substitution using 20 single letters plus the digraph `rr` for `o` (`21` distinct symbols: `z=a, m=b, l=c, h=d, x=e, a=f, i=g, t=i, f=l, o=m, b=n, rr=o, d=p, g=q, j=r, n=s, p=t, q=u, r=x, s=y, e=z`). Hyphens or commas separate most words on the receiving sheets.
- **Historical context:** General Francisco Tolentino, commanding in Tepic, sent three ciphered dispatches to the Minister of War (Ignacio Mejía) between 28 February and 21 March 1876. On 28 February (p. 17), he warns that Cruzada is requesting 100 dragoons and begs the Ministry not to withdraw troops from the district before his secretary arrives, warning of grave consequences. On 16 March (p. 12) and in a rectified repeat sent via León on 21/22 March (p. 15), he reports that no funds have arrived all month and that daily desertions are reaching alarming numbers; because the Ministry did not have his new key, Tolentino promises to mail it the next day and Mejía endorses the sheet *"Espero clave"* (23 March 1876).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 21 values in `key.tsv` evaluated on all 486 tokens under Spanish character-trigram log-likelihood: real = `-9.0210`, null = `-9.8022 +/- 0.0434` (max `-9.5390`), **`Z = +18.00`**, **`0/5000`** (`p < 0.00020`).

## Transcription doubts
- **T1 (p. 17, 28 Feb 1876):** Heavy receiving-telegraph corruption in four brief spans (`T1_L02–L03` after *suplico a*, `T1_L06` date `[veintitrés]`, `T1_L09` after *telegrama del [diez]*, and `T1_L13–L14` dittography/garble between *trascendentales* and *consecuencias*), all marked in `reading.md`.
- **T2 (p. 12) vs T3 (p. 15):** Comparing the 16 March original and its 21 March repeat exposes minor single-letter telegraph slips on both copies (`h` for `p` in *esta/situación*, `f` for `j` in *peligrosa*, `n` for `m` in *notable*, `b` for `d` in *pues*, `p` for `h` in *deserción*, and `n` for `l` in *circunstancias*), all bracketed in `reading.md`.

## Remaining gaps
- Four brief garbled telegraph spans in T1 (28 Feb 1876, p. 17) - blocker: transmission garble on the sole receiving sheet; T2 and T3 (16 and 21/22 Mar 1876) are 100% understood.

## Escalation
- [x] Checked `catalogue.json`, DECODE, Cryptiana, Narváez (2015), and `targets/tolentino1875` / `tolentino1875b` (different keys).
- [x] Transcribed all three telegrams (pp. 12, 15, 17) directly from high-resolution scans and recorded SHA-256 of the source PDF in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py`, 0 unmarked diffs) and 5,000-trial Spanish trigram permutation control (`Z = +18.00`, `0/5000`).
