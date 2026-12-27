# Le Figaro, L. C. 15

Status: no write-up (read in part from existing decipherment; 57/141 words exact in replay, 510/534 units, 0 open codes; 39/141 unbracketed words; 5568, 5574, 5577, 5868 and 5683 decoded, not read)

The two September 1879 messages repeat BIEN T’ADORE. The spacing is editorial. This is the earlier system, separate from the second key in issue #2039. The edited reading follows Daniel Navarro Leiva for 5370 and for the digraph signs `i = ou` and `l = eu` (and singleton `n = z`). The literal table follows Reinhard for single letters (`5 = m`).

16 notices, 57 of 141 cipher words exact in `docs/_replay.py` (510/534 units, 0 open codes; 39 of 141 unbracketed words in `replay.py`). Each bracketed word counts as a hole in `replay.py`, whereas `docs/_replay.py` counts literal matches (including `M.B.` initials and bracketed literal spans) as exact. In 5568, 5574, 5577, 5866 and 5683 the `M.B.` initials are bracketed. The short-text rule is applied to each notice separately. It allows up to two holes.

Read continuous letters and digits under Reinhard’s first LC15 table, extended by Daniel Navarro Leiva’s digraph signs `i = ou` and `l = eu` and singleton `n = z` (7 December 2026). Both 0 and o represent S. Both 5 and y give M in `key.tsv` (Navarro Leiva reads `5 = V`).

Reinhard (aureleindicia) published the [transcriptions](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/transcriptions.tsv), [readings](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md) and [key rules](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/verifier.py). The last link implements tables named in [Müller’s index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) and extensions documented by Reinhard. Earlier readings of all notices in this folder by Daniel Navarro Leiva (dated 7 December 2026) are published in [`Solved/Le Figaro/1879-1882 L. C. 15 family`](https://github.com/Dani-Navarr0/Ciphers/tree/main/Solved/Le%20Figaro).

Catalogue | Print | Prior work | Sure words | Reading
---|---|---|---|---
[5859](https://cyphersolver.com/solve/5859.html) | [18790917-LC15](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790917-LC15.jpg) · [Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18790917) | [Reinhard](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L45) · [Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1879-1881%20L.%20C.%2015%20family/Mercredi%2017.9.1879%20-%2018790917-LC15.md) | [6/7](notices/5859/decryption.tsv) | Lu lettre, merci. [Vais] très bien. T’adore.
[5861](https://cyphersolver.com/solve/5861.html) | [18790924-LC15](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790924-LC15.jpg) · [Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18790924) | [Reinhard](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L46) · [Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1879-1881%20L.%20C.%2015%20family/Mercredi%2024.9.1879%20-%2018790924-LC15.md) | [4/6](notices/5861/decryption.tsv) | Bénis lett[r]es, consolent. [Vais] bien. T’adore.

## Transcription doubts

- 5859. read: mais → [Vais]. checked: image, decode, transcription. The 5 of 5370 gives M under Reinhard’s table. Navarro Leiva reads V instead. Navarro Leiva’s VAIS is a better fit before TRÈS BIEN. The literal output here retains MAIS and both instances of VAIS are counted as holes.
- 5861. read: lettes → lett[r]es, mais → [Vais]. checked: image, decode, transcription. The printed form LETTES has no R. As in 5859, 5370 gives MAIS under Reinhard and VAIS under Navarro Leiva.
- 5846. read: `5io` (`mous`) → `[vous]`, `giui60` (`noujours`) → `[toujours]`. checked: image, decode. With `i = ou` (Navarro Leiva), `5io` gives `v-ou-s` (`m-ou-s` under `5 = m`) and `giui60` gives `n-ou-j-ou-r-s` (`g` printed for `9 = t`).
- 5866. read: `0l2` (`seul`) → `seul`, `mh675mn` (`ecrimez`) → `[écrivez]`, `5370` (`mais`) → `[vais]`. checked: image, decode. With `l = eu` (Navarro Leiva), `0l2` gives `s-eu-l` (exact) and `m` starts *écrivez* (confirming the writer is a man); `n = z` is a singleton and `5` gives `m` for `v`.
- 5868. read: `r6m54y` (`hremfm`) → `[open]`, `6m5mg` (`remen`) → `[revenu?]`. checked: image, decode. `r6m54y` remains unclear; `6m5mg` matches `5865` (`remenu` → `[revenu]`).
- 5683. read: `9iu` (`touj`) → `[Toujours]`, `oi44` (`souff`) → `[souffrant]`, `hm8` (`cep`) → `[cependant?]`, `y7imo98` (`miouestp`) → `[open]`, `2dgp` (`lund`) → `[lundi]`. checked: image, decode. Follows Navarro Leiva’s segmentation with `i = ou`.

## Remaining gaps

- too-short: 5859 mais → [Vais].
- too-short: 5861 lettes → lett[r]es, mais → [Vais].
- open-codes: 1880 notices (5569, 5570, 5571, 5572, 5573, 5578). Abbreviated telegraphic French words (7-10 marked expansions per notice) exceed the short-text 2-hole rule.
- open-codes: 5865 w13 (dgm0 = unes) and 3 slips. Unidentified referent unes plus [revenu], [baise], [tristement].
- too-short: 5568, 5574, 5577, 5868, 5683 (decoded, not read). All signs decode mechanically with `i = ou`, `l = eu`, and `n = z`, but telegraphic abbreviations and opaque spans (`pl9` = `deut` in 5577, `r6m54y` = `hremfm` in 5868, `y7imo98` = `miouestp` in 5683) remain bracketed.

## Escalation

- [x] print and known-keys. Compared the Gallica crops with the published transcriptions and reapplied the tables.
- [x] siblings. Compared recurring groups in the published series where available.
- [n/a] clear-pages. These are short newspaper notices.
- [x] print and known-keys: Reinhard's and Navarro Leiva's 1879–1881 readings compared.

## Reproduction

Run `python3 targets/figaro1879lc15/replay.py` and `python3 docs/_replay.py figaro1879lc15 --check` from the repository root.

Each notice is one logical line. In print.txt braces delimit text outside the cipher, including headings and clear signatures. Line wraps, spacing and punctuation are normalized. In transcription.txt double brackets group the signs of one word, with each sign prefixed by its table. The decryption lists the literal output beside the reading. Accents, apostrophes and punctuation are editorial. A blank key value gives ?.

Andrew Aymeloglu requested the checks. OpenAI Codex (GPT-6) compared the images and prior readings, wrote the code and prepared the texts and translations. Gemini 4 Neon made a blind transcription. Codex and Gemini reviewed the proposed readings. No human sign check is claimed.

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller’s public crops are linked only. No order, login, agreement to special terms or separate reuse permission.

Crop SHA-256

~~~
d8ec062caca04c70cfecff9114bcfb41c68af3addeb879846bd755e9f20910b2  18790809-LC15.jpg
8c25f6de76a4b9c4a07c5c6611f866d18e9041de8be10a5b636553396d61a377  18790917-LC15.jpg
a7caba8b6787151dc798af5b40addc3075a65a8a536bd55634112b043de64018  18790924-LC15.jpg
eb419fd461fdcc120d731a3baf1a33904ef263cb9a66d59e6b00800e503106d5  18791007-LC15.jpg
8f5ce9ba21bce054c20cfa42fda0513b348efe66a4a0603744a44e00fbd6f3fc  18791015-LC15.jpg
8a076769edda5e69bd1b5bdac8ba688f972de37a1ddb189ac258a0ea093c8f02  18791021-LC15.jpg
84f28122a9e371707fa02ba44b6730f608f35de5acc960fdf2bed41fcf004ac4  18800905-LC15.jpg
00c42c47ae13883475f1e78281d2c999a291dd57bfcb80beae15a48d83ad9bb7  18800912-LC15.jpg
cb164054933c7e3d1bac1edca702669184084158e85345e35df645d7e51df65f  18800919-LC15.jpg
50c42b5c7df8e41b44efd89e0a1c41075d766936f812b7b119bdbe7d49664a3b  18800926-LC15.jpg
874f77f7dd3d386890c8fdad14870a80f6ec5073686bc210324e988babeb66fb  18801003-LC15.jpg
1f1cd758fbb9632367ac123ccdaf1fa4d25b61aef9202933f70b6b29c8fcea6f  18801026-LC15.jpg
0dd2db89567b6b92f0a789697366fe1353fb0740e664bdca793694dea8ce1627  18810424-LC15.jpg
~~~

## Related notices

[Other print checks](comparisons/README.md) use related tables. They are excluded from the reading claim and word totals.

## Added 1880 L. C. 15 notices (`notices/5569`, `5570`, `5571`, `5572`, `5573`, `5578`)
- Extended `key.tsv` with `4=f`, `8=p`, `a=q`, `b=g`, `u=j`, and provisional singleton `r=h` (one occurrence in `5572` `chass[e]`; recorded as provisional).
- Moved `5571`, `5573`, and `5578` from `comparisons/README.md` into `notices/<id>/`; all six notices follow the series convention (expanded abbreviations bracketed as holes; no `crops/` republished).
- **`5569`:** `5 = v` (`Re[v][iens]`) is recorded as provisional (single occurrence in this notice, consistent with `5859` `[Vais]`).
- **`5570`:** `86355mgp` (`prammend`) remains open (`blocker: workable` / `too-short`); `5sys` decodes to `mbmb` under the table (Reinhard's string drops a letter).
- **`5572`:** `r = h` (`chass[e]`) is a provisional singleton; `nul chass` kept marked as an expansion.
- **`5573`:** Matches Reinhard's confirmed reading word-for-word (`read from existing decipherment`; transcription and verification by `agp1p7`).

### Catalogue 5865 (1879-10-07, L. C. 15)
- Prior art: Reinhard (`aureleindicia`) published a partial reading in `figaro-cryptogrammes/dechiffrements/CATALOGUE.md` line 319. This addition extends `LC15` with `q = x` (*exquises*) and reads `[revenu]` (`remenu`).
- Source: Didier Müller Gallica crop `18791007-LC15.jpg` (`https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18791007-LC15.jpg`, BnF Gallica `ark:/12148/cb34355551z/date18791007`).
- Extends `LC15` table with `q = x` (*exquises*, 10/14 words exact, 4 editorial/uncertain: `remenu` -> `[revenu]`, `baije` -> `[baise]`, `unes` -> `{unes?}`, `tristem` -> `[tristement]`).
- Transcription doubts:
  - `6m5mgd` (5865 w9) - read: `[revenu]`; checked: image, decode (`5=m` printed for `v`)
  - `s37um` (5865 w12) - read: `[baise]`; checked: image, decode (`u=j` in LC15 printed for `0/o=s`)
  - `dgm0` (5865 w13) - read: `{unes?}`; checked: image, decode (mechanical `unes`, unclear referent after *baise*)
  - `96709my` (5865 w14) - read: `[tristement]`; checked: image, decode (abbreviated `tristem`)
- Remaining gaps:
  - `5865 w13 (dgm0 = unes)` — unclear referent after *baise* (blocker: open-codes)

## Digraph signs `i = ou`, `l = eu`, singleton `n = z`, and consolidated notices (`5846`, `5866`, `5868`, `5683`; updates to `5568`, `5574`, `5577`)

- **Earlier readings:** Daniel Navarro Leiva (`Dani-Navarr0/Ciphers`, [`Solved/Le Figaro/1879-1882 L. C. 15 family`](https://github.com/Dani-Navarr0/Ciphers/tree/main/Solved/Le%20Figaro), dated 7 December 2026) published readings of all four newly consolidated notices (`5846`, `5866`, `5868`, `5683`) as well as `5568`, `5574`, and `5577`, establishing `i = ou`, `l = eu` (transcribed `1`), and `n = z`. Reinhard's `CATALOGUE.md` records literal strings for these notices.
- **Updates to `5568`, `5574`, `5577`:** Adding `i = ou` and `l = eu` to `key.tsv` resolves all seven previously open sign occurrences (`5568`: `5io` = `mous` `[vous]`, `9iu` = `touj` `[toujours]`, `gi5` = `noum` `[nouvelles]`; `5574`: `5io` = `mous` `[vous]`, `9iu` = `touj` `[toujours]`; `5577`: `pl9` = `deut` `[deut?]`, `4i` = `fou` `[fou?]`). All three remain `decoded, not read` with unchanged unbracketed exact counts (`2/10`, `1/9`, `0/9`).
- **Consolidated notices (PR #3775):**
  - **`5846` (1879-08-09):** `4/8` unbracketed exact words (`read in part`). `5io giui60` splits into `5io` (`mous` → `[vous]`) and `giui60` (`noujours` → `[toujours]`, `g` printed for `9`). Reading: *Triste sans [vous], [toujours] plus aimée, [mille] [baisers].*
  - **`5866` (1879-10-15):** `5/8` unbracketed exact words (`read in part`). With `l = eu`, `0l2` gives `seul` (exact) and `mh675mn` gives `ecrimez` (`[écrivez]`, `m` is the É of *écrivez*, confirming the writer is a man; `n = z` singleton). Reading: *Oncle mort, suis seul, [écrivez], [vais] bien. [M.B.]*
  - **`5868` (1879-10-21):** `2/9` unbracketed exact words (`cher`, `bon`; `decoded, not read`). Reading: *[Merci], cher [adoré], [quel] bon [open] [revenu?], [mille] [baisers].*
  - **`5683` (1881-04-24):** `0/8` unbracketed exact words (`decoded, not read`). With `i = ou` and Navarro Leiva's segmentation (`9iu | oi44 | hm8 | y7imo98 | 2dgp | pmot2 | 93p | ys`), `9iu` gives `touj` (`[Toujours]`), `oi44` gives `souff` (`[souffrant]`), and `2dgp` gives `lund` (`[lundi]`). Reading: *[Toujours] [souffrant], [cependant?] [open] [lundi]. [Désolé], [t’adore]. [M.B.]*
