# Jean Bazin's Cipher Dispatches from Cracow (`15 September 1573`)

**Catalogue `#1571`** (`status: read in part, open avenues`) — Paris, Bibliothèque nationale de France, Département des manuscrits, **`Cinq cents de Colbert 338`**, `pp. 189–198` (BnF Gallica [`ark:/12148/btv1b10033937d`](https://gallica.bnf.fr/ark:/12148/btv1b10033937d), views `f111`–`f116`). Images are in the public domain under BnF Gallica non-commercial research reuse terms and are not committed to this repository.

**Main files of pp. 191–198 changed on 25 December 2026** (last section): corrected text of pp. 191–194 with one code per shape, `//` = c; pp. 195–198 not read again. Counts, file contents and line quotations in the older sections below refer to the files kept in `main_files_before_2026-12-25/`.

## Correction, 23 December 2026: pp. 191-198 are in print (already known in clear)

The letter to the King-elect is printed in full, deciphered, in Marquis de Noailles, *Henri de Valois et la Pologne en 1572*, t. III (Paris, 1867), pp. 475–484, "Lettre de Bazin au roy eslu de Poloigne Henry de Valois", from this very manuscript ("Bibl. imp., Mss. coll. Colbert, 338"), with the note "Cette lettre, presque toute en chiffres dans le manuscrit, est fort difficile à lire". Scan: archive.org `henridevaloisetl03noaiuoft`, leaves 491-500. The earlier statement here, that Noailles had been searched and had nothing, was wrong. The credit for the first published reading is Noailles's. What tttzqw's folder adds is the key, found from the ciphertext alone, and the transcription. The edition was not found then, so the ciphertext-only claim is not touched. The letter to Catherine (pp. 189-190) was not found in t. III (word search of the scanned text only; t. I and II not searched).

`print_check/` compares the decode with the print (protocol hashed before any cover-word value was computed; `python3 -I -B targets/bazin1573/print_check/align_print.py`):

- **Order of the pages.** The letter runs pp. 191, 192, **195, 196, 193, 194**, 197, 198: one leaf (193/194) stands before the leaf it should follow. Each line was placed in the print by its letters alone; 338 of 354 have one clear place, all in that order. Whether the leaf is bound out of order or was numbered so was not checked on the images.
- **Agreement.** 11,344 of 14,626 letter signs (77.6%) match the print letter for letter, with the editor's spelling left as it is.
- **Cover words.** 11 of the 17 open ones now have a value: `may`, `maie`, `maia` = *Vostre*, `Januier` = *Majesté(s)*, `Juno` = *vous*, `docetur` = *le Docteur* (the king of Denmark, by Noailles's note p. 478), `rhetor`, `steterit` = *le Protée* (the duke of Prussia, same note), `atque` = *palatin (de Cracovie)*, `adhuc` = *(duc de la) Moscovie, Moscovite*, `nonne` = *Poloigne*. `may`, `Januier`, `Juno`, `docetur`, `rhetor` are supported (3 places or more); the others rest on one or two places and are proposed. `cur` = *l'Empereur* and `fortitudo` = *le Roy* are confirmed. Open: `mars`, `vel`, `Juillet`, `Juing`, `juing`, `nil` (8 occurrences). Values taken from the first half of the places agree with the second half at 42 of 54 (0.778; 1,000 permutations: mean 0.191, best 0.327). `cur`, `may` and `Januier` were not blind.
- **Letter key: `G16` is a double *s*, not *g*.** 58 of its 63 checked places stand at a printed *ss* (*passassent*, *possible*, *casser*, *Prusse*), on all eight pages; 2 at a *g*. It does not occur on pp. 189-190.
- **Other signs for doubled letters (seen after the run, not tested apart).** The label `G50` (*y*) covers *ll* (38 places) as well as *y* (21); `G19` stands at *ff* (7) and *mm* (6), at *g* only twice; `G17` at *g* (19), *ee* (12) and *mm* (9). So the "numeric group" `723` for *comme* may simply spell it, with 2 = *mm*. Doubles are therefore not always "written twice".
- **Labels that mix two shapes.** The most frequent printed letter is not the key's for `G10` (*h*), `G26` (*b*), `G27` (*u*), `G38` (*l*); `G25` divides between *l*, *n* and *m*, `G45` between *u* and *f*, `G11` between *e* and *i*, `G05` between *a* and *g*. This is most likely the transcription merging similar shapes; only the images can settle it. Counts for all signs: `print_check/letter_signs.tsv`.

`key_bazin1573.tsv`, the transcription and the frozen files are unchanged; the corrections stand in `print_check/`. The state stays "decoded, not read": the sense comes from the print, not from this decode. The printed text was copied twice from the page images, by two AI readers; the second copy (`print_check/noailles1867_print_copy2.txt`, made after the comparison above) agrees with the first in every word, accent and punctuation mark of the letter, so there was nothing to settle, and the script run on it gives the same figures. No person has checked either copy. Not done: any check on the manuscript images.

## Summary & Archival Scope

Catalogue `#1571` (`"Jean Bazin (Johannes Bazinus) → Henri d'Anjou, king of Poland, three letters partly in cipher"`, `year: 1574`, `pp. 141, 189, 191`) was partially clarified during initial repository vetting (`2 Nov 2026`), which noted the `15 September 1573` date, identified `p. 141` (`f87` right, `29 August 1573`) as an unencrypted Latin letter signed `Johannes Bazinus` to the Polish Estates, and identified `pp. 189–190` as addressed to Catherine de' Medici (`Madame`), but assumed all cipher letters were to Catherine, bounded the second letter at `pp. 191–192`, and found no decipherment on the inspected leaves. Full inspection and collation of `Cinq cents de Colbert 338` (`views f111–f116`) and digitized copy volume **`BnF Français 5806`** ([`ark:/12148/btv1b530546637`](https://gallica.bnf.fr/ark:/12148/btv1b530546637)) establish three additions:

1. **Two Distinct Addressees (`Madame` vs `Sire`) & `BnF Français 5806` Collation:** The `15 September 1573` Cracow packet comprises two companion dispatches written on the same day in the same cipher:
   - **Document 1 (`pp. 189–190`, `f111r–f112l`, `15` glyph-bearing lines and `60` wholly clear lines, `519` enciphered tokens):** Addressed to `Madame` (Queen Mother **Catherine de' Medici**). Collated against both the contemporary 32-line inner-gutter marginal decipherment on `p. 189` and the 17th-century clear copy in **BnF Français 5806, item 28** (`fols. 87r–89v`, views `f181–f186`; item 2 on `fols. 9r–10v`, views `f25–f28`, was also inspected in full and is a separate clear dispatch to the King dated `18 September 1573`, which on `fol. 9v` ll. 2–3 preserves Bazin's Latin chaff formula `minus subsistet donec totum sit perfectum`).
   - **Document 2 (`pp. 191–198`, `f112r–f116l`, `354` lines, `15,496` enciphered tokens):** Addressed to `Sire` (King-Elect **Henri d'Anjou, King of Poland**); no copy or decipherment occurs in `Cinq cents de Colbert 338` or `BnF Français 5806`.
2. **Full Eight-Page Extent of Document 2 (`pp. 191–198`):** Rather than ending at `p. 192`, Bazin's `Sire` dispatch runs continuously across **eight manuscript pages (`pp. 191–198`)**, with clear French passages on `p. 191` (`ll. 1–10`), `p. 192` (`l. 1`), `p. 193` (`ll. 43–45`), `p. 196` (`ll. 30–46`), and `p. 198` (`ll. 12–21`), closing on `p. 198` (`f116` left; facing `p. 199` is a separate Latin item dated `18 September`).
3. **Uncatalogued Contemporary Marginal Decipherment on `p. 189`:** Flush against the inner-left binding shadow of `p. 189` (`f111` right) stands a **32-line contemporary 16th-century French marginal decipherment** (`p189_marginal_decipherment.md`) covering Document 1's cipher block (`p189.15–31`). None of the inspected leaves of Document 2 (`pp. 191–198`, views `f112`–`f116`) carries any contemporary decipherment or interlinear gloss.

## Two-Stage Cryptanalysis & Pre-Measurement Held-Out Validation

### Stage 1: Ciphertext-Only Recovery on `p. 191` and Held-Out Freezes (`H1`, `H2`)

1. **Blind Pass-1 Transcription (`p191_pass1_blind.txt`):** In contributor-reported sequence prior to downloading `f111` (`p. 189`), the `44` cipher lines of `p. 191` (labeled `p191.09b–.52`, corresponding to `p191.10–.53` in the unified numbering) were transcribed blind into arbitrary shape labels (`p191_pass1_blind.txt`, `SHA-256: 1417540598e37de103c76e4f9d0932f83af0d4005322ba2e1b465f4a33c67b7f`, `2,332` glyph tokens across `48` symbol types = `46` non-slash shapes plus `/` and `//`; `IoC = 0.0373` including slashes, `0.0401` excluding slashes).
2. **Reproducible Simulated Annealing Replay & Raw-to-`G` Refinement (`solve_bazin1573.c` -> `verification/key_v1.tsv`):** Unconstrained conditional 5-gram annealing collapsed onto `'e'`; switching to **joint character 5-gram log-probabilities regularised by `-1.8 * L1` empirical unigram divergence** and per-letter homophone caps (`<= 5` for vowels/`s`, `<= 4` for consonants) recovers the core homophonic assignments directly from `p191_pass1_blind.txt`. Building a strictly **Bazin-excluded** corpus from the `120` other pre-1660 French `*reading*.md` files in `targets/` (`653,922` bytes) and running `solve_bazin1573.c`:
   ```sh
   python3 -B -c 'import pathlib,re; out=[re.sub(r"\[[^\]]*\]|\{[^}]*\}|<[^>]*>|⟨[^⟩]*⟩"," ",p.read_text(errors="ignore")) for p in sorted(pathlib.Path("targets").glob("*/*reading*.md")) if p.parent.name!="bazin1573" and (m:=re.search(r"1[456]\d\d",p.parent.name)) and int(m.group(0))<=1660 and (p.parent/"profile.json").exists() and "\"fr\"" in (p.parent/"profile.json").read_text(errors="ignore")]; pathlib.Path("fr16_no_bazin.txt").write_text("\n".join(out),encoding="utf-8")'
   cc -O3 -Wall -Wextra -Werror targets/bazin1573/solve_bazin1573.c -lm -o solve_bazin1573
   ./solve_bazin1573 fr16_no_bazin.txt targets/bazin1573/p191_pass1_blind.txt 6 800000
   ```
   recovers `36/48` raw Pass-1 symbols (`2,131/2,332 = 91.38%` by raw-label token count, or `2,126/2,332 = 91.17%` after charging the `5` split tokens below; `score = -14.11676`) identically to `verification/key_v1.tsv`, exposing continuous 16th-century French (*quelques pratiques et intelligences*, *ambassadeurs de Polone*, *le seigneur Opalinqui mareschal*, *Te Deum laudamus*). French crib completion on `p. 191` resolves the `12` remaining symbols (`//=NULL` `56`, `c=q` `39`, `x=u` `31`, `th=y` `22`, `B=p` `14`, `@=g` `12`, `p=d` `7`, `oo=l` `6`, `8=g` `6`, `4=b` `6`, `===g` `1`, `i=h` `1`, `201` tokens total) and splits two overloaded shapes (`P -> G44` `φ=t` vs `G20` `ȹ=h` at `3` tokens; `ta -> G45` `τ=u` vs `G15` `τ̇=f` at `2` tokens), yielding the standardized `50`-code table (`verification/key_v1.tsv`, `SHA-256: bdc960fdf2b53ab36a3060fbccb3dcee4683386046709b5edf738baee7355c4f`; full raw-to-`G` mapping: `/=G01, //=G02, +=G03, w=G04, s=G05, 4=G06, h=G07, q=G08, D=G09, p=G10, S=G11, r=G12, al=G13, pi=G14, ta_dot=G15, @=G16, 2=G17, 8=G18, ===G19, P_bar=G20, i=G21, xi=G22, N=G23, n=G24, ++=G25, oo=G26, y=G27, pp=G28, g=G29, F=G30, 7=G31, m=G32, f=G33, o=G34, b=G35, B=G36, c=G37, nh=G38, H=G39, d=G40, k=G41, L=G42, v=G43, P=G44, ta=G45, z=G46, a=G47, x=G48, sq=G49, th=G50`). This post-hoc Bazin-excluded replay demonstrates solver recovery power; the original pre-`f111` chronology remains contributor-reported, whereas the pre-measurement freeze of `key_v1.tsv` prior to scoring `holdout_v1.txt` and `holdout_v2.txt` is proven by RFC 3161 timestamps and git ancestry.
3. **Pre-Measurement FreeTSA Held-Out Records (`verification/`):** Each manifest froze the protocol, `key_v1.tsv`, `shape_guide.md` (which groups `G01..G50` in plaintext order and retains one digraph hint `"after G07 in ch"` on line 33), three blind reader outputs, and their 2-of-3 consensus (`combine_3way.py`) via `python3 -B tools/holdout/freeze.py` and RFC 3161 FreeTSA stamping **prior to single-shot `measure.py` execution**:
   ```sh
   openssl ts -query -data targets/bazin1573/verification/MANIFEST_v2.sha256 -no_nonce -sha256 -cert \
     | curl -sS -H 'Content-Type: application/timestamp-query' --data-binary @- https://freetsa.org/tsr \
       -o targets/bazin1573/verification/MANIFEST_v2.sha256.tsr
   openssl ts -verify -data targets/bazin1573/verification/MANIFEST_v2.sha256 \
     -in targets/bazin1573/verification/MANIFEST_v2.sha256.tsr -CAfile cacert.pem
   ```
   - **`H1` (`MANIFEST_v1.sha256` -> `RESULT_v1.json`, `p. 189`):** FreeTSA serial `0x0B1857AC` (`2026-12-05T23:32:12Z`, commit `6fa8da456` -> `d04f229de`). Readers `A, B, C` agreed `3/3` on `410/482` aligned positions (`464` counted groups, coverage `454/464 = 97.84%`): **`lex = 0.3824` vs best of 200 shuffled-key controls `0.1928` (`mean = 0.0860`, `0/200` at or above real, `p = 0.005`, `z = +8.62`)**, missing the `0.4500` bar (`NOT VALIDATED`; substantial reader-vs-page sign drift occurred under unaligned full-line exemplar captions). Preserved intact in git.
   - **`H2` (`MANIFEST_v2.sha256` -> `RESULT_v2.json`, `p. 197` lines `L01–L15`):** FreeTSA serial `0x0B187657` (`2026-12-05T23:59:53Z`, commit `e68c84f83` -> `85372ad59`), testing **unchanged `key_v1.tsv`** on `p. 197` `L01–L15` across readers `D, E, F` using drop-line-aligned `p. 191` glyph crops (`718/783 = 91.7%` unanimous `3/3`, `772` groups, coverage `99.09%`): **`lex = 0.5034` vs best control `0.2782` (`mean = 0.1336`, `0/200` at or above real, `p = 0.005`, `z = +7.46`, effective bar `0.4782`, also above `H1`'s `0.4500` fixed threshold) -> `VALIDATED`**.

### Stage 2: Post-Freeze Gutter & `BnF Français 5806` Collation and `G51` (`o` vs `σ`) Split

Cropping `f111` (`p. 189`) to the inner binding (`x = 0.44 * width`) after `H1` and `H2` revealed the 32-line marginal decipherment (`p189_marginal_decipherment.md`), and collating `BnF Français 5806, item 28` (`fols. 87r–89v`, views `f181–f186`) supplied a 17th-century copy of the deciphered `Madame` letter. Together they confirmed **all 45 frozen `key_v1.tsv` symbols that occur in Document 1** (`G16, G19, G21, G38, G45` occur in Document 2 only) and yielded three refinements:

1. **Paleographic Split of `G51` (`o` = `f`) from `G34` (`σ` = `p`):** Stage 1 merged rare plain closed circles `o` (`f`) with right-capped sigma loops `σ` (`p`, `G34`). Enlarged inspection of `p. 189` (`parfayt` `p189.16`, `flle` `p189.17`, `france` `p189.20`, and `proffit` `p189.23`, where `G51` `o` and `G15` `τ̇` stand side-by-side for double `ff`) and `p. 191` (`p191.33` token 20 `G51` in `inf[o]rme` vs rightward-capped `G34` at tokens 25 and 40 in `par` and `opalinqui`) separates `G51` (`o` = `f`) in `key_bazin1573.tsv` while keeping `G01..G50` identical to `verification/key_v1.tsv`.
2. **Nomenclator Elements (`21` total: `4` glossed on `p. 189`, `17` open in Document 2) & Null Chaff (`11` spellings):**
   - Glossed on `p. 189` (`4`): `<fortitudo>` = *le Roy [de Pologne]* (`m.17`, `m.30`); `<cur>` = *l'Empereur* (`m.30`); `<Nouus>` = *Pologne* (`m.27`); numeric `// 7 2 3` + `e` (`G02 G31 G17 G46` + `G14`/`G11` on `p189.16`, `p189.28`) = *comme* (`m.04`, `m.30`).
   - Null Latin chaff words (`11` spellings on `p. 189`, omitted in `p189_marginal_decipherment.md` and `Français 5806`): `<quintus>`, `<Quintus>`, `<subsistet>`, `<melius>`, `<donec>`, `<tutum>`, `<totum>`, `<sit>`, `<perfectum>`, `<Quod>`, `<nihil>`.
3. **Witness Comparison (`Colbert 338` Cipher vs `p. 189` Margin vs `Français 5806, fols. 87v–88r`):** `Français 5806, fol. 87v` reads `comme les Seigneurs d'icy y ont peu de volonté` (matching cipher `signeurs ddcea` against marginal `grandz`, and confirming `p189.16` `G35` `b = p` in `peu de volunté` alongside marginal `m.05` `[pe]u de volunte`), `de ce faict` (against cipher `de la nuit` and marginal `de la nuict`), and leaves a copyist blank on `fol. 87v` l. 18 (`ayant recognu la volonté du Roy en [blank] par main souveraine pour s'asseurer de lad[ite] Infante et de son don`, against cipher `bien` and marginal `don`). Under upstream's strict supplied-letter rule (`v10_relabel.py`), every cipher word on `p. 189` requiring a supplied letter or emendation (`[seigneurs]`, `[de]`, `[deçà]`, `[fille]`, `[n'y]`, `[vienne]`, `[faict]`, `[cela]`, `[?]`, `[seront]` = `11` word holes) is bracketed as an explicit hole (`114/125 = 0.912`, `state: "read in part"`).

## Cipher Architecture (`key_bazin1573.tsv`)

- **49 homophonic letter signs (`G03..G51`)** encoding **21** distinct plaintext letters (`a b c d e f g h i l m n o p q r s t u x y`, with `i/j` and `u/v` merged; `k`, `w`, `z` unused in cipher signs):
  - Vowels: `a` (`3`: `+`, `w`, `s`), `e` (`4`: `ſ`, `r`, `α`, `π`), `i/j` (`2`: `ξ`, `N`), `o` (`3`: `7`, `m`, `f`), `u/v` (`4`: `τ`, `ʒ`, `a`, `x`), `y` (`1`: `θ`).
  - Consonants: `b` (`1`: `4`), `c` (`1`: `h`), `d` (`3`: `q`, `Δ`, `p`), `f` (`2`: `τ̇`, `o`), `g` (`4`: `@`, `2`, `8`, `==`), `h` (`2`: `ȹ`, `i`), `l` (`3`: `n`, `‡`, `∞`), `m` (`2`: `y`, `ꝑ`), `n` (`2`: `g`, `F`), `p` (`3`: `σ`, `b`, `B`), `q` (`2`: `c`, `η`, normally followed by an explicit `u` homophone `G45–G48`, apart from occasional first-pass transcription slips in Document 2), `r` (`2`: `#`, `d`), `s` (`3`: `k`, `\`, `~`), `t` (`1`: `φ`), `x` (`1`: `□`).
- **2 null slash signs (`G01` = `/`, `G02` = `//`)** inserted inside and between words as decoys.
- **21 nomenclator entries + 11 null Latin chaff spellings** (`1` numeric group `723+e = comme` + `31` distinct inline `<...>` clear-script forms across both dispatches = `11` null Latin chaff spellings + `3` `p. 189`-glossed `<...>` cover words `<fortitudo>`, `<cur>`, `<Nouus>` + `17` unglossed cover spellings in Document 2: `<may>`, `<maie>`, `<maia>`, `<Januier>`, `<Juno>`, `<docetur>`, `<rhetor>`, `<atque>`, `<mars>`, `<vel>`, `<adhuc>`, `<Juillet>`, `<Juing>`, `<juing>`, `<nonne>`, `<steterit>`, `<nil>`, accounting for `128` open tokens plus `15` previously glossed/chaff tokens = `143` `<...>` tokens in Document 2).

## The copy of p. 189 is doubted (30 December 2026, issue #5455)

Brice Dudout, with Claude agents, copied the fifteen cipher lines and the margin of p. 189 again from the scan. He finds that our copy is wrong at about eight places in the margin and at thirteen or more in the cipher. At those places the margin, the cipher signs and the copy in Français 5806 agree with each other: *les seigneurs d'icy* (not *les grandz*), *Et s'il ne s'est rien conclu* (not *ne se fist rien de cela*), *de ce faict* (not *de la nuict*), *par main souveraine pour s'asseurer de ladicte Infante* (not *en main souveraine pour disposer de*), *son deu* (not *son don* or *son bien*), *tire en longueur entretenant* (not *tienne en longueur l'entretenement*).

We tested this on a file made before the margin was found: `verification/holdout_v1.txt`, the blind consensus copy of this page. Put through `key_bazin1573.tsv` it gives `septrienconclud`, `parm?ins o..rayne`, `sngsurer` and `esquels`. These are *s'est rien conclud*, *par main souverayne*, *s'asseurer* and *esquels*, as he says. Our later copy has *se ft rien de ccla*, *en main*, *pour disposer* and *auquels* there. So that copy was most likely drawn towards a misread margin. We did not open the scan in this round.

What follows from it:

- The count 114 of 125 (0.912) rests on the doubted copy. His own count is 104 of 126 by the key alone, 116 of 126 with the margin, and less if every unconfirmed sign is a doubt. The count stays until his copy is in the folder.
- The sentences about the night (*le regard de la nuict*) and about disposing of the Infanta in the reading and the translation should not be quoted.
- The key is not touched. The held-out test on p. 197 is not touched.

## Transcription doubts

- `G08 G10 G07 G11 G01 G05` (`p189.16`) - read: `[de] [deçà]` (`ddcea`); checked: image, decode, transcription; 3x crop of `f111` right shows `q p h ſ / s` (`ddcea`, single-letter encoder omission/transposition for *de deçà*; `Français 5806, fol. 87v` reads `d'icy`, omitted in `p. 189` `m.04`).
- `G35 G13 G46 G09 G14` (`p189.16`) - read: `peu de` (`peude`); checked: image, decode, transcription; 3x crop of `f111` right confirms `b`-shaped `G35` (`p`, matching `parfayt` earlier on `p189.16`) before `α ʒ Δ π`, corroborated by `m.05` `[pe]u de volunte` and `Français 5806, fol. 87v` `peu de volonté`.
- `G51 G26 G26 G12` (`p189.17`) - read: `[fille]` (`flle`); checked: image, decode, transcription; 4x crop shows plain circle `o` (`G51=f`) followed directly by two figure-eight `l` loops (`G26 G26`) and `r` (`G12=e`) with `i` omitted by Bazin (`m.07` and `Français 5806, fol. 87v`: `fille`); kept as a hole under the supplied-letter rule.
- `G30 G46` and `G07 G10 G30 G44` (`p189.18`) - read: `[n'y]` (`nu`) and `[vienne]` (`cdnt`); checked: image, decode, transcription; 3x crop shows `F ʒ` (`nu`) and `h p F φ` (`cdnt`) before `plus a gré` (`m.08–09` and `Français 5806, fol. 87v`: `n'y ha poinct` / `n'y en a point qui leur vienne`); both kept as explicit holes.
- `G51 G44` and `G07 G02 G24 G03` (`p189.20`) - read: `[faict]` (`ft`) and `[cela]` (`cla`); checked: image, decode, transcription; Bazin enciphered abbreviated `ft` and omitted `e` in `cla` (`m.14`: `se fist rien de cela`; `Français 5806, fol. 87v`: `s'est rien conclud`); both kept as holes.
- `G43` (`p189.31`, `aduancer`) - read: `s`; checked: image, decode (a second reader, an AI, 14 Dec 2026, issue 2422; not re-checked against the scan here); the small tilde `s` was missed on the first blind pass and read on re-check, 19 of 20 letters of the line caught blind.
- `?` (`p189.23`, after `<melius>`) - read: `[?]`; checked: image, decode, transcription; heavily inked/cancelled stroke before `et de son bien` on `f111` right (`m.19` and `Français 5806, fol. 87v`: `lad[icte] Infante`); kept as an unread sign hole.
- `G51` vs `G34` (`p191.33`, tokens 20, 25, 40) - read: `G51=f` (`inf[o]rme`) vs `G34=p` (`par`, `opalinqui`); checked: image, decode; 3x crop of `f112` right confirms token 20 is a plain closed ring `o` while tokens 25 and 40 carry `G34`'s horizontal rightward cap.
- `102` `?` tokens and residual twin-glyph ambiguities (`pp191_198_transcription.txt`, across `354` lines) - read: `?` / mechanical decode (`state: "decoded, not read"`); checked: image, decode; inner binding shadow, ink blots (e.g. `p197.15` token 29), and close secretary-hand pairs (`G11`/`G42`/`G01`, `G24`/`G38`/`G32`, `G08`/`G10`/`G35`) leave sentence clean share at `0.167`, so Document 2 is filed as a mechanical decode rather than a finished reading.

## Independent check (issue 2422, 14 Dec 2026)

minimumnz, with Gemini 4 Neon (Medium) as an AI tool, made a blind transcription and decode of `p189` ll. 15-31 (Document 1) from the Gallica IIIF view f111 (key_bazin1573.tsv read first). It agrees with the decryption and with the contemporary marginal decipherment (32 lines), reads G51 = f independently, and 31/31 letters on p189.15-16a match. It also notes that `pp189_190_reading.md` follows the cipher where the margin paraphrases (les [seigneurs] against les grandz; de son bien against de son don). Reproduced here: `python targets/bazin1573/verify_bazin1573.py` prints 7/7 checks passed (16,015 tokens, G01-G50 match key_v1.tsv, G51 = f, H2 lex 0.5034 validated). The check covers Document 1 only, p189 ll. 15-31, not pp. 191-198 (15,496 tokens, state decoded, not read); counts and the read share are unchanged. No person checked the scans.

## Open avenues

- Take in the new copy of p. 189 (cipher and margin) that Brice Dudout offers in issue #5455, and count again.
- Transcribe pp. 195-198 again from the images, as pp. 191-194 were.

## Remaining gaps

- `Colbert338_pp189_190`: about 21 places of the margin and the cipher of p. 189 are doubted (issue #5455) - blocker: workable; take in the new copy offered by Brice Dudout, then count again.
- `Colbert338_pp189_190` (`11` holes counted by the measure, `114/125 = 0.912`; the reading itself marks ten bracketed holes, and the eleventh is not identified in the sources) - blocker: illegible; one heavily blotted stroke (`?` on `p189.23`) and `9` bracketed cipher words with single-sign omissions, abbreviations, or garbles on `f111` (`[seigneurs]`, `[de]`, `[deçà]`, `[fille]`, `[n'y]`, `[vienne]`, `[faict]`, `[cela]`, `[seront]`) remain below `0.95` under the strict no-supplied-letter rule even after collating both `p. 189`'s margin and `BnF Français 5806, fols. 87r–89v`.
- `Colbert338_pp191_198` (`7` cover-word tokens across `6` spellings: `<mars>`, `<Juillet>`, `<Juing>`, `<juing>`, `<nil>`, `<Coram>`; updated 25 Dec 2026) - blocker: open-codes; the printed text (Noailles, 1867) gives values for `11` spellings, `6` of them on one or two places only; at these six it gives nothing consistent. One more cover word (p191.16) is not legible.
- `Colbert338_pp191_198` (`203` `?` in the main transcription, updated 25 Dec 2026: `106` mark line ends of pp. 192-194 at the fold, where signs may be lost, `37` are blots or open signs on pp. 191-194, `60` stand on pp. 195-198) - blocker: illegible; blot damage and inner-gutter curvature in `Cinq cents de Colbert 338` prevent full sign resolution from the Gallica scans (`state: "decoded, not read"`). The printed text shows which letter is meant at most of them.
- `Colbert338_pp191_198`, pp. 195-198: first transcription with the old labels, some of which cover two shapes (`print_check/letter_signs.tsv`) - blocker: workable; to be transcribed again from the images, as pp. 191-194 were. Main transcription, key and reading of pp. 191-194 were corrected on 25 Dec 2026.

## Escalation

- [x] siblings — Inspected neighbouring leaves in `BnF Cinq cents de Colbert 338` (`btv1b10033937d`, views `f87–f88` = `pp. 141–143` clear Latin of 29 Aug 1573, and `f111–f116` = `pp. 189–199`, uncovering the 32-line marginal decipherment on `p. 189` and verifying `p. 199` is a separate 18 Sep 1573 Latin item) and collated `BnF Français 5806` (`btv1b530546637`, item 2 `fols. 9r–10v` = separate 18 Sep 1573 dispatch; item 28 `fols. 87r–89v` = 17th-century copy of `pp. 189–190`, resolving `p189.16` `peu de`).
- [x] clear-pages — Checked all clear French and Latin leaves in `Colbert 338` (`pp. 141–143`, `p. 189` clear framing, `p. 190`, `p. 191` opening, `p. 193` clear span, `p. 196` clear bottom half, `p. 198` closing, `p. 199`) and `BnF Français 5806` (`fols. 9r–10v`, `87r–89v`); none deciphers `pp. 191–198`, while `p. 189`'s margin and `Français 5806, item 28` cover `pp. 189–190` only.
- [x] known-keys — Checked all French 1560–1589 keys in `targets/`, harvested DECODE records, and Satoshi Tomokiyo's French royal cipher tables; no prior key matches Bazin's 51-sign glyph-and-cover-word system.
- [x] print — Searched Marquis de Noailles (*Henri de Valois et la Pologne en 1572*, 1867), Pierre Champion, Jean Choisnin's *Mémoires*, Catherine de' Medici's *Lettres* (la Ferrière), and recent Polish-embassy historiography. Corrected 23 Dec 2026: `pp. 191–198` are printed in deciphered form in Noailles, t. III, pp. 475–484 (see the correction at the top); `pp. 189–190` were not found in print.
- [x] key-rebuild — Rebuilt all `51` occurring homophonic/null cipher signs (`key_bazin1573.tsv`, covering `100%` of non-`?` glyph tokens across both dispatches) via regularised 5-gram simulated annealing on `p. 191`, pre-measurement held-out validation on `p. 197` (`RESULT_v2.json`), and collation against `p. 189` and `BnF Français 5806`, plus `4` glossed nomenclator items and `11` null Latin chaff words attested on `p. 189`.
- [x] retry — Retried both dispatches with `key_bazin1573.tsv` (including `p189.16` `G35=p` `peu de`, the `G51` `o=f` vs `G34` `σ=p` split, `c+ʒ` `qu` ligature disambiguation, and all `11` clear-script cover words on `p197.01–15`) and re-measured with `v10_relabel.py` and `docs/_validate.py`.

## Pages 191 and 192 read again from the images (24 Dec 2026, KubaFracek)

Files: `verification_kubafracek/`. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it. The transcription, key and readings above are unchanged; what follows are proposals for them.

**Order of work (our own record, no outside proof).** Pp. 191 and 192 were transcribed whole from Gallica views f112 and f113 with an own list of shapes (`signlist_v2.txt`) and hashed (`blind_transcription_p191.txt` aa15c5aff1c7..., `blind_transcription_p192.txt` a478948a06ca...) before the transcription, readings, `NOTES.md` or `print_check/` were opened. Seen by accident before that: the header remarks of the key file (o = f, horned sigma = p), one key row (G01) and `shape_guide.md`. After the pages were hashed, the existing transcription, key and these notes were read, so the remarks here on G16, G19, G50 and the mixed labels were known when values were given to the shapes. The values (`shape_values.tsv`) and the decode (`decode_own.txt`) were hashed before `print_check/` was opened. That `//` stands where a c is missing was seen in that decode and logged before the print was opened.

**1. Twelve cipher lines are missing from `pp191_198_transcription.txt`.** P. 192 has 52 lines, the file 45. Missing: page lines 19, 21, 32, 36, 43, 47, 52. On the other pages the line beginnings were compared with the file by eye: also missing are p. 193 lines 38 and 42, p. 194 line 49, p. 195 line 9, p. 198 line 12 (counted on the image); none on pp. 191, 196, 197. The seven of p. 192 were part of the blind transcription and agree with the 1867 print at 307 of 324 letters. The other five were transcribed later, knowing the key. All twelve, with their places, are in `missing_lines.tsv`.

**2. `//` (G02) is the letter c, not a null.** Test with the existing transcription and key on all eight pages, slashes left out of the alignment (`slash_test.py`): where the signs before and after `//` both agree with the print, the printed letter between them is c at 198 of 251 places (nothing at 21, t at 6). Between neighbouring signs with no slash it is c at 6 of 8,533. In the new transcription of pp. 191-192 it is c at 80 of 100. `/` (G01) is a null: nothing stands there at 100 of 115 places (154 of 160 in the new transcription). The margin of p. 189, which is not the print, agrees: `// 7 2 3 e` at p189.16 and p189.28 is *comme* (m.04, m.30), that is c, o, mm, e with one sign for mm, so no numeric group 723 is needed; `di // te` at p189.23 is *dicte* (m.19 *lad[icte]*). At p189.20 `h // n +` would give *ccla* for *cela*; that place is left open.

**3. Agreement of the two transcriptions** (`compare.py`, `pairs.tsv`). On the 44 lines of p. 191 and the 45 lines of p. 192 that both have, 4,063 signs pair as usual and 453 do not; 160 stand only in the new one and 80 only in the old. 426 of the 453 are clear cipher signs on both sides. The print as referee, each letter taken from the neighbours only (`differences.tsv`; the alignment itself uses the new decode): new right 272, old right 0, both 38 (two signs for one letter), neither 35, not testable 81. A random sample of 60 (seed 338) was looked at again on the image by the same reader, writing down the sign before seeing the two candidates: the new sign at 55, open 5, the old sign at none (`sample_on_image.tsv`). The other 366 were not looked at a second time. No sign was changed after the comparison.

**4. Mixed labels.** `crosstab.tsv` counts the shapes under each label, `print_split.tsv` tests them against the print. For 21 of 23 labels with two or more shapes, giving each shape its own letter fits better than any of 10,000 shuffles of the shapes within the label; G33 and G42 are not split by the test. The main ones on pp. 191-192:

| label | shapes, signs, letter |
|---|---|
| G11 | heavy long s 253 = e; thin long s 110 = i; pound-like sign 17 = o; `/` 12 = null; 3-shape 9 = y |
| G25 | double-barred cross 65 = l; double-barred p 19 = m; F 5 = n |
| G27 | y with n-stroke 33 = u; plain y 31 = m |
| G29 | 9-shape = n; g with bar = a; h 4 = c |
| G45 | tau 86 = u; straight T 18 = f |
| G05 | w-like curl 22 = a; two forms of 8: 8b 12 = g, 8 11 = a |
| G50 | looped d 15 = ll; theta 13 = y |
| G46 | y with n-stroke 64 = u; 3-shape 9 = y; h 4 = c |
| G35 | B 49 = p; b 12 = p; backslash 7 = s; small 8 7 = i |
| G24, G32 | n = l; m = o; n with left tail = q |

Part of this is one label for two signs, part is single misreadings. The values come from the ciphertext and a French 5-gram model, starting from the existing key (`shape_values.py`); 4,430 of 4,724 letters so decoded agree with the print. Five rare shapes got a value the print does not support (dn, bD, sq, 2L, kl in `print_shapes.tsv`, 3 to 7 testable places each); they were left as they were.

**5. The `?` signs.** P. 191 has none, p. 192 has 20. Six are now read from the shape alone (p192.24, four at p192.25, p192.44); 14 stay open, 13 at the fold and one blot (`question_marks.tsv`). The 82 on pp. 193-198 were not worked on.

**6. Cover words.** At p198.05 the image has `maia`, not `mars` (at p191.12 `mars` is right). `maia` already has the value Vostre, and the print has *Vostre Majesté* there, so seven of the eight open places remain. The missing line 32 of p. 192 has a cover word not listed before, `Coram`; the 1867 edition prints only dots there, so it is open.

**Change made to a comparison after a mismatch.** The first version of `compare.py` paired the lines of p. 192 by number and gave nonsense from line 19 on, which is how the missing lines were found. It now learns the pairing on p. 191 and places each line of p. 192 by its content. In `shape_values.py` a fault in the choice of the starting value and a too small French text were corrected before the values were hashed and before the print was opened. No transcription was changed for either.

Still open: a corrected transcription of pp. 193-198 with split labels, and with it a new reading; `fraction_read` and all states are unchanged.

## Pages 193 and 194 read again; a test of the shape values; corrected text of pp. 191-194 (24 Dec 2026, KubaFracek)

Files: `verification_kubafracek/`, second part. The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it. This builds on tttzqw's transcription and key and on dudout's comparison with the print. **The letter has been in print since 1867** (Noailles, *Henri de Valois et la Pologne en 1572*, t. III, pp. 475-484), so no first reading is claimed. The main files, `fraction_read` and all states are unchanged.

**Not done: pp. 195-198.** They were not transcribed again. Their 59 `?`, their mixed labels and a corrected text for them stay open. Only their two missing lines (p195.09, p198.12) are read, in `missing_lines.tsv`.

**Order of work (our own record, no outside proof).** P. 193 and p. 194 were transcribed whole with the shapes of `signlist_v2.txt` and hashed before the existing transcription, reading or print of these pages, or the letter values of the shapes in `shape_values.tsv`, were opened (`blind_transcription_p193.txt` 90dbe9d3f51b..., `blind_transcription_p194.txt` cc70d328b9df...). Not fully blind: the section above had been read first, with the letters of about 25 shapes and the places of the missing lines. One shape was new (`cb`, p193.02) and has no value. The values were then applied unchanged and the decode was hashed (`heldout_decode.txt` 3aeafbb33372...) before `print_check/` was searched for these pages. By then the first sentences of the print (p. 191), about 600 characters of the existing reading of each page and a few lines of G codes had been seen; the decode is made by script, so they could not change it.

**1. Held-out test of the shape values** (`heldout_test.py`). The values from pp. 191-192 give 3,809 of 4,308 letters as in the print, 0.884: p. 194 0.942, p. 193 0.830, where the print leaves out six lines (point 5). Controls, each aligned again in the same way: all values shuffled, 100 runs, mean 0.324, best 0.391; shuffled only among shapes of like frequency (groups of 6), 100 runs, mean 0.437, best 0.565. The existing transcription with the existing key gives 3,040 of 4,054 on the same pages, 0.750. Taken one by one, where both neighbours agree with the print, 2,854 of 3,106 signs have the expected letter (0.919). `//` = c at 100 of 106 places and `/` = nothing at 8 of 9, on pages not used to propose this for the new transcription (the test in the section above, with the existing transcription, did include them).

**2. Against the existing transcription.** 3,683 signs pair as usual, 483 do not, 139 stand only in the new one and 101 only in the old; 119 are in lines the file lacks. P. 193 lines 38 and 42 and p. 194 line 49 are confirmed missing. Of the 469 differences between clear signs, the print agrees with the new sign at 249, the old at 3, both at 49, neither at 50; 118 are not testable (`heldout_differences.tsv`). A random 60 (seed 1573) were looked at again on the image, the sign being written down before the two candidates were shown, with the neighbouring signs visible: the new sign at 59, the old at 1 (p194.28, `++` not `F`). Seven of the 60 needed a second crop because the first missed the sign (`heldout_sample_on_image.tsv`). The other 409 were not looked at a second time.

**3. The `?` signs.** Pp. 193-194 have 23 of the 82 on pp. 193-198. At 17 the new transcription has clear signs in the same gap, 2 have a doubtful sign, 4 stay open (one blot, three with no sign seen; `heldout_question_marks.tsv`).

**4. Key proposal** (`key_proposal_v2.tsv`). Nine shapes are changed or given a value, `i` (not found in the text) is set to open and `8` gets a remark, **after** the test and with the print open, so the test says nothing for them: `//` = c, `dn` = uu, `bD` = tt, `sq` = x, `2L` = ee, `kl` = s, `cb` = a, `lam` and `wb` = s or z (undecided). The file gives the count of places for each.

**5. Corrected text of pp. 191-194**: `corrected_transcription_p191_194.txt` (202 lines, 10 of them missing in the existing file), `decode_v2.txt`, `reading_p191_194.txt` (French, original spelling) and `translation_p191_194.txt`. Five signs differ from the blind files; the reasons are in `corrections_after_blind.tsv`, and two of them (`8` to `8b`) rest on the print and not on the shape. `check_reading.py` compares the reading with the decode letter by letter: no difference. Word count in cipher, elided words counted apart: 1,885 sure, 268 probable (a slip, a doubtful sign or letters supplied at the fold), 38 unread. "Sure" means clear signs that give the word; the word divisions were made with the print known.

What the manuscript adds to the 1867 print (`against_print_1867.tsv`, ten places):
- **Six lines the print leaves out without a mark (p193.35-41):** *comme il advient souvent qu'un enfant met le feu en un grand malais* [so the signs; *palais* would fit] *et apporte beaucoup de ruine, ainsi que l'eust peu estre quelque trouble en ce royaulme si Vostre Majesté n'eust despesché de deca; mais le corps et ceste grosse masse qui a tousiours esté dediee a vostre service demeure entiere...*
- P193.46-47, in clear and already in the existing transcription: *et qui vueille pour accroistre voz maiesté grandeur et revenuz*, also left out.
- Two of the print's rows of dots and its "Monsieur N....." can be filled, all as probable only: *monsieur de Vale[nce]* (p192.26; the signs give *ualel*), *un chef [de] part* (p192.35), *pour le reser[v]er et* (p194.11).
- *scai pour uray que* (p194.05) where the print has *dire pourray que*; *cougnois* (p194.36) where it has *craignois*.

**6. Cover words.** On these pages `may` = Vostre, `Januier` = Majesté, `Juno` = vous, `maia Januier` = Vostre Majesté, as before. `Juillet` (p194.04) and `Coram` (p. 192) stay open.

**Changes made to scripts after a first run.** `heldout_test.py` first ran with 3 shuffles instead of 100. Later the rule that names the state of a `?` was changed, because it had called a sign open wherever the existing line was shorter than the new one. Neither changes the test. The first draft of the reading differed from the decode in 52 lines, where it had smoothed the text; it was corrected to the decode.

## Corrected text of pp. 191-194 and split labels in the main files (25 Dec 2026, KubaFracek)

Done at the maintainer's request (review of pull request 3524). The work was done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer has checked it, and the images were not opened again for this step. **The key, found from the ciphertext alone, and the first transcription of all eight pages are by tttzqw (with Gemini 4 Carbon)**; the comparison with the print is by dudout; the letter has been in print since 1867 (Noailles), so no first reading is claimed.

**What changed.** `verification_kubafracek/build_main.py` makes the new files from the older ones and our corrected text (`--check` compares them with the files on disk).
- `key_bazin1573.tsv`: G01-G51 keep their codes and, but for G02, their values. **G02 (`//`) is c, no longer a null.** New codes G52-G88 for 37 shapes that had stood under a code of another shape or value. On pp. 191-194 each of the 73 codes used is one shape (`verification_kubafracek/main_labels.tsv` gives the older codes of each).
- `pp191_198_transcription.txt`, pp. 191-194: the corrected text. The ten missing lines stand after the line before them with an `a` (p192.18a, .19a, .29a, .32a, .38a, .41a, .45a, p193.37a, .40a, p194.48a), so no older line number moves. The file has no mark for a doubtful sign: 84 doubtful signs are in `verification_kubafracek/main_doubtful_signs.tsv`.
- Pp. 195-198: **not read again**, old labels, every older line unchanged, and the file says so. The two missing lines, p195.08a and p198.11a, are written with the old label each shape mostly had. At 8 of their signs that label has another value (I, nc, z, 6f, @, mh once each, 8b twice), so the decode is wrong there; the own signs are in `missing_lines.tsv`.
- Decryptions, cipher tokens and `validation.tsv` follow from these. In `pp189_190_decryption.md` four places change through `//` = c (p189.16 and p189.28 *comme*, p189.23 *dicte*, p189.20 *ccla*, which stays open); the transcription, reading and counts of pp. 189-190 are unchanged.
- `pp191_198_reading.md` and `pp191_198_translation.md`: pp. 191-194 from the corrected text; pp. 195-198 as before, with the quoted raw strings taken from the new decryption.
- The older files are in `main_files_before_2026-12-25/`. `print_check/align_print.py` and our scripts of 24 Dec read them there. `align_print.py` got `--main` for the present files and a numpy copy of its C part for computers without a compiler.

**Values fitted with the print open.** The last column of the key marks them: G02 `//` = c (seen in the decode first, settled with the print), G49 `sq` = x (also the older key's value), G55 `cb` = a, G59 `2L` = ee, G79 `lam` and G80 `wb` = s (or z, undecided), G81 `kl` = s, G83 `bD` = tt, G85 `dn` = uu. The held-out test of 24 Dec says nothing for these. The shape `i` was said there not to occur; it does, twice (p191.15, p191.16), and is written `?`.

**Old and new count** (`verify_bazin1573.py`, `build_main.py`, `verification_kubafracek/main_counts.py`; the old figures were reproduced first):

| | older files | main files now |
|---|---|---|
| lines, pp. 191-198 | 354 | 366 |
| tokens, pp. 191-198 | 15,496 | 16,269 |
| of these letter or null signs | 15,251 | 15,908 |
| cover and null words | 143 | 158 |
| `?` | 102 | 203 (106 mark the fold) |
| tokens, both letters | 16,015 | 16,788 |
| letters as in the 1867 print | 11,344 of 14,626 (0.776) | 13,621 of 15,852 (0.859) |
| the same, pp. 191-194 | 6,498 of 8,385 (0.775) | 8,527 of 9,323 (0.915) |
| the same, pp. 195-198 | 4,846 of 6,241 (0.776) | 5,094 of 6,529 (0.780) |
| cover words, test half | 42 of 54 (0.778) | 53 of 62 (0.855) |

`docs/_validate.py` (first 5,000 read tokens: pp. 189-190 and the start of the long letter): reading -1.920 per letter against -3.250 for the best key fitted to shuffled text, pass; with the older files -2.772 against -3.516 (figures of 5 Dec 2026).

The rise is not a test: the corrected text was finished with the print known. Without the fitted signs pp. 191-194 give 8,191 of 8,932 (0.917). Six lines of p. 193 are not in the print and count against the new figure. A sign for a double letter counts as two letters.

**The number of `?` rose** because the corrected text marks every line end that runs into the fold; the older file mostly passes over them.

**Cover words.** `vel` is none: at its two places (p194.44) the new transcription has the sign b = p (*apprest*, *apparence*). `Coram` (p192.29a) is new and open. One at p191.16 is not legible, one at p192.08 is cut by the fold. At p198.05 the image has `maia`, not `mars`; the main file still has `mars`, because pp. 195-198 wait for a new reading.

**Verifier.** `verify_bazin1573.py` failed on main before this change, because the `.gitattributes` we added on 24 Dec is not on its list of allowed files; it is allowed now. Its fixed counts are the new ones, and it also checks that the older files are whole and that pp. 195-198 differ from them only by the two added lines.

Unchanged: `fraction_read` (it counts pp. 189-190), all states, the frozen files in `verification/`.
