# Le Figaro, L. C. 15

Status: read in part (34/80 words = 42.5% exact in replay across 9 notices; 310/315 units exact; 1880 notices are heavily abbreviated expansions).

The two September 1879 messages repeat BIEN T’ADORE. The spacing is editorial. This is the earlier system, separate from the second key in issue #2039. The edited reading follows Daniel Navarro Leiva for 5370. The literal table follows Reinhard.

9 notices, 34 of 80 words exact in replay (310/315 units exact) cipher words read. Each bracketed word counts as a hole. The short-text rule is applied to each notice separately. It allows up to two holes.

Read continuous letters and digits under Reinhard’s first LC15 table. Both 0 and o can represent S. Both 5 and y give M here.

Reinhard (aureleindicia) published the [transcriptions](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/transcriptions.tsv), [readings](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md) and [key rules](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/verifier.py). The last link implements tables named in [Müller’s index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) and extensions documented by Reinhard. Parallel readings by Daniel Navarro Leiva are linked where available.

Catalogue | Print | Prior work | Sure words | Reading
---|---|---|---|---
[5859](https://cyphersolver.com/solve/5859.html) | [18790917-LC15](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790917-LC15.jpg) · [Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18790917) | [Reinhard](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L45) · [Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1879-1881%20L.%20C.%2015%20family/Mercredi%2017.9.1879%20-%2018790917-LC15.md) | [6/7](notices/5859/decryption.tsv) | Lu lettre, merci. [Vais] très bien. T’adore.
[5861](https://cyphersolver.com/solve/5861.html) | [18790924-LC15](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790924-LC15.jpg) · [Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18790924) | [Reinhard](https://github.com/aureleindicia/figaro-cryptogrammes/blob/06406c39cfd0134eeebd78b38658706cadb890f5/dechiffrements/CATALOGUE.md#L46) · [Navarro Leiva](https://github.com/Dani-Navarr0/Ciphers/blob/7db9e9ec16bdc30110f2cb9e1fcc2b0c4000c996/Solved/Le%20Figaro/1879-1881%20L.%20C.%2015%20family/Mercredi%2024.9.1879%20-%2018790924-LC15.md) | [4/6](notices/5861/decryption.tsv) | Bénis lett[r]es, consolent. [Vais] bien. T’adore.

## Transcription doubts

- 5859. read: mais → [Vais]. checked: image, decode, transcription. The 5 of 5370 gives M under Reinhard’s table. Navarro Leiva reads V instead. Navarro Leiva’s VAIS is a better fit before TRÈS BIEN. The literal output here retains MAIS and both instances of VAIS are counted as holes.
- 5861. read: lettes → lett[r]es, mais → [Vais]. checked: image, decode, transcription. The printed form LETTES has no R. As in 5859, 5370 gives MAIS under Reinhard and VAIS under Navarro Leiva.

## Remaining gaps

- too-short: 5859 mais → [Vais].
- too-short: 5861 lettes → lett[r]es, mais → [Vais].

## Escalation

- [x] print and known-keys. Compared the Gallica crops with the published transcriptions and reapplied the tables.
- [x] siblings. Compared recurring groups in the published series where available.
- [n/a] clear-pages. These are short newspaper notices.

## Reproduction

Run `python3 targets/figaro1879lc15/replay.py` and `python3 docs/_replay.py figaro1879lc15 --check` from the repository root.

Each notice is one logical line. In print.txt braces delimit text outside the cipher, including headings and clear signatures. Line wraps, spacing and punctuation are normalized. In transcription.txt double brackets group the signs of one word, with each sign prefixed by its table. The decryption lists the literal output beside the reading. Accents, apostrophes and punctuation are editorial. A blank key value gives ?.

Andrew Aymeloglu requested the checks. OpenAI Codex (GPT-6) compared the images and prior readings, wrote the code and prepared the texts and translations. Gemini 4 Neon made a blind transcription. Codex and Gemini reviewed the proposed readings. No human sign check is claimed.

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller’s public crops are linked only. No order, login, agreement to special terms or separate reuse permission.

Crop SHA-256

~~~
8c25f6de76a4b9c4a07c5c6611f866d18e9041de8be10a5b636553396d61a377  18790917-LC15.jpg
a7caba8b6787151dc798af5b40addc3075a65a8a536bd55634112b043de64018  18790924-LC15.jpg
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
- **L. C. 15 notices still outside this folder**: #5568, #5574, #5577, and 15 Oct / 21 Oct 1879.
