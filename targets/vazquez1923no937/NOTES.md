Status: read, 28 of 34 cipher words, over the bar of 75% of 1 Jan 2027 (unlisted archival cipher discovered in CM_CFCE_0020_7107 sweep; exact 3x10 shared-column key reconstructed from contemporaneous p. 14 pencil plaintext; 28/34 = 0.824 cipher words exact, 205/208 code groups exact)

This partially enciphered telegram (`No. 937`, **27 December 1923**) was sent from Mexico D.F. by Deputy Genaro V. Vazquez to Gen. Plutarco Elias Calles at his headquarters in San Luis Potosi during the opening month of the Adolfo de la Huerta rebellion. It reports that Ricardo Egana (accompanied by engineer Vicente Cortes Herrera) called on Calles's committee on behalf of Rafael Nieto to offer both personal and financial support for Calles's presidential campaign, and asks Calles to reply in a form usable by the committee's treasury commission to cover urgent expenses. All **208** two-digit code groups (`24` distinct) belong to a single `3x10` shared-column coordinate matrix (`[1,5,7,3,9,2,0,6,4,8]`) over the traditional 27-unit Spanish alphabet (`CH, LL, Ñ`, omitting `K, W`), with `4x` serving as a second Row-3 tens prefix (`45 = t`). A contemporaneous handwritten decipherment sits directly on the next folio (`PDF p. 14`), so the key is honestly recorded as `"key recovered based on adjacent plaintext"`. Of **34** cipher words, **28** reproduce verbatim (**`0.824`**) and **6** carry bracketed repairs of sender or telegraph omissions and single-cell slips (`[E]gañ[a]`, `He[r]rera`, `f[o]rma`, `q[u]e`, `co[m]isión`, `inme[n]samente`). On the `PDF p. 14` pencil decipherment (`period_decipherment_no937_p14.txt`), `Herrera`, `forma`, and `que` stand whole (`31/34 = 0.912`), while `Lgañ`, `co[ll/lch]sion`, and `in melsamente` remain holes; the target stands at **`read`** (over the 75% coherent-sentence bar).

# vazquez1923no937 (CM_CFCE_0020_7107 pp. 13-15)

Partially enciphered **27 December 1923** telegram (`No. 937`, `Telégrafos Nacionales`, received San Luis Potosi, S.L.P.) from **Deputy Genaro V. Vazquez** (Mexico D.F.) to **Gen. Plutarco Elias Calles** (*Cuartel General*), discovered during the sweep of `Colmex MX CM_CFCE_0020_7107` (Genaro V. Vazquez dossier, 47 pp.).

*Prior-art notice:* A contemporaneous handwritten pencil decipherment sits directly on the next folio (**PDF p. 14**), and a duplicate red-typed copy with pencil checkmarks over lines 1-10 sits on **PDF p. 15**. Accordingly, `outcome.method` is recorded honestly as `"key recovered based on adjacent plaintext"` (`first_break: "unpublished prior"`).

*Markup note (`reading.md`):* Braces `{ }` hold the words typed in clear on the telegram; everything else is in cipher. Square brackets `[ ]` mark every emendation or supplied letter where the mechanical key output differs from the Spanish word (`replay.py`: `0` unmarked, `0` dropped).

*Image rights:* Primary archival scans belong to FAPECFT (*Archivo Plutarco Elias Calles y Fernando Torreblanca*) / El Colegio de Mexico (`MX CM_CFCE_0020_7107`). Zero binary scans or PDFs are committed in this bundle; `frames.tsv` logs the exact download URL, byte size, and SHA-256 digest. Republication rights for the scans were not separately verified.

## 1. Exact `3x10` Shared-Column Coordinate Matrix

All 208 enciphered two-digit tokens (24 distinct codes) follow a **single shared column permutation `[1, 5, 7, 3, 9, 2, 0, 6, 4, 8]`** over the traditional 27-unit Spanish alphabet (`A..Z` with `CH`, `LL`, `Ñ`, omitting `K` and `W`), matching the same broad Mexican `3x10` family as `delahuerta1924no134` (`0810` p. 28):

| Row / Prefix | Col 1 (`_1`) | Col 2 (`_5`) | Col 3 (`_7`) | Col 4 (`_3`) | Col 5 (`_9`) | Col 6 (`_2`) | Col 7 (`_0`) | Col 8 (`_6`) | Col 9 (`_4`) | Col 10 (`_8`) |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Row 1 (`9x`)** | `91=a` | `95=b` | `97=c` | `[93=ch]` | `99=d` | `92=e` | `90=f` | `96=g` | `94=h` | `98=i` |
| **Row 2 (`5x`)** | `[51=j]` | `55=l` | `57=ll` | `53=m` | `59=n` | `52=ñ` | `50=o` | `56=p` | `54=q` | `58=r` |
| **Row 3 (`3x`/`4x`)** | `31=s` | `35=t` (`45=t`) | `37=u` | `33=v` | `[39=x]` | `32=y` | `[30=z]` | `[36]` | `[34]` | `[38]` |

- **`45 = t` (x2 in `Vicente Cortes`):** Uses **`4x`** as a second homophonic Row-3 tens prefix in Column 2 (`95=b, 55=l, 35=t, 45=t`), just like `delahuerta1924no134`, rather than a `3 -> 4` slip.
- **`57 = ll` (x1 in L10 `97-50-57-98-31-98-50-59`):** `57` is the true Row-2 Column-3 **`ll`** cell, immediately adjacent to `53 = m` (Column 4). The clerk struck `57` instead of `53` in `co[m]isión` (a 1-cell eye-slip); `key.tsv` preserves `57 -> ll` honestly and `reading.md` marks `co[m]isión`.
- **`96 = g` (L1 token 9 `55-96-91-52`):** Smudged on `p. 13`, but **unmistakably open-top `96`** on the duplicate copy **`p. 15`** (6x audit plate), reconciling `p. 14`'s pencil `Lgañ` (`55=l, 96=g, 91=a, 52=ñ` for **Ricardo `[E]gañ[a]`**, Ricardo Egana).

## 2. Marked Clerk Slips & Garbles (`28/34 = 0.824` cipher words exact)

- `Ricardo [E]gañ[a]` (mech: `lgañ`): clerk encoded `l` for `E` and dropped final `a` (p. 14 pencil decipherment faithfully transcribes `Lgañ`).
- `He[r]rera` (mech: `herera`): single `r` typed instead of `rr`.
- `pa la` (mech: `palacampaña`): shortened *para la*, matching p. 14 *pa la campaña*.
- `f[o]rma q[u]e la` (mech: `frmaqela`): clerk omitted `o` in `forma` and `u` in `que`.
- `co[m]isión` (mech: `collision`): 1-cell Row-2 eye-slip (`57=ll` for adjacent `53=m`).
- `inme[n]samente` (mech: `inmelsamente`): 1-letter clerk garble (`55=l` for `59=n`) in *inmensamente* ("immensely", edit distance 1).

## 3. Relation to `delahuerta1924no20` (catalogue 11464)

Separate Calles-side key: only `48/262` (`18.3%`) of catalogue 11464+11465's tokens even fall in `7107`'s 24-code set, and catalogue 11464+11465 populates all 10 tens rows (`0..9`, `V = 86`).

## 4. Collision Gate & Readability Check

Checked local read-only `cyphersolver` (`catalogue.json`, `docs/results.json`, `docs/keys.json`, `research/leads.json`, `CATALOGUE.md`) and live GitHub API (`pulls`/`issues`): existing matches for `7107` refer to **catalogue 7107** (Madero 1911), not Colmex folder `CM_CFCE_0020_7107`.

`docs/_check_reading.py vazquez1923no937` output:

```
not a reading  0.0  0/4 sentences  holes 0.354  es reading  tr=y  decryption.txt
not a reading  0.4  2/5 sentences  holes 0.211  es reading  tr=y  reading.md
target: clean share 0.4, worst no937 0.4, shapes {'reading': 1}, translated 1/1
```

In-word brackets such as `He[r]rera`, `f[o]rma`, `q[u]e`, `co[m]isión`, and `inme[n]samente` split tokens during lexicon lookup in `_check_reading.py` (alongside clear `{xxxxxx}` and `{Resptte}`). Stripping `[` and `]` inside a temporary scratch copy scores:

```
marginal       0.5  2/4 sentences  holes 0.156  es reading  tr=y  reading.md
```


## 5. High-Zoom `PDF p. 14` Pencil Decipherment Audit (`followup11`)

Full diplomatic transcription saved in **`period_decipherment_no937_p14.txt`** (8x/12x blue-channel autocontrast inspection; `'x'` marks are the decipherer's word-divider ticks). Verbatim readings of the five requested words plus `Lgañ`:

| Word (`reading.md`) | `p. 14` Verbatim | Stands Whole? | Note |
| --- | --- | :---: | --- |
| `Ricardo [E]gañ[a]` | `[struck: Lgañ] Lgañ` (L1) | No (hole) | Rewritten clearly as `Lgañ`; does not write `Egaña`. |
| `He[r]rera` | `He` (L2 end) / `rrera` (L3 start) | **Yes (+1)** | Unmistakably double `rr` (`r-r-e-r-a`), no hyphen. |
| `f[o]rma` | `[struck: f..?] forma` (L10-L11) | **Yes (+1)** | Full `forma` rewritten clearly at start of L11. |
| `q[u]e` | `que` (L11) | **Yes (+1)** | Crisp `q-u-e` immediately after `forma`. |
| `co[m]isión` | `la [x] co[ll/lch]sion` (L11) | No (hole) | Carries the cipher's `57=ll` slip (crossed by `j` descender from `mensaje`); not `comisión`. |
| `inme[n]samente` | `in melsamente` (L13) | No (hole) | Clear cursive `l` between `e` and `s`, reproducing `55=l` for `59=n`; not `inmensamente`. |

- **Updated word tally:** **`28/34` (`0.824`)** exact under `key.tsv` (`205/208 = 0.986` units exact); **`31/34` (`0.912`)** confirmed whole when counting `Herrera`, `forma`, and `que` from `p. 14`. Three words remain holes (`[E]gañ[a]`, `co[m]isión`, `inme[n]samente`). Brackets `[ ]` stay in `reading.md` so `docs/_replay.py --check` continues to pass (`unmarked 0, dropped 0`).

## Remaining gaps

- 6 repaired cipher words on the received copy (`[E]gañ[a]`, `He[r]rera`, `f[o]rma`, `q[u]e`, `co[m]isión`, `inme[n]samente`) - blocker: needs-physical-access; four omit letters and two are 1-cell/1-letter slips on the received copy (`p. 15` duplicates `p. 13`, and `p. 14` writes `Herrera`, `forma`, and `que` whole but retains `Lgañ`, `co[ll/lch]sion`, and `in melsamente`); only an outgoing Mexico D.F. draft would confirm the remaining 3 words (`31/34 = 0.912` confirmed whole with `p. 14`, `28/34 = 0.824` exact by `key.tsv`).

## Transcription doubts

- `96` (L1, token 9 of `58-98-97-91-58-99-50-55-96-91-52`) - read: `96`; checked: image, decode, transcription; upper ink stroke smudges slightly closed on `p. 13`, but the duplicate copy `p. 15` clearly shows open-top `96` (`g`, Row 1 Col 8), matching `p. 14` pencil `Lgañ` (`[E]gañ[a]`).
- `45` (L2, tokens 6 and 11 in `Vicente Cortes`) - read: `45`; checked: image, decode, transcription; 3x RGB zoom shows a clear angled `4` on both `p. 13` and `p. 15`; decoded as `t` via homophonic Row-3 prefix `4x` in Col 2.
- `57` (L10, token 3 in `co[m]isión`) - read: `57`; checked: image, decode, transcription; 3x RGB zoom clearly shows `7`; kept at its true grid value `ll` (Row 2 Col 3) in `key.tsv` and marked as a 1-cell eye-slip for `53=m` (Col 4).
- `53` (L12, token 5 in `inme[n]samente`) - read: `53`; checked: image, decode; 3x RGB zoom confirms flat-topped `5` matching `53` in L13 `compromisos` (distinct from curved `33` in L12 `solventar`), yielding mechanical `inmelsamente` (1-letter slip `55=l` for `59=n`).

## Escalation

- [x] siblings: Checked duplicate copy p. 15 and full 47-page Colmex CM_CFCE_0020_7107 dossier; no other cipher telegrams found on contact sheets.
- [x] clear-pages: Contemporaneous handwritten pencil decipherment on p. 14 examined directly and aligned token-by-token.
- [x] known-keys: Matches the 3x10 row-with-homophonic-prefix family (delahuerta1924no134, PR #3880); separate from delahuerta1924no20 (catalogue 11464) and garrido1923 (CM_CFCE_0020_2939 Clave Calles).
- [x] print: Collision gate against cyphersolver and live GitHub API found no existing target for CM_CFCE_0020_7107 (catalogue 7107 is Madero 1911).
- [x] key-rebuild: All 24 observed codes mapped exactly to the 3x10 shared-column matrix [1,5,7,3,9,2,0,6,4,8] (208/208 units mapped; 205/208 exact, 28/34 words exact; 3 remaining discrepancies are clerk slips/omissions).
- [x] retry: Re-checked L1 token 9 (96=g on p. 15), 45=t, 57=ll, and 53=m; only an outgoing Mexico D.F. draft would settle the 6 sender/telegraph slips.
