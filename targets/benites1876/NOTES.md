# benites1876: Jesús Ma. Benítes y Pinillos and Narciso Dávila, Monterrey, to the Minister of War, 3 October 1876 (Catalogue #13028)

Status: **read** (full 2-sheet cipher telegram in the *Clave del Sr. Presidente*; 521 cipher tokens across 32 lines, 517/521 mapped; 5,000-trial Spanish trigram permutation control: `Z = +24.02`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11632`, PDF pp. 25–26 (f. 22), via Memórica México.
- **Image conditions:** Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository (`Uso educativo no comercial`).

## Cipher System & Key
- **System:** Pure 1-to-1 monoalphabetic substitution titled *(Clave del Sr. Presidente)* mixing 22 lowercase letters and Arabic digits (`h=a, b=b, 4=c, i=d, m=e, 6=f, o=g, a=h, r=i, k=j, p=l, d=m, x=n, j=o, 5=p, 8=q, 3=r, 7=s, z=t, f=u, 9=v, t=z`), with no word divisions. Clear Spanish punctuation (`=`, `¿`, `?`) is interspersed on the receiving sheet.
- **Historical context:** Sent from Monterrey on 3 October 1876—seven weeks before the fall of Sebastián Lerdo de Tejada's government—by Jesús Ma. Benítes y Pinillos and Narciso Dávila to the Minister of War (General Mariano Escobedo, who endorsed the telegram on 6 October). They report that the federal garrison in Monterrey is large enough to end the Tuxtepec rebellion in Nuevo León, but cannot march for lack of funds; local merchants have been lending daily expenses, rebel bands are marauding as far as San Francisco de Apodaca, and Monterrey is paying over 100 pesos a day just for forage.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 22 plaintext values in `key.tsv` evaluated on the 517 mapped tokens under Spanish character-trigram log-likelihood: real = `-8.8573`, null = `-9.8070 +/- 0.0395` (max `-9.5347`), **`Z = +24.02`**, **`0/5000`** (`p < 0.00020`).

## Transcription doubts
- **L11 (`j 7 m 4 j d m x t h h 4 m d i m`) and L12 (`h f i x h`):** Slightly garbled transition between *el diario* (L10) and *gruesa suma no pagada* (L12–L13); L11 decodes `osecomenzaacemde` (left as `[se] [..]` in `reading.md`) and L12 `audna` is read as `[adeuda]`.
- **L14–L15 (`o y` / `q c 2 h 7`):** Four unmapped/unclear cursive tokens (`y, q, c, 2`) between *agotado* (L14) and *mer[o]dean hasta San Francisco de Apodaca* (L15–L16), likely *gavillas* or *guerrillas* (left as `[g..] [..as]` in `reading.md`).
- **L03 (`m x f d m 3 j` -> `en [n]úmero`), L15 (`d m 3 i m h x` -> `mer[o]dean`), L19 (`x m 7 z j 7` -> `[e]n estos`):** Minor single-letter telegraph omissions bracketed in `reading.md`.

## Remaining gaps
- Two short garbled clauses (L11 after *el diario* and L14–L15 before *merodean*, totaling 4 unmapped/unclear characters `y, q, c, 2`) - blocker: garbled/unclear on the single receiving copy. Over 90% of the telegram reads continuously and unambiguously.

## Escalation
- [x] Checked `catalogue.json`, DECODE, Cryptiana, Narváez (2015), and `AHSEDENA XI/481.4/11632` pp. 25–26 for any contemporary decipherment (none; only Escobedo's 6 Oct endorsement).
- [x] Transcribed all 32 lines directly from 350 DPI crops of PDF pp. 25–26 and recorded SHA-256 of the source PDF in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py`, 0 unmarked diffs) and 5,000-trial Spanish trigram permutation control (`Z = +24.02`, `0/5000`).
