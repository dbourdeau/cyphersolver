# Brigham Young, St George, cipher telegram of 14 December 1871 (`young1871`)

Status: read in part, open avenues (72 of 82 words, 87.8%). The key was known to the project on 21 Dec 2026, and the full reading was posted first by Soorena (issue #4647, 28 Dec 2026).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Document and scans

- **Repository & shelfmark:** Church History Library, Salt Lake City, `CR 1234 1` (Brigham Young office files, President's Office Files, Communications, folder *Letters and telegrams, 1871 October–December*), box 73, folder 34.
- **Digital asset:** `https://catalog.churchofjesuschrist.org/assets/f9cfbec2-f355-4ac4-9d8c-d52676d1517c/0/0?lang=eng` (4 frames downloaded via the catalogue delivery API, kept outside git):
  - `00030` — Telegram sheet 1 (`Atlantic & Pacific Telegraph Company`, Blank No. 1). Dated at *St George 14 Dec 1871*, received at *4 1/2 pm*, addressed to `N. R. G. =` (`D. H. W.` in cipher). 9 cipher lines, 34 words.
  - `00031` — Sheet 2, headed `(2)`. 8 cipher lines, 27 words (one word on line 6 crossed out and rewritten cleanly as `gkxr`).
  - `00032` — Verso of sheet 2, endorsed *St George, Dec. 14/71. / cipher telegram*.
  - `00033` — Sheet 3, headed `3`. 8 cipher lines, 21 words, signed `U. P.` (`B. Y.` in cipher), operator initial `By R`.
- **Catalogue entry:** `#13059` (contributed by `bourdeau`, 2026-12-27). The catalogue vetting note recorded that the cipher opened *"Can I be assured of getting bail if I come home"*, that a key had been taken on 21 December 2026 from a sibling telegram of 15 September 1872 bearing a written reading, and that *"one word is unsure"*. The 15 September 1872 sibling lies outside folder `000006848` (which covers only October–December 1871) and was not accessed for this package.

## Cipher system and key recovery

The body uses **82 cipher words (341 letters)** plus two enciphered initial blocks (`N. R. G.` → `D. H. W.`, `U. P.` → `B. Y.`, 5 additional letters). The **23 distinct ciphertext letters** are `a, b, d, e, f, g, h, i, j, k, l, m, n, o, p, q, r, s, u, w, x, y, z` (`c, t, v` do not appear). The index of coincidence over the 341 body letters is **0.0636** (close to English ~0.0667; random ≈ 0.0385), consistent with a **monoalphabetic substitution** keeping word division and punctuation.

- **Key found again from the ciphertext alone (not a first break):** Although the catalogue vetting note quoted the opening clause, the key is uniquely determined from the ciphertext alone. Against `lang/lexicons/en.json.gz` (29,657 words), exact word-pattern matching on `qiidoroflkhf` (12 letters) returns only *apprehension* (and long-*s* `apprehenfion`), and `nklxdkumxon` (11 letters) returns only *distributed*. A joint constraint-satisfaction search over four uncorrupted words (`qiidoroflkhf`, `nklxdkumxon`, `mfnodlxqfn`, `eqxodkqwl`) yields **1 unique English bijection** (`apprehension | distributed | understand | materials`), recovering 15 of the 22 mapped letters and covering **300 of 341 body letters (88.0%)**. Under **1,000 shuffled-ciphertext controls** preserving word lengths, **0 / 1,000** admit any solution.
- The remaining 7 mapped letters (`a=f, b=k, g=w, j=c, p=y, y=g, z=v`) follow immediately from single-word completions of words already mostly decoded (`ha`→*of*, `bkfn`→*kind*, `grh`→*who*, `jheo`→*come*, `xrop`→*they*, `yox`→*get*, `rqzo`→*have*).
- **Header and signature confirmation:** Applying the recovered key directly to the addressee initials `N. R. G.` produces `D. H. W.` (**Daniel H. Wells**, presiding in Salt Lake City in Young's absence), and the signature `U. P.` produces `B. Y.` (**Brigham Young**).
- **Partial shift runs in the key:** Three groups of letters share constant Caesar shifts (`CT − PT mod 26`): `+10` (`D→n, E→o, H→r, W→g`), `+18` (`G→y, M→e, N→f, U→m`), and `+19` (`B→u, O→h, P→i, S→l`), alongside `+17` (`K→b, Y→p`) and `+4` (`T→x, V→z`), while `A→q, C→j, F→a, I→k, L→w, R→d` differ. This partial regularity may reflect how the underlying 1871–1872 cipher table (described in the vetting note as having three series of substitutes) was constructed; confirming the exact rule requires the full sibling key table.
- **Unmapped symbol `s`:** Cipher letter `s` appears only 3 times (`xshmlqfn` at p. 1 l. 5 and p. 3 l. 4; `xdshil` at p. 1 l. 5), standing for expected `r` (*h* in *thousand*) twice and expected `h` (*o* in *troops*) once. Rather than force a polyphonic assignment, `key.tsv` leaves `s` unmapped (`?`).

## Telegraph and encipherment slips (10 bracketed words, 4 minor variants)

In **10 of the 82 body words**, the unedited output of `key.tsv` differs from the contextually certain English word by one letter (or unmapped `s`):

| Location | Cipher | Raw key output | Reading | Note |
|---|---|---|---|---|
| p. 1 l. 1 | `jqd` | `car` | `[Can]` | `d` (`r`) for `f` (`n`) |
| p. 1 l. 5 | `rqzokq` | `haveia` | `have [a]` | extra `k` (`i`) between `rqzo` and `q` |
| p. 1 l. 5 | `xshmlqfn` | `t?ousand` | `[thousand]` | `s` (`...`) for `r` (`. ..`) in American Morse |
| p. 1 l. 5 | `xdshil` | `tr?ops` | `[troops]` | `s` (`...`) for `h` (`....`) in American Morse (1 dot dropped) |
| p. 2 l. 8 | `qfhxrkfy` | `anothing` | `[anything]` | `h` (`....`) for `p` (`.....`) in American Morse (1 dot dropped) |
| p. 3 l. 4 | `xshmlqfn` | `t?ousand` | `[thousand]` | exact repeat of p. 1 l. 5 (`s` for `r`) |
| p. 3 l. 6 | `jkxh` | `cito` | `[city]` | `h` (`....`) for `p` (`.....`) in American Morse (1 dot dropped) |
| p. 3 l. 6 | `doqnh` | `reado` | `[ready]` | `h` (`....`) for `p` (`.....`) in American Morse (1 dot dropped) |
| p. 3 l. 8 | `aha` | `fof` | `[for]` | `a` (`f`) for `d` (`r`) |
| p. 3 l. 8 | `omodyofjp` | `euergency` | `[emergency]` | `m` (`u`) for `e` (`m`); cursive glyph is clearly `m`, not `e` |

Six of the ten slips involve American Morse dot-only characters (`p = .....`, `h = ....`, `s = ...`, `r = . ..`): dropping one dot turns `p` into `h` three times and `h` into `s` once, while omitting the internal space turns `r` into `s` twice (both in `xshmlqfn`).

Four more words have an odd spelling or a missing space. The first three stand in `reading.md` as the key gives them, and only the space is added in the fourth, so they are not holes:

- `qllmddon` → `assurred` (*assured*, doubled *r*, p. 1 l. 1)
- `yoxkfy` → `geting` (*getting*, single *t*, p. 1 l. 2)
- `udoxrodf` → `brethern` (period spelling variant of *brethren*, p. 2 l. 7)
- `kfxro` → `inthe` (*in the*, run together without space, p. 3 l. 5)

**Note on capitalization and punctuation:** On the received telegram blanks, the operator frequently wrote tall/capital `K` (e.g. `yoxKfy`, `uqKw`, `Ka`, `Kx`, `Kf`, `Kfxro`, `jKxh`), occasional capital `R` (`xRodo`, `xRkl`, `xRof`), `B` (`BKfn`), and `E` (`Eo`). These are purely calligraphic and carry no cipher function; `transcription.txt` lowercases them. Page 2 line 6 contains one crossed-out word before `gkxr` (`with`).

## Verification

1. **Decoder check:** `python targets/young1871/decode.py --check` reproduces `decryption.txt` byte-for-byte from `transcription.txt` and `key.tsv`. Mapped tokens: **338 / 341 body letters (99.1%)**; letters matching intended English verbatim (counting the 12 letter errors/insertions/omissions above, excl. period spelling *brethern* and spacing *inthe*): **329 / 341 (96.5%)**.
2. **Lexicon control (10,000 random 23-letter bijections against `lang/lexicons/en.json.gz`):** The real key hits **66 / 82 words (80.5%)** (note that the early-modern lexicon omits modern *have* ×3 and *assassinate*), compared with null mean `3.25`, sd `2.55`, max `18` (**`z = +24.61`**, `0 / 10,000 >= real`).
3. **Word-pattern null:** `0 / 1,000` shuffled-ciphertext trials of the four-word system admit any solution.
4. **Repository validation (`docs/_validate.py young1871`):** See the recorded result in `profile.json` (`outcome.validation`).

## Transcription doubts

The letters were transcribed by the contributor's AI agent. The library does not allow automatic access, so the maintainers did not open the scan again.

- `omodyofjp` (p. 3 l. 8) - read: `[emergency]`; checked: enlarged image (contributor), decode; the glyph is clearly `m`, not `e`, so the slip is in the telegram.
- `xshmlqfn` (p. 1 l. 5, p. 3 l. 4) and `xdshil` (p. 1 l. 5) - read: `[thousand]`, `[troops]`; checked: enlarged image (contributor), decode; `s` is left without a value.
- The other six slips (`jqd`, `rqzokq`, `qfhxrkfy`, `jkxh`, `doqnh`, `aha`) - read: `[Can]`, `have [a]`, `[anything]`, `[city]`, `[ready]`, `[for]`; checked: enlarged image (contributor), decode; to be compared with the sheets again.

## Remaining gaps

- **Ten words with a slip** - blocker: workable; compare the letters again on the sheet. All 82 body words are understood in full context, with 10 words carrying the single-letter telegraph/encipherment slips tabulated above (leaving strict word-level `read_share = 72 / 82 = 0.878`, below the 0.95 bar for `class: "read"` unless telegraph slips are exempted by maintainers).
- **15 September 1872 sibling key** - blocker: workable; read online on 21 Dec 2026 for the key, its full table is not copied here; needed only to confirm the full 26-letter table (including unused `c, t, v` and whether `s` is a telegraph slip or a secondary substitute for `h`).
- **Second reader** - blocker: workable; as noted in the catalogue, this transcription is a single AI-assisted pass from the scans and awaits a second reader with the scans. An AI reader for the maintainers graded the sense of the text (PR #5082) without the scans.

## Escalation

- [x] siblings: the telegram of 15 September 1872 has the same key.
- [x] known-keys: `wells1871` uses another alphabet.
- [x] clear-pages: the verso of sheet 2 has only an endorsement; no clear copy is in the folder's four frames.
- [x] print: web searches of 29 Dec 2026 for the words of the telegram found no print. *Mormonism and American Politics* (Columbia University Press), said in issue #4647 to print part of the text, and John A. Peterson's lecture of 2016 (its PDF answers 404) could not be opened; both stay on the list below.
- [x] key-rebuild: 22 letters recovered; c, t and v do not occur.
- [ ] retry: the ten words, from the sheet.

## Open avenues

- Copy the full table of the 1872 telegram and test whether *s* is a second sign for *h*.
- Look up the book named in issue #4647 and the 2016 lecture in a library.

## Historical context

In December 1871, Brigham Young was wintering in St George, Utah, while facing federal indictments in Salt Lake City prosecuted under Chief Justice James B. McKean and newly appointed U.S. District Attorney George C. Bates (appointed in 1871, replacing C. H. Hempstead). Young's concern in this telegram—whether he could obtain bail and his apprehension regarding troops at Camp Douglas and Bates—directly precedes his return to Salt Lake City to stand trial. On 2 January 1872, Young was arrested on a murder charge arising from testimony facilitated by William ("Bill") Hickman; McKean refused bail but placed him under house arrest at his own residence because no suitable federal jail was available. The indictments collapsed in April 1872 after the U.S. Supreme Court ruling in *Clinton v. Englebrecht* invalidated McKean's jury-selection method.

Sources consulted:
- Church History Library catalogue record `f9cfbec2-f355-4ac4-9d8c-d52676d1517c` (`CR 1234 1`, box 73, folder 34; adjacent items include Young's telegram of 12 Dec 1871 about bail and letter of 15 Dec 1871 on his return).
- Wikipedia, *Clinton v. Englebrecht* and *James B. McKean*.
- *Saints*, vol. 2, ch. 27 (seen 29 Dec 2026): return on 26 December 1871, arrest about 2 January 1872, bail refused, house arrest, Supreme Court ruling of April 1872.

## Disclosure

Prepared by `@KubaFracek` with Gemini (Antigravity) assistance: scan retrieval, visual transcription from zoomed crops, independent word-pattern solver and statistical controls, decoder script, historical context check, and write-up.
