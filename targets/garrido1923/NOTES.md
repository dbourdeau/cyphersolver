Status: partial (unclaimed CM_CFCE_0020_2939 p. 5 decoded via sibling Clave Calles from pp. 21-24 / p. 29 DESCIFRADO; 9/15 = 0.600 cipher words exact, 94/101 replay units aligned, 93/101 positional)

This enciphered **13 December 1923** telegram (`292`) was sent from Mexico D.F. by **Gen. Plutarco Elias Calles** to **Lic. Tomas Garrido Canabal** (Governor of Tabasco, Villahermosa) shortly after the outbreak of the Adolfo de la Huerta rebellion. Calles assures Garrido that the Veracruz region will be pacified within ten days because Guadalupe Sanchez's rebellion is not serious. No decipherment exists on file for `p. 5`, but a longer sibling dispatch **`pp. 21-24`** (`22 Dec 1923`, duplicate copy **`pp. 25-28`**) in the same folder carries a typed **`DESCIFRADO`** on **`p. 29`** confirming the 4-row `M = 26` **`Clave Calles`** table (`O-Y-Y-Y` `[14, 24, 24, 24]`). A pixel-checked extract of `pp. 21-24` and the verbatim `p. 29` `DESCIFRADO` are bundled in **`sibling_pp21_24_alignment.tsv`**. On `p. 5`, Rows 1-3 remain fixed (`O-Y-Y`), while Row 4 (`79-100`) steps through three shifts (`Y` `+24` -> `Z` `+25` -> `A` `+0`), alongside two single-code slips (`28=z` for `29=a`, `58=d` for `55=a`). Under fixed `O-Y-Y-A`, `9/15` (`0.600`) cipher words are exact (`94/101` units aligned by replay, `93/101` positional), so the target is honestly classed **`read in part`**. Because the 101-token sample spans 50 types (`2.02` tokens/type), `docs/_validate.py` returns **`verdict: underdetermined`** (`shuffled refit -2.589 > reading -3.109, z = -4.2, p = 1.0`); verification rests on **`contemporary decipherment`** and **`key confirms`** from `pp. 21-24` / `p. 29`.

# garrido1923 (CM_CFCE_0020_2939 p. 5)

Enciphered **13 December 1923** telegram (`292`) from **Gen. Plutarco Elias Calles** (Mexico D.F.) to **Lic. Tomas Garrido Canabal** (Governor of Tabasco, Villahermosa), sent via **Clave Calles**.

*Markup note (`reading.md`):* Braces `{ }` hold the words typed in clear on the telegram; everything else is in cipher. Square brackets `[ ]` mark every letter where the mechanical `O-Y-Y-A` key output differs from the Spanish word (`replay.py`: `0` unmarked, `0` dropped).

*Image rights:* Primary archival scans belong to FAPECFT / El Colegio de Mexico (`MX CM_CFCE_0020_2939`). Zero binary scans or PDFs are committed in this bundle; `frames.tsv` logs the exact download URL, byte size, and SHA-256 digest. Republication rights for the scans were not separately verified.

## 1. Key (`Clave Calles`, `M = 26`, `start = 1`, `00 = 100`)

- Row 1 (`01-26`): shift `+14` (`O`)
- Row 2 (`27-52`): shift `+24` (`Y`)
- Row 3 (`53-78`): shift `+24` (`Y`)
- Row 4 (`79-100`): fixed `O-Y-Y-Y` (`+24`) on sibling `pp. 21-24` (`sibling_pp21_24_alignment.tsv`, including `00=t`, `81=a`, `85=e`, `89=i`, `92=l`, `95=o`, `98=r`). On `p. 5`, Row 4 progresses through three shifts:
  1. **`S1[3..12]` -> `Y (+24)`:** `84=d` (`pue[d]o`), `81=a` and `98=r` (`asegur[ar]le`)
  2. **`S1[18..22]` -> `Z (+25)`:** `99=t` (`den[t]ro`), `83=d` and `88=i` (`[di]ez`)
  3. **`S1[37]..S2[39]` -> `A (+0)`:** `10/10` exact (`79=a, 81=c, 87=i, 81=c, 96=r, 83=e, 94=p, 98=t, 79=a, 79=a`)
- **Two 1-code slips outside Row 4:** `S1[33]` `28=z` (for `29=a`, Row 2) in `qued[a]ra`, and `S2[12]` `58=d` (for `55=a`, Row 3) in `guad[a]lupe`.

## 2. Other Cipher Pages in `CM_CFCE_0020_2939`

- `pp. 21-24` (`274-277`, 22 Dec 1923, Garrido -> Calles, `O-Y-Y-Y`, `~650+` codes, `p. 29` `DESCIFRADO`) + duplicate copy `pp. 25-28`. Key lines and verbatim `p. 29` `DESCIFRADO` are bundled in `sibling_pp21_24_alignment.tsv`.
- `p. 70` (`231`, 10 Nov 1924, Garrido -> Calles, Queretaro): `69`-letter simple substitution with pencil plaintext (*"acabo saber esposa fernando segovia pidio amparo ante juez distrito tehuantepec"*).

## 3. Collision Gate, Validation & Readability Check

Local `cyphersolver` and live GitHub API confirm `CM_CFCE_0020_2939` is unclaimed (`issue #3388` covers folder `2938`, not `2939`).

`docs/_validate.py`: **`verdict: underdetermined`** (101 tokens, 50 types, 2.02 tokens/type; reading `-3.109` vs random keys `-6.478`, `z = 7.2`, and **shuffled refit `-2.589` > reading `-3.109`, `z = -4.2`, `p = 1.0`**). Accordingly, `outcome.verification` lists only `["contemporary decipherment", "key confirms"]` (neither `"matched control"` nor `"statistical test"`).

`docs/_check_reading.py garrido1923` output:

```
marginal       0.6  3/5 sentences  holes 0.103  es unspaced  tr=y  decryption.txt  [read in part]
not a reading  0.333  1/3 sentences  holes 0.321  es reading  tr=y  reading.md  [read in part]
target: clean share 0.6, worst p5 0.6, shapes {'unspaced': 1}, translated 1/1
```

## Remaining gaps

- 6 emended words in `p. 5` (`pue[d]o`, `asegur[ar]le`, `den[t]ro`, `[di]ez`, `qued[a]ra`, `guad[a]lupe`) - blocker: needs-physical-access; Row 4 steps `Y (+24)` (`S1[3..12]`) -> `Z (+25)` (`S1[18..22]`) -> `A (+0)` (`S1[37]..S2[39]`) plus two 1-code slips (`28` for `29`, `58` for `55`); original draft or key sheet needed to confirm.

## Transcription doubts

- `84` (L1, token 4 in `pue[d]o`) - read: `84`; checked: image, decode; 2x zoom confirms `84` (`f` under `A`, `d` under `Y`).
- `81` and `98` (L2, tokens 5-6 in `asegur[ar]le`) - read: `81-98`; checked: image, decode; 2x zoom confirms `81-98` (`a-r` under `Y`, `c-t` under `A`).
- `99`, `83`, and `88` (L2-L3 in `den[t]ro [di]ez`) - read: `99`, `83`, `88`; checked: image, decode; clear on 2x zoom, matching `t-d-i` under Row-4 shift `Z (+25)`.

## Escalation

- [x] siblings: CM_CFCE_0020_2939 pp. 21-24 (22 Dec 1923, Garrido -> Calles, O-Y-Y-Y) and duplicate copy pp. 25-28 carry typed DESCIFRADO p. 29 (verified in bundled sibling_pp21_24_alignment.tsv); p. 70 is a separate Nov 1924 letter cipher with pencil plaintext.
- [x] clear-pages: Full 71-page Colmex 2939 sweep completed; no clear copy of p. 5 exists on file.
- [x] known-keys: Clave Calles 4-row M=26 table (O-Y-Y-A on p. 5 L4-L8, Y=+24 on S1[3..12] & pp. 21-24, Z=+25 on S1[18..22]); separate from delahuerta1924no20 (0810 p. 45) and vazquez1923no937 (7107 pp. 13-15).
- [x] print: Unclaimed in cyphersolver and GitHub API (issue #3388 covers folder 2938, not 2939).
- [x] key-rebuild: All 4 row shifts recovered from sibling pp. 21-24 / p. 29 DESCIFRADO and applied to p. 5 (9/15 cipher words exact; 94/101 replay units aligned, 93/101 positional under fixed O-Y-Y-A).
- [x] retry: Re-check only if the original Dec 1923 Clave Calles key sheet or p. 5 draft surfaces in FAPECFT or Tabasco archives to settle the 3-step Row-4 shift (Y -> Z -> A) and two 1-code slips.
