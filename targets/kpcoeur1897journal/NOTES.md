# kpcoeur1897journal: Le Journal personal notice headed K. P., 13 February 1897

Status: **read**
Key state: recovered

Not in the catalogue. *Le Journal* (Paris), *Petite Correspondance*, BnF JOD-220. No archival scan is redistributed here.

- 13 February 1897, p. 6, [bpt6k76176434](https://gallica.bnf.fr/ark:/12148/bpt6k76176434/f6.item): 171 of 187 words (91.4%; 732 of 747 letters exact), 16 holes, read. Strict count of the review: a word with a wrong, missing or supplied letter inside it is a hole.

Method: key recovered from ciphertext-only.

## Found before

This project's review of French newspaper notices (13 December 2026, PR #2206, row 10335) lists the notice with a shift and near-readable machine text, so the step was known there; it has no reading. No other earlier reading was found.

## The key

25-letter Caesar shift (+7, omitting `w`) (`key.json`):

```
Plain:  a b c d e f g h i j k l m n o p q r s t u v x y z
Cipher: h i j k l m n o p q r s t u v x y z a b c d e f g
```

23 of the 25 ciphertext letters occur in the 747-letter notice (`g` = `z` and `r` = `k` do not occur).

## Why the key is right

- **Continuous coherent French across 747 letters:** A single 25-letter Caesar shift (+7, omitting `w`) decodes 171 of 187 words (91.4%) and 732 of 747 enciphered letters verbatim (98.0%) into an impassioned French love letter.
- **Control 1 (2,000 random 25-letter bijections on frozen repo French LMs):**
  - `fr-modern.o4.ns`: real = `-2.0507`, `z = +8.74`, `0/2,000` beats.
  - `fr-modern.o5.sp`: real = `-1.9755`, `z = +10.79`, `0/2,000` beats.
- **Control 2 (25 matched synthetic gibberish ciphertexts with identical word lengths and symbol frequency distribution, solved by SA on `fr-modern.o5.sp`):**
  - `fr-modern.o5.sp`: real = `-1.9755`, synthetic SA mean = `-6.3546 ± 0.0980` (max `-6.1689`), `z = +44.69`, `0/25` beats.

## Scan verification and printed slips

The entire 19-line notice was visually verified at 2x zoom against the native BnF Gallica IIIF scan (`bpt6k76176434/f6`). Fourteen of the 16 marked words in `reading.md` are printed slips of the compositor or the writer, visible in the newspaper type:

- `alczlce` -> `seureux` (`[h]eureux`, `a` for `o`)
- `xhz` -> `par` (`pa[s]`, `z` for `a`)
- `de` -> `vx` (`[de]`, preposition left unenciphered in clear French)
- `pnlexspjhisl` -> `igexplicable` (`i[n]explicable`, inverted `u`/`n` sort)
- `lub` (twice) -> `ent` (`e[s]t`, `u` for `a`)
- `uzlmmlz` -> `nreffer` (`[g]reffer`, inverted `n`/`u` sort)
- `blukzaal` -> `tendrsse` (`tendr[e]sse`, omitted `l`)
- `ivznl` -> `borge` (`bor[n]e`, inverted `u`/`n` sort)
- `yvcz` -> `qour` (`[p]our`, `y` for `x`)
- `xzpa` -> `pris` (`pr[è]s`, `p` for `l`)
- `bzcisl` -> `truble` (`tr[o]ublé`, omitted `v`)
- `alztlab` -> `sermest` (`serme[n]t`, `a` for `u`)
- `lac` -> `esu` (`es[t]`, `c` for `b`)

In addition, two boundary letter-doublings (`xlzavuulb` -> `personnet` before `tvu` = `mon`, and `mvcklbbvp` -> `foudettoi` for `fou de toi`) are bracketed in `reading.md`. `mhpisla` (`faibles`, writer's `-s` on singular) and `thpa` (`mais`, "your 'but'", or possibly a slip for `mari`) are decoded verbatim by the key and kept unemended in `reading.md`. A stray period is printed after `h` (`lb h. sh` -> `et à. la`).

## Remaining gaps

- 16 words with a wrong, missing or extra letter, all in square brackets in `reading.md` - blocker: illegible; the slips are on the sheet, and the notice is printed once.
- *ton mais m'est bien indifférent* (`thpa`): *mari* (husband) is likely meant, but the key gives *mais* - blocker: too-short; one word.

## Escalation

- [x] siblings: a second notice with the same key is in the machine text of the project's review, 27 February 1897 (bpt6k76176575, row 10244: *si tu savais ma Fanny comme j'ai hâte*). It is not copied from the page yet.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: checked against all French newspaper keys in `targets/` and `research/`.
- [x] print: checked `targets/`, `catalogue.json`, `research/`, Müller's *Le Figaro* list, open GitHub issues/PRs, and web search.
- [x] key-rebuild: 25-letter Caesar shift (+7, omitting `w`) determined unambiguously.
- [x] retry: every line and slip verified directly against the 2x BnF Gallica scan.

## Credit

- João Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity: discovery, 2x BnF scan verification, ciphertext-only key recovery, reading, translation, and replay/control scripts (CC BY 4.0 for data/docs; MIT for scripts); pull request #6057.
- The project's review of 13 December 2026 (PR #2206): the shift and the machine text.
