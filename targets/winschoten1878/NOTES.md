# The SENAF notice in *Winschoter courant* (20 April 1878): French modified ROT13 (`d=d`, `q=q`, `ij=l`)

Status: read (29 Dec 2026). One anonymous ten-line personal rendezvous advertisement headed `SENAF.` in *Winschoter courant* (Winschoten, Groningen), Saturday 20 April 1878, p. 5, col. 2 (KB Delpher `MMRHCG03:163371032:mpeg21:a00024`), totalling 89 cipher words (355 cipher letter/digraph units). Under one fixed self-reciprocal monoalphabetic rule — 26-letter ROT13 (`a-m` <-> `n-z`) with the opposite pair `d` and `q` left fixed (`d -> d`, `q -> q`) and the Dutch digraph `ij` treated as `y` (`ij -> l`) — **85 of 89 cipher words (95.5%)** come out verbatim from the native scan alone, with four single-letter printing or encipherment slips (`ija` -> `ln` for `[la]`, `ibuf` -> `vohs` for `[vous]`, `zreperdi` -> `mercredv` for `[mercredi]`, and `pbaabr` -> `connoe` for `[connue]`). Key state: recovered from the ciphertext alone. No earlier published reading was found.

Related folder (different key): the editor of *Winschoter courant* replied to this notice and to a reader's letter on 1 May and 8 May 1878 using **standard 26-letter ROT13** (`d <-> q`, `k <-> x`); those two editorial replies are filed separately under `targets/winschoten1878red/`.

## How the cipher works

The alphabet is split into two halves of thirteen letters (`a`–`m` paired with `n`–`z`, standard ROT13), with two period Dutch adaptations:

1. **Fixed pair `d = d`, `q = q`:** in the two-row ROT13 table, `d` stands directly above `q`. Leaving both unchanged keeps the cipher self-reciprocal while keeping French `q` (`quelques`, `qui`, `que`, `quand`) and `d` (`de`, `dans`, `donc`, `dimanche`, `mardi`, `mercredi`, `dessin`) clear. Every occurrence of `d` (11 times) and `q` (5 times) decrypts to itself. (A related modified-ROT13 variant leaving `d` and `k` unshifted — `d -> d`, `q -> d`, `k -> k`, `x -> k` — for Dutch appeared fourteen months later in `targets/wolhouden1879/`.)
2. **Dutch digraph `ij` = `y` (`-> l`):** in 19th-century Dutch handwriting and typography, `ij` and `y` share the same slot (`l + 13 = y`). The writer alternates freely between `y` (`yr` = *le*, `yn` = *la*, `yvierggr` = *livrette*, `cynpr` = *place*, `yrggerf` = *lettres*) and `ij` (`ijr` = *le*, `ijn` = *la*, `ijrf` = *les*, `cijnpr` = *place*, `ijhar` = *lune*, `Ibhijrm` = *Voulez*, `ij 'nirm` = *l'avez*).

Worked line from the scan (line 2, `cynpr pbaahr yr znedv fbve dr uhvg n arhs ibhf a'`):

| Cipher | Letter by letter (`key.tsv`) | Mechanical decode | Plain French |
|---|---|---|---|
| `cynpr` | `c->p, y->l, n->a, p->c, r->e` | `place` | *place* |
| `pbaahr` | `p->c, b->o, a->n, a->n, h->u, r->e` | `connue` | *connue* |
| `yr` | `y->l, r->e` | `le` | *le* |
| `znedv` | `z->m, n->a, e->r, d->d, v->i` | `mardi` | *mardi* |
| `fbve` | `f->s, b->o, v->i, e->r` | `soir` | *soir* |
| `dr` | `d->d, r->e` | `de` | *de* |
| `uhvg` | `u->h, h->u, v->i, g->t` | `huit` | *huit* |
| `n` | `n->a` | `a` | *à* |
| `arhs` | `a->n, r->e, h->u, s->f` | `neuf` | *neuf* |
| `ibhf` | `i->v, b->o, h->u, f->s` | `vous` | *vous* |
| `a'` | `a->n` | `n'` | *n'* |

The heading `SENAF.` decodes to `FRANS.` (either Dutch *Frans* = "French", flagging the language of the notice, or the personal name *Frans*).

## What was happening

- **The notice (20 April 1878).** Printed at the foot of page 5, column 2 of *Winschoter courant* (Winschoten, province of Groningen) with manuscript editorial advertisement number `491` in the left margin, the notice arranges a clandestine meeting in French: the sender received a little book or note (*le livrette*) Tuesday morning, waited at the known spot Tuesday evening from eight to nine, buried several letters in the earth under the coals beside the bench when the other party did not appear, asks them to shut the window on Sunday evening as before as a sign that the letters were found, and proposes meeting Tuesday or Wednesday evening at nine o'clock (*neuf uur*) when the moon is dark.
- **Dutch-speaking author.** Several features show a Dutch writer composing in French: alternating `ij` and `y` for `l`; the Dutch word `uur` (`hhe`) in `a neuf uur` ("at nine o'clock"); Dutch-influenced phonetic spellings `Jei` / `j'ei` (`Wrv`, `w'rv`, alongside `wnv` = `jai` on line 1), `allors` (`nyybef`), `livrette` (`yvierggr`), and feminine article in `la banc` (`ijn onap`); and apostrophes used in place of French accents (`y'n` = *là*, `r'gnvrag` = *étaient*). All of these are the writer's own enciphered spellings and are kept verbatim in `reading.md` (normalized French and English appear in `translation.md`). If a stricter count also brackets `Jei` (`Wrv`) and `j'ei` (`w'rv`) as writer slips, the exact word count is 83 of 89 (93.3%).
- **Contemporary reaction (1 May and 8 May 1878).** The notice attracted local attention in Winschoten and nearby Bellingwolde. On **1 May 1878** (p. 5, col. 3, `Correspondentie.`), the editor of *Winschoter courant* answered in **standard 26-letter ROT13** (`d <-> q`, `k <-> x`) that "the French note in question can only be placed as an advertisement" and asked why the author remained anonymous (`targets/winschoten1878red/`). On **8 May 1878** (p. 3, col. 2, `MMRHCG03:163371037:mpeg21:a00009`), **H. J. W. Booms** of Bellingwolde published a column-length letter dated 4 May 1878 (*Over geheim schrift*) citing Kasiski's *Die Geheimschriften und die Dechiffrirkunst* (Berlin, 1863) and Avé-Lallemant's *Die Geheimschreibekunst in ihrer Anwendung auf die Reichspostkarten* (Leipzig, 1875). Booms mentioned the advertisement `"Senaf"` and wrote that he had sent a private warning postcard through the newspaper to let the unknown writer know that secret writing is not always secret — without printing any part of the deciphered text. At the foot of Booms's letter, the editor added a note in standard ROT13 assuring Booms that `"het Fransche briefje"` was not his postcard, which had been forwarded *sous pli* ("under seal") with kind regards (`targets/winschoten1878red/`).

## The key

`key.tsv` holds the 27-entry lookup table (`ij -> l` plus the 26 letters). `derive_key.py --check` searches all 26 standard Caesar shifts and all 13 single-pair fixed-point involutions of ROT13 (each with and without `ij -> y`, 78 candidates total) on the raw ciphertext using the repository's general `fr-modern` order-4 character language model (`lang/lm.py`), and automatically recovers `rot13_fix_dq_ij=y` (`key.tsv`) ahead of every alternative, including pure ROT13 (`d <-> q`) by a large margin.

## Slips of the print and writer

Four single-letter mechanical slips (`slips.tsv`) are marked with `[ ]` in `reading.md`:

- Line 1, `ija` -> `ln` (`[la]`): compositor set `a` for `n` (contrast standalone `ijn` four times on lines 4, 5, and 10).
- Line 9, `ibuf` -> `vohs` (`[vous]`): compositor set `u` for `h` (contrast `ibhf` twice on lines 2 and 7).
- Line 9, `zreperdi` -> `mercredv` (`[mercredi]`): final `i` left unenciphered instead of `v`.
- Line 10, `pbaabr` -> `connoe` (`[connue]`): compositor set `b` for `h` (contrast `pbaahr` on line 2).

## How it was found

1. Polite SRU searches of KB Delpher (`jsru.kb.nl`, `DDD_artikel`, 1850–1940 advertisements) for shifted French, Dutch, English, and German personal-ad word pairs located the 20 April 1878 notice in *Winschoter courant* on 29 December 2026.
2. Follow-up searches of *Winschoter courant* across 1877–1880 and all KB Delpher newspapers for sibling notices in this key located no other notices by this correspondent, and located the editor's 1 May and 8 May 1878 standard-ROT13 replies (`targets/winschoten1878red/`) and Booms's 8 May 1878 letter.
3. The native-resolution JP2 page scan (`3429x6028` px) was downloaded from `resolver.kb.nl` (`sources.tsv`), transcribed directly from magnified native crops, and checked against a separate blind AI transcription from the same crops; the two passes agreed on 354 of 355 letter/digraph units, and the single disputed letter (`dnaf`, line 4 word 1) was settled as upright `n` on a 4x lossless native crop comparing it directly with `yn` immediately beside it.

## Checks

- `derive_key.py --check`: automatically selects `rot13_fix_dq_ij=y` (`-2.33434 nats/char`) out of 78 shift and fixed-pair ROT13 candidates on `fr-modern`, beating pure ROT13 (`-3.14698`) by `+0.81264 nats/char` and non-`ij` `rot13_fix_dq` (`-3.29349`) by `+0.95915 nats/char`.
- `decode.py --check`: reproduces `decryption.txt` and confirms 85 of 89 cipher words (95.5%) exact under `key.tsv`, with 4 bracketed slips (`slips.tsv`).
- `docs/_replay.py winschoten1878 --check`: confirms 85 of 89 cipher words exact (95.5%), 351 of 355 units exact (98.9%), 4 marked, 0 unmarked silent differences (`reproduces (every difference marked)`).
- `docs/_validate.py winschoten1878`: `verdict: pass` on `validation.tsv` against `fr-modern` (355 tokens, 22 types, 16.14 tokens/type; reading `-2.334`, polyphony `0.0`; Null 1 random keys `-7.627 +/- 0.631`, `z = +8.4`, `p = 0.005`; Null 2 shuffled refit `-4.488 +/- 0.179`, max `-4.179`, `z = +12.0`; annealer power `-2.334`).
- `control.py`: 5,000-trial random monoalphabetic permutation control on `fr-modern` (`obs = -2.33434` vs null `-8.11144 +/- 0.64244`, `z = +8.99`, `p = 0.0`).
- `docs/_check_profile.py winschoten1878`, `docs/_check_reading.py winschoten1878`, `docs/_check_terms.py`, and `docs/_check_writeup.py winschoten1878`: checked locally.

## Transcription doubts

- Line 1, word 10 (`ija`, char 3) — read: `a`; checked: image (3x native crop), decode, transcription (second blind AI transcription); double-story `a` with closed lower-left belly, distinct from `n` in `ijn` on lines 4, 5, and 10.
- Line 4, word 1 (`dnaf`, char 2) — read: `n`; checked: image (4x lossless native crop comparing directly with `yn` beside it), decode, transcription; the blind second pass flagged `u` at 1.5x zoom because the left stem leans slightly, but 4x zoom shows the closed top arch and two flat baseline foot serifs with an open bottom matching `n` in `yn`.
- Line 10, word 5 (`pbaabr`, char 5) — read: `b`; checked: image (3x lossless native crop comparing directly with `pbaahr` on line 2), decode, transcription (second blind AI transcription); bottom loop is closed against the left stem matching char 2 (`b`) rather than open-bottomed `h` in `pbaahr`. All other letters on the 3429x6028 px scan are sharp and unambiguous.

## Remaining gaps

- `[la]` (line 1, `ija`), `[vous]` (line 9, `ibuf`), `[mercredi]` (line 9, `zreperdi`), and `[connue]` (line 10, `pbaabr`): 4 words, blocker: needs-physical-access. Each is a single-letter compositor or manual-encipherment slip on the printed 1878 newspaper page; only the original manuscript advertisement slip submitted to the *Winschoter courant* office (not known to survive) could distinguish writer error from typesetting error.
- Correspondents' identities: blocker: no-key-material; the notice is signed only by the ciphered heading `SENAF.` (`FRANS.`), and neither the editor nor H. J. W. Booms named the author.

## Escalation

- [x] siblings: searched *Winschoter courant* (`ppn=43224221X`, all digitized years) and all KB Delpher newspapers (1850–1940) across French and Dutch ROT13 (pure and `d=d, q=q`) word lists; no further notices in this key were found (the editor's 1 May and 8 May 1878 replies use standard ROT13 and are packaged in `targets/winschoten1878red/`).
- [x] clear-pages: checked *Winschoter courant* issues from April to July 1878; found H. J. W. Booms's 8 May 1878 essay confirming he solved the notice privately by postcard without publishing the plaintext.
- [x] known-keys: no external key needed; recovered from the ciphertext alone (`derive_key.py`).
- [x] print: web searches, KB Delpher post-publication searches, and repository checks found no earlier published reading.
- [x] key-rebuild: complete (`derive_key.py`, `key.tsv`).
- [x] retry: every letter verified on magnified native crops with a separate blind AI transcription and 3x–4x lossless dispute crops.

## Prior art

Searches on 29 December 2026 across this repository's targets, catalogue, open and closed issues and pull requests, KB Delpher (April–July 1878 and wider 1850–1940), and the open web (`"Winschoter courant"`, `"Senaf"`, `"yvierggr"`, `"puneobaf"`, `"dvznapur"`, `"H. J. W. Booms"`) found no earlier published reading. On 8 May 1878, H. J. W. Booms of Bellingwolde reported in *Winschoter courant* (p. 3) that he had deciphered the advertisement `"Senaf"` and sent a private warning postcard to the anonymous author via the editor, but published neither the key nor the plaintext.

## Sources and licence

`sources.tsv` records the KB Delpher persistent identifier (`MMRHCG03:163371032:mpeg21:a00024`), resolver URL, and SHA-256 checksum of the native JP2 page scan (`MMRHCG03:163371032:mpeg21:p00005:image`, 3429x6028 px). The newspaper issue dates from 1878 (public domain; digitized by the Koninklijke Bibliotheek / Groninger Archieven via Delpher). No newspaper image is committed to this folder.

## Files

`transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `key.tsv`, `slips.tsv`, `sources.tsv`, `validation.tsv`, `decode.py`, `derive_key.py`, `control.py`, `replay.py`, `replay.tsv`, `replay.json`, `NOTES.md`, `profile.json`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery in KB Delpher, native-scan transcription, second blind AI transcription, ciphertext-only key recovery, statistical validation, reading, and translation. No person has compared the letters with the scan yet.
