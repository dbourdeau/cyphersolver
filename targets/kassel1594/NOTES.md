# kassel1594: Alchemical cipher heading on f. 1r of Kassel, UB, 4° Ms. chem. 60[5,2 (Catalogue #11858)

Status: read (25 of 26 cipher words, 96.2%; the hole is the p of *lapitem*). Three clear numbers stand in the same sentence: `100`, `100`, `1000`.

Corrected on 23 Dec 2026 after a second, separate reading by Jacob Houtrouw with Claude Opus 5.6 (issue #3432), checked on the scan: the number in line 4 is 100, not 10, and the third sign of *lapitem* is the sign for o with a longer stem. The two readings agree on 108 of 110 signs (the others are this p and the first sign of *Ein*, which the second reading left open as [z]in).

Catalogue #11858 (Class B, first break).

## Document & archive

- **Archive & shelfmark:** Universitätsbibliothek Kassel – Landesbibliothek und Murhardsche Bibliothek der Stadt Kassel, `4° Ms. chem. 60[5,2`, f. 1r (upper third of the leaf, six lines of cipher above clear German transmutation recipes).
- **Date:** Late 16th century (an entry on f. 27r of the same notebook is dated 1594; Broszinski 2011).
- **Scans & metadata:**
  - ORKA Kassel digitisation (image 9 = f. 1r): <https://orka.bibliothek.uni-kassel.de/viewer/image/1543834707658/9/>
  - IIIF image used for transcription (native 4312×5433 scan, region crop): `https://orka.bibliothek.uni-kassel.de/viewer/api/v1/records/1543834707658/files/images/00000009.tif/950,100,3050,1550/full/0/default.jpg`
  - Handschriftenportal record (carrying Hartmut Broszinski, *Die Handschriften der Universitätsbibliothek Kassel: Manuscripta chemica in quarto*, 2011): <https://resolver.staatsbibliothek-berlin.de/HSP0003C05600000000>
  - **Conditions of use:** Publicly accessible online digitisation from UB Kassel (ORKA); no scan images are committed to this repository.

## Summary & historical context

The six ciphered lines at the head of f. 1r are not a standalone recipe, as the catalogue note ("(1r) Rezept in Geheimschrift") briefly summarised, but the **encrypted title and projection statement** introducing the clear German transmutation recipes directly below on the same page (*"Erstlich so mach ein Laug, Wie her nach folgen wirdt, darin du alle metal so du zu Tingiren begehrst zuvor Reinigen solt..."*, followed by *"Das Fyra wasser, zu bereiten, darin man die metal so man zu Tingiren begert ableschen sol"*).

The heading states the purpose of the process: how to use the philosophers' stone (*lapitem*, Early New High German fortition of Latin *lapidem*) and project (*werffen*) it onto base metals, giving a two-stage multiplication/projection ratio (1 part to 100, and of these 100 parts one part yielding 1,000 parts of good gold).

## Cipher system & key

A **1:1 monoalphabetic substitution cipher** in invented and alchemical-looking signs (110 cipher signs, 19 base letters plus 2 distinct capital forms `[BOX_L]` = `D` and `[EPS_CAP]` = `E`, giving 21 sign shapes; index of coincidence `0.0724`), written with clear manuscript word spacing, clear Arabic numerals (`100`, `100`, `1000`), a line-wrap colon (`:` after `an` in Line 2 for `an-der`), and two periods (`.`). As normal in 16th-century German orthography, a single sign `[PI_BAR]` serves for both `u` and `v` (`du`, `und`, `auf`, `uon`, `gut`, `brauchen`).

The complete key table is in [`key.tsv`](key.tsv). Notably:
- `[SUN]` (circled dot, standard alchemical symbol for *Sol*/gold) stands for `f` (`auf`, `werffen`).
- `[OMEGA]` stands for `t` (with a consistent left baseline loop and right curl, seen across `lapitem`, `metal`, `solt`, `theil`, `theilen`, `gut`, `golt`, `gibt`).
- `[P_STEM]` (`p`, once) is the ring with a stem that stands for `o` (`[O_STEM]`), with a longer stem: 123 pixels against 89 to 100 in the four certain o (measured in issue #3432). It has no descender. The key alone gives o or p here; *lapitem* comes from the sense, so the word is a hole.

### Check of the key table on f. 125v

Catalogue #11858 noted a cipher table on f. 125v (ORKA image 258, `00000258.tif`). Inspection of image 258 confirms it is an unrelated 9-digit-plus-symbol vowel/consonant substitution key (*"Nota Mit etwan 9 Ziffern kanstu so du wilt alls eng frembdt schreiben"*, mapping `1..9, 0, X` to `a e i o u l m n r s t` and a second digit permutation). It shares no signs with the f. 1r heading.

## Cryptanalysis & statistical control

The key was recovered **ciphertext-only** directly from the high-resolution ORKA scan of f. 1r without any external key or plaintext:
1. The clear Arabic numerals on Lines 4–5 (the first was then read as `10`; it is `100`) immediately anchored the surrounding five- and seven-letter words (`[OMEGA][H_BAR][C_REV][Y_DESC][V_TICK]` = *theil*, `[OMEGA][H_BAR][C_REV][Y_DESC][V_TICK][C_REV][Z_FLAT]` = *theilen*, and `[C_REV][Y_DESC][Z_FLAT]` = *ein*).
2. Propagating those six values (`t, h, e, i, l, n`) resolved the grammatical frame across all six lines (`wie du den`, `und auf Ein oder an-der metal werffen solt`, `Das ein theil 100 und uon den 100 theilen ein theil 1000 thei-len gut golt gibt`).
3. Contrast and `(R - B)` blue-channel enhancement of the faded right corner of Line 1 confirmed the six signs of `brauc?h?` (continuing to `en` on Line 2 = `brauchen`).

### Reproducible offline control (`control_test.py`)

Running `python targets/kassel1594/control_test.py` against `lang/lexicons/de.json.gz` (2,000 random bijective permutations of the 19 base letters, seed `20261223`, merging the three line-wrapped words `brauchen`, `ander`, `theilen`):
- **Exact lexicon matches:** `25 / 26` cipher words (`96.2%`; only Latin `lapitem` is absent from `de.json.gz`) vs. null mean `2.66 ± 2.08` (**`z = +10.72`**, `0 / 2,000` beats, `p < 0.0005`).
- **Smoothed 4-gram character log-likelihood:** `-2.6872` vs. null mean `-5.7269 ± 0.2906` (**`z = +10.46`**, `0 / 2,000` beats, `p < 0.0005`).

## Transcription, decryption, reading, and translation

- Transcription (neutral visual glyph IDs): [`transcription.txt`](transcription.txt)
- Deterministic decoder: [`decode.py`](decode.py)
- Unedited raw key output: [`decryption.txt`](decryption.txt)
- Normalised German reading: [`reading_de.md`](reading_de.md)
- English translation: [`translation_en.md`](translation_en.md)
- Validation pairs: [`validation.tsv`](validation.tsv)

## Prior art check

1. **Catalogue vetting (21 Dec 2026):** DECODE harvest, Tomokiyo's Cryptiana unsolved lists, Lasry's `GL.htm`, Broszinski (2011) via Handschriftenportal, and Lang/Zotov/Piorko's HistoCrypt survey (*Sources of Alchemical Cryptography*) all contain no decipherment of `4° Ms. chem. 60[5,2` f. 1r.
2. **Additional check (23 Dec 2026):** Searched web and `dbourdeau/cyphersolver` open/closed issues, PRs, and `targets/` for `11858`, `60[5,2`, and Kassel alchemical ciphers; zero prior solutions or claims found. (R. Schmitz & A. Winkelmann, *Pharmazeutische Zeitung* 106, 1961, print Kassel alphabets A–H; not consulted.)

## Transcription doubts

- `[C_HOOK]?` (Line 1, word 5, pos. 5) - read: `c` (in `brauchen`); checked: image (native 4312px crop + `(R - B)` blue-channel enhancement), decode; the iron-gall ink at the worn top-right corner of f. 1r is faded to pale yellow-brown, but blue-channel enhancement clearly reveals the small right-facing crescent between `[PI_BAR]` (`u`) and `[H_BAR]` (`h`). As a hapax in faded ink, its `?` flag is retained in `transcription.txt` and `decryption.txt`.
- `[H_BAR]?` (Line 1, word 5, pos. 6) - read: `h` (in `brauchen`); checked: image (blue-channel enhancement), decode; faded at the right margin, but the vertical stem and characteristic cross-loop of `[H_BAR]` match the four clear occurrences in `theil`/`theilen`.
- `[C_REV]` (Line 3, word 3, pos. 6) - read: `e` (in `werffen`); checked: image (2× micro-zoom), decode; the long descender of `[Y_DESC]` (`i`) from `Ein` on Line 2 passes vertically through this sign, making it resemble `[FIG3]` at low magnification; at native resolution the left-facing crescent `[C_REV]` is distinct from the descender stroke above.
- `[C_REV] [Y_DESC]` (Line 5, word 6, pos. 3–4) - read: `ei` (in `thei-len`); checked: image (2× micro-zoom), decode; squeezed at the right paper edge after `1000 [OMEGA] [H_BAR]`, with `[Y_DESC]` tucked directly underneath `[C_REV]`, continuing to `len` on Line 6.
- `[OMEGA]` (Line 1, word 4, pos. 5) - read: `t` (in `lapitem`); checked: image (2× micro-zoom), decode; unmistakably `[OMEGA]` (not `[BOX_R]` = `d`), reflecting Early New High German *d*→*t* fortition (*lapitem* for Latin *lapidem*, matching *golt* in Line 6).

## Remaining gaps

- *la[p]item* (Line 1): one example cannot show whether the longer stem is a sign for p or a slip (too short). The other 25 of 26 cipher words are read. The remaining alphabet letters (`j/k/q/x/y/z`) do not occur in this six-line heading.

## Escalation

- Checked f. 125v (ORKA image 258) for a key table: confirmed to be an unrelated 9-digit cipher.
- No further escalation required for f. 1r; the clear German recipes immediately below confirm the alchemical projection context (*Metal tingiren*).

## Credits

- **Jakub Frąckiewicz (`kubafracek`)**: transcription from ORKA native IIIF scan, ciphertext-only key recovery, statistical control script, reading, and English translation (23 Dec 2026), assisted by **Gemini** (Google DeepMind) for image inspection, script drafting, and verification.
- **Jacob Houtrouw (`houtrouw`)**: second, separate reading with Claude Opus 5.6, and the correction of the number in line 4 (issue #3432, 23 Dec 2026).
- **Universitätsbibliothek Kassel (ORKA)** and **Hartmut Broszinski / Handschriftenportal**: digitisation and catalogue record.
