# benites1876: Jesús Ma. Benítes y Pinillos and Narciso Dávila, Monterrey, to the Minister of War, 3 October 1876 (Catalogue #13028)

Status: **in progress** (`read in part`: 87/124 cipher words exact = **70.2%**, 37 marked/holes, 0 unmarked; 460/498 mapped units exact = 92.4%; 519 cipher tokens across 32 lines; 5,000-trial Spanish trigram permutation control: `Z = +20.57`, `0/5000`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11632`, PDF pp. 25–26 (f. 22), via Memórica México.
- **Image conditions:** Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository (`Uso educativo no comercial`).
- **Prior work:** The project hunt lane (D. Bourdeau, 21 December 2026, `catalogue.json` `#13028` `vetting.key_held`) noted this key prior to this independent re-solution and full write-up (`first_break: false`).

## Cipher System & Key
- **System:** Pure 1-to-1 monoalphabetic substitution titled *(Clave del Sr. Presidente)* mixing 22 lowercase letters and Arabic digits (`h=a, b=b, 4=c, i=d, m=e, 6=f, o=g, a=h, r=i, k=j, p=l, d=m, x=n, j=o, 5=p, 8=q, 3=r, 7=s, z=t, f=u, 9=v, t=z`), with no word divisions. Ten additional unmapped symbols (`2, c, g, l, n, q, s, u, v, y`, 21 occurrences) appear on the receiving sheets as telegraph/clerk slips or garble. Clear Spanish punctuation (`. =`, `¿`, `?`) is interspersed on the receiving sheet.
- **Historical context:** Sent from Monterrey on 3 October 1876—seven weeks before the fall of Sebastián Lerdo de Tejada's government—by Jesús Ma. Benítes y Pinillos and Narciso Dávila to the Minister of War (General Mariano Escobedo, who endorsed the telegram on 6 October). They report that the federal garrison in Monterrey is large enough to end the Tuxtepec rebellion in Nuevo León, but cannot march for lack of funds; local merchants have been lending daily expenses, rebel bands are marauding as far as San Francisco de Apodaca, and Monterrey is paying over 100 pesos a day just for forage.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 22 plaintext values in `key.tsv` evaluated on the 498 mapped tokens under Spanish character-trigram log-likelihood: real = `-9.0381`, null = `-9.8070 +/- 0.0374` (max `-9.5352`), **`Z = +20.57`**, **`0/5000`** (`p < 0.00020`).

## Transcription doubts
- Re-reading both sheets (PDF pp. 25–26) strictly letter-by-letter without key bias exposes numerous receiving-telegraph slips across the 32 lines—including `L04` (`4 r m a z m 5 h 3 h h 4 h n h`), `L05` (`3 p h q m q j p f 4 6 j x 5 m 3 j`), `L06` (`x j 7 m d f m 9 l m 5 a l p h`), `L07` (`p b h i m 3 m 4 f v 7 o 7 5 f m 7`), `L08` (`z c m d m v`; read again on the scan in the review, 29 December 2026), `L09` (`o 8 f l i m p 4 j d m 3 4 t f 7 o`), `L10` (`t r h 3 r`), `L11` (`g 7 s 4 j m d h h 4 c m d i m`), `L12` (`d u x j 5`), `L13` (`y o h i h m 7 3 m`), `L14` (`m l z h`), `L16` (`p 3 k 4 r`), `L17` (`3 5 9`), `L18` (`x 3 7 m 4 j d u`), `L20` (`7 f x`), `L21` (`i 3 7 f`), `L25` (`3 h z m`), `L26` (`4 y 5`), `L27` (`d h m i m`), `L29` (`p f m`), `L30` (`i m 3 h p i m 7 t r 3 9 h 7 m p`), and `L31` (`7 3 h`). Every slip is preserved verbatim in `transcription.txt` and bracketed in `reading.md`.
- **L11 (`g 7 s 4 j m d h h 4 c m d i m`) and L12 (`h f i x h`):** Garbled clause between *el diario* (L10) and *gruesa suma no pagada* (L12–L13), marked `[o] [se] [..] [adeuda]`.
- **L14–L15 (`o y` / `q c 2 h 7`):** Four unmapped/garbled cursive tokens (`y, q, c, 2`) between *agotado* (L14) and *mer[o]dean hasta San Francisco de Apodaca* (L15–L16), left as `[g..] [..as]`.

## Remaining gaps
- 37 of 124 cipher words with a wrong, missing or supplied letter - blocker: illegible; the slips stand on the only copy (both pages compared with the scan).
- clause in L11-L12 after *el diario* - blocker: workable; `h h 4 c m d i m h f i x h` may hide *se le adeuda*, not shown.
- four signs in L14-L15 before *merodean* - blocker: illegible; no value for `y q c 2`.

## Escalation
- [x] siblings: no other text in this key was found in the Mexican folders.
- [x] clear-pages: no decipherment on PDF pp. 25-26; the endorsement of 6 October does not repeat the text.
- [x] known-keys: compared with the key tables of the Mexican folders (review, 28 December 2026): none is the same.
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [x] key-rebuild: n/a, every sign that recurs has a value.
- [ ] retry: the clause in L11-L12.
- [x] Checked `catalogue.json` (`#13028`, D. Bourdeau's 21 Dec 2026 key), DECODE, Cryptiana, Narváez (2015), and `AHSEDENA XI/481.4/11632` pp. 25–26 for any contemporary decipherment (none; only Escobedo's 6 Oct endorsement).
- [x] Re-read all 32 lines strictly letter-by-letter from 350 DPI crops of PDF pp. 25–26 without key bias and recorded SHA-256 of the source PDF in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py`, `0.0%` unmarked) and 5,000-trial Spanish trigram permutation control (`Z = +20.57`, `0/5000`).
