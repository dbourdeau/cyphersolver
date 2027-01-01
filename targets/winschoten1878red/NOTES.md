# Editorial ROT13 replies in *Winschoter courant* (1 May and 8 May 1878)

Status: read in part (29 Dec 2026). Two editorial responses in *Winschoter courant* (Winschoten, Groningen) — the 1 May 1878 `Correspondentie.` notice (p. 5, col. 3; 20 cipher words, 106 letters) and three enciphered phrases embedded in the 8 May 1878 editorial footnote to H. J. W. Booms's letter (p. 3, col. 2; 8 cipher words, 46 letters) — totalling 28 cipher words (152 cipher letters). Under standard 26-letter ROT13 (`a-m` <-> `n-z`, with `d <-> q` and `k <-> x` active), **24 of 28 cipher words (85.7%)** and **148 of 152 cipher letters (97.4%)** come out verbatim from the native scans alone. All four remaining word holes are single-letter letterpress typesetting slips verified at 3x native magnification: three compositor turned-`n` sorts (printing `u` for `n` in `xua`, `junebz`, and `zunxg` on 1 May) and one wrong letter (`r` for `v` in letter-spaced `f b h f  c y r` on 8 May). Key state: recovered from the ciphertext alone. No earlier published reading was found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Related folder (different key): these two editorial replies directly answer the anonymous 20 April 1878 French personal advertisement `SENAF.` (`targets/winschoten1878/`), which used a **modified** ROT13 leaving `d` and `q` fixed (`d -> d`, `q -> q`) and encoding `l` as `ij`/`y`. Because the editor used **standard** 26-letter ROT13 (`d <-> q`, `k <-> x`), the two keys are packaged in separate folders linked both ways.

## The notices

| Doc | Issue | Page & column | Context | Language | Cipher words | Exact from scan alone | Holes | Read before us |
|---|---|---|---|---|---:|---:|---:|---|
| `1878-05-01` | Wed 1 May 1878 | p. 5, col. 3 | `Correspondentie.` reply (`RED.`) | Dutch | 20 | 17 (85.0%) | 3 | no |
| `1878-05-08` | Wed 8 May 1878 | p. 3, col. 2 | Editorial footnote on Booms letter (`DE RED.`) | Dutch + French | 8 | 7 (87.5%) | 1 | no |
| **All** | **1–8 May 1878** | **2 issues** | — | **Dutch, French** | **28** | **24 (85.7%)** | **4** | **no** |

Note on `1878-05-08`: at 8 cipher words with 1 hole (`7/8 = 87.5%`), the second notice individually meets the repository's short-text floor (`< 40` cipher words and `<= 2` holes; `floor_used: true` in `profile.json`), while the 1 May notice has 3 turned-`n` holes (`17/20 = 85.0%`), placing the combined package in the partial-reading class.

## How the cipher works

Standard 26-letter ROT13 (`a <-> n`, `b <-> o`, ..., `m <-> z`, `key.tsv`). Unlike the 20 April `SENAF.` notice (`targets/winschoten1878/`), which left `d` and `q` fixed, the editor shifted every letter by 13 places:

- `q -> d` in all four occurrences (`jbeqra` = *worden*, `nqiregragvr` = *advertentie*, `qr` = *de*, `orxraq` = *bekend*);
- `x -> k` in all three occurrences (`xua` = *k[a]n*, `zunxg` = *m[a]akt*, `orxraq` = *bekend*);
- `l -> y` in `fpuelire` = *schryver* (standard 19th-century Dutch spelling of *schrijver*).

Worked line from the 1 May 1878 `Correspondentie.` scan (line 1, `Urg orjhfgr Senafpur oevrswr xua nyyrra trcynngfg`):

| Cipher | Letter by letter (`key.tsv`) | Mechanical decode | Plain Dutch |
|---|---|---|---|
| `Urg` | `U->H, r->e, g->t` | `Het` | *Het* |
| `orjhfgr` | `o->b, r->e, j->w, h->u, f->s, g->t, r->e` | `bewuste` | *bewuste* |
| `Senafpur` | `S->F, e->r, n->a, a->n, f->s, p->c, u->h, r->e` | `Fransche` | *Fransche* |
| `oevrswr` | `o->b, e->r, v->i, r->e, s->f, w->j, r->e` | `briefje` | *briefje* |
| `xua` | `x->k, u->h, a->n` | `khn` | *[kan]* (turned `n` printed as `u`) |
| `nyyrra` | `n->a, y->l, y->l, r->e, r->e, a->n` | `alleen` | *alleen* |
| `trcynngfg` | `t->g, r->e, c->p, y->l, n->a, n->a, g->t, f->s, g->t` | `geplaatst` | *geplaatst* |

## What was happening

- **1 May 1878 (`Correspondentie.`).** Eleven days after publishing the anonymous French cipher advertisement `SENAF.` (`targets/winschoten1878/`), the editor of *Winschoter courant* placed a three-line ROT13 reply in the `Correspondentie.` column: *"Het bewuste Fransche briefje kan alleen geplaatst worden als advertentie. En waarom maakt zich de schrijver niet aan ons bekend? RED."* ("The French note in question can only be placed as an advertisement. And why does the writer not make himself known to us? — ED."). Someone had evidently tried to submit a follow-up French note to the editorial correspondence column without paying for an advertisement.
- **8 May 1878 (editorial footnote on H. J. W. Booms's letter).** Seeing `"het Fransche briefje"` in the 1 May column, **H. J. W. Booms** of Bellingwolde — who had solved the 20 April `SENAF.` notice and mailed a private warning postcard to the editorial office to forward to the anonymous writer — wrote a column-length letter on cryptography dated 4 May 1878 (*Over geheim schrift*, citing Kasiski 1863 and Avé-Lallemant 1875), asking whether the editor's reference meant his postcard. At the bottom of Booms's printed letter, the editor added a playful reassurance slipping three ROT13 phrases into plain Dutch: `"urg Senafpur oevrswr"` (*het Fransche briefje*, "the French note") was not Booms's postcard; the postcard had been forwarded promptly `"f b h f  c y r"` (*sous pl[i]*, "under sealed cover") to its destination — `"Zrg zvamnzr nnaoriryvat"` (*Met minzame aanbeveling*, "With kind regards").

## The key

`key.tsv` is standard 26-letter ROT13 (`a <-> n` through `m <-> z`). `derive_key.py --check` scores all 26 Caesar shifts and all 13 single-pair fixed-point ROT13 variants (39 candidates) on the raw ciphertext using `nl-modern` order-4 character LM (`lang/lm.py`), recovering `caesar_13` (`key.tsv`) automatically ahead of `winschoten1878`'s `d=d, q=q` variant and `wolhouden1879`'s `d=d, k=k` variant.

## Slips of the print

Four single-letter compositor errors (`slips.tsv`) are marked with `[ ]` in the readings:

- `1878-05-01`, line 1, `xua` -> `khn` (`[kan]`): upside-down metal sort (turned `n`, printing `u` for `n`).
- `1878-05-01`, line 2, `junebz` -> `wharom` (`[waarom]`): turned `n` printing `u` in position 2 (position 3 `n` is upright).
- `1878-05-01`, line 2, `zunxg` -> `mhakt` (`[maakt]`): turned `n` printing `u` in position 2 (position 3 `n` is upright).
- `1878-05-08`, line 4, `f b h f  c y r` -> `s o u s  p l e` (`sous [pli]`): compositor set `r` for `v` in letter-spaced type.

## How it was found

1. Follow-up SRU searches of *Winschoter courant* (April–June 1878) for `"Senaf"`, `"fransche briefje"`, `"geheim schrift"`, and `Correspondentie` after recovering `targets/winschoten1878/` located both the 1 May 1878 `Correspondentie.` reply and H. J. W. Booms's 8 May 1878 letter with the editor's ROT13 footnote on 29 December 2026.
2. Native-resolution JP2 scans of both pages (`3432x6056` px and `4586x6037` px) were downloaded from `resolver.kb.nl` (`sources.tsv`), transcribed directly from magnified native crops, and re-transcribed completely blind in a second AI pass.
3. The blind second transcription caught the compositor's turned-`n` sorts (`xua`, `junebz`, `zunxg`) that mental expectation had glossed over on the first pass; 3x lossless native comparison strips directly beside upright `n` and true `u` (`Senafpur`, `mvpu`) confirmed `xua`, `junebz`, and `zunxg` (with char 3 of `zunxg` upright `n`).

## Checks

- `derive_key.py --check`: automatically selects `caesar_13` (`-2.60231 nats/char`) over all 25 other shifts and all 13 fixed-pair ROT13 variants on `nl-modern`, beating `winschoten1878`'s `rot13_fix_dq` by `+0.70834 nats/char` and `rot13_fix_kx` by `+0.23885 nats/char`.
- `decode.py --check`: reproduces `decryption_1878-05-01.txt` and `decryption_1878-05-08.txt` and confirms 24 of 28 cipher words (85.7%) exact under `key.tsv`, with all 4 slips matched in `slips.tsv`.
- `docs/_replay.py winschoten1878red --check`: confirms 24 of 28 cipher words exact (85.7%), 148 of 152 letters exact (97.4%), 4 marked, 0 unmarked silent differences (`reproduces (every difference marked)`).
- `docs/_validate.py winschoten1878red`: `verdict: pass` on `validation.tsv` against `nl-modern` (152 tokens, 24 types, 6.33 tokens/type; reading `-2.602`, polyphony `0.0`; Null 1 random keys `-7.113 +/- 0.482`, `z = +9.4`, `p = 0.005`; Null 2 shuffled refit `-4.093 +/- 0.152`, max `-3.841`, `z = +9.8`; annealer power `-3.320`).
- `control.py`: 5,000-trial random monoalphabetic permutation control on `nl-modern` (`obs = -2.60231` vs null `-7.57786 +/- 0.57000`, `z = +8.73`, `p = 0.0`).
- `docs/_check_profile.py winschoten1878red`, `docs/_check_reading.py winschoten1878red`, `docs/_check_terms.py`, and `docs/_check_writeup.py winschoten1878red`: checked locally.

## Transcription doubts

- `1878-05-01`, `xua` (line 1, char 2), `junebz` (line 2, char 2), and `zunxg` (line 2, char 2) — read: `u` (turned `n`); checked: image (3x lossless native comparison strip beside `Senafpur` and `mvpu`), decode, transcription (second blind AI transcription); each has an open top with two separate top serifs and a closed curved bottom matching `u` in `Senafpur` and `mvpu` rather than upright `n` immediately beside it in `nyyrra`, `junebz` (char 3), and `zunxg` (char 3). Recorded faithfully as `u` and bracketed as compositor slips in `reading_1878-05-01.md`.
- `1878-05-08`, `oevrswr` (line 2, char 4) — read: `r`; checked: image (3x lossless native crop), decode, transcription (second blind AI transcription); worn upper-right shoulder on an x-height stem with no dot above (ruling out `i`) and x-height ruling out `l`.
- `1878-05-08`, `cyr` (line 4, letter-spaced `c y r`) — read: `cyr`; checked: image (4x lossless native crop), decode, transcription (second blind AI transcription); unmistakable `r` with top-right hook, confirming a single-letter compositor slip for `v` (`cyv` = *pli*).

## Remaining gaps

- `[kan]` (`1878-05-01`, `xua`), `[waarom]` (`1878-05-01`, `junebz`), `[maakt]` (`1878-05-01`, `zunxg`), and `[pli]` (`1878-05-08`, `cyr`): 4 words, blocker: needs-physical-access. Three are compositor turned-`n` sorts (upside-down metal `n` printing `u`) and one is a single-letter misprint (`r` for `v`); only the lost 1878 manuscript copy from the *Winschoter courant* editorial desk could document the uncorrupted handwritten draft.

## Escalation

- [x] siblings: searched *Winschoter courant* (`ppn=43224221X`, all of 1878) across `Correspondentie`, `"Senaf"`, `"fransche briefje"`, `"geheim schrift"`, and ROT13 vocabulary; no further editorial cipher replies found (the preceding 20 April 1878 `SENAF.` notice uses modified ROT13 `d=d, q=q` and is packaged in `targets/winschoten1878/`).
- [x] clear-pages: checked all April–July 1878 *Winschoter courant* issues; no printed plaintext of either editorial reply appeared.
- [x] known-keys: standard ROT13 recovered from ciphertext alone (`derive_key.py`).
- [x] print: web searches, KB Delpher searches, and repository checks found no earlier reading.
- [x] key-rebuild: complete (`derive_key.py`, `key.tsv`).
- [x] retry: every letter verified on 3x–4x lossless native crops with a separate blind AI transcription.

## Prior art

Searches on 29 December 2026 across this repository's targets, catalogue, open and closed issues and pull requests, KB Delpher, and the open web (`"orjhfgr"`, `"Senafpur"`, `"nnaoriryvat"`, `"Winschoter courant"` + `"geheim schrift"`) found no earlier reading of either editorial ROT13 reply.

## Sources and licence

`sources.tsv` records the KB Delpher persistent identifiers (`MMRHCG03:163371035:mpeg21:a00016`, `MMRHCG03:163371037:mpeg21:a00009`), resolver URLs, and SHA-256 checksums of both native JP2 page scans (`3432x6056` px and `4586x6037` px). Both issues date from 1878 (public domain; digitized by the Koninklijke Bibliotheek / Groninger Archieven via Delpher). No newspaper image is committed to this folder.

## Files

`transcription_1878-05-01.txt`, `transcription_1878-05-08.txt`, `decryption_1878-05-01.txt`, `decryption_1878-05-08.txt`, `reading_1878-05-01.md`, `reading_1878-05-08.md`, `translation_1878-05-01.md`, `translation_1878-05-08.md`, `key.tsv`, `slips.tsv`, `sources.tsv`, `validation.tsv`, `decode.py`, `derive_key.py`, `control.py`, `replay.py`, `replay.tsv`, `replay.json`, `NOTES.md`, `profile.json`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery in KB Delpher, native-scan transcription, second blind AI transcription, ciphertext-only key recovery, statistical validation, reading, and translation. No person has compared the letters with the scan yet.
