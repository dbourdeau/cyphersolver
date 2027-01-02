# Ferdinand the Catholic → Jerónimo de Vich (Rome), Pedrezuela, 26 October 1515 (AHN Estado 8715 N.73)

Status: decoded, not read (key recovered from ciphertext-only; written up, docs/vich1515.html). 20 Dec 2026: 0.842 of words, look-alikes 1.50%.

Split on 14 Oct 2026 from `targets/vich1511/` under the one-key rule (George Lasry, 14 Oct 2026). The letters of
1511-12 to Vich (N.45, N.57, N.60) are in another cipher, the 1511-12 nomenclator, and stay in `targets/vich1511/`
(vich1511.html): a different cipher, with its own page. This entry is N.73 alone.

**Outcome (25 Oct 2026): key recovered from ciphertext-only, text not read.** Michael Brackx (@brackxm, issue #94)
recovered the sign alphabet ciphertext-only and read 40 code-group types by context (0.636). He then found the letter
quoted from its minute in Terrateig 1963 and used the quotation as a crib for ll. 9-31: the decode now measures
**0.824** of words read as sense (0.949 on ll. 9-31), but look-alike readings are 3.09% of letters, five letters over
the 3% limit, so it stays *decoded, not read*. Key partial: 77 group tokens unread, 25 tentative.

**Revision of 20 Dec 2026: 0.842, look-alikes under 3%, still decoded, not read.** Terrateig's further quoted phrases
and paraphrase of the letter (vol. I pp. 631-632), reached as Google Books search snippets, cover ll. 32-36, 45, 50-51,
56-57 and 63-66; a blind image check of the `sin` tokens the model had read *en* settled 37 of them as *ſim*. The revised
reading (`review2026-12/n73_reading_2026-12-20.md`; Brackx's files unchanged) measures 0.842 (1,111 of 1,320 words read, 209 holes, with `sif` at 45.20 tentative;
Brackx's reading under the same measure today 0.832) and look-alike readings 80 of 5,337 letters (1.50%). Under 95%,
with long unread stretches, it stays *decoded, not read*. Doussinague 1944 is still not online.

**Prior text in print (the contamination question).** The letter's clear minute, AGS Estado leg. 847 fol. 125, was
printed in full by Doussinague, *La política internacional de Fernando el Católico* (1944) p. 520, and quoted at length
by Terrateig (1963) vol. I pp. 631-634. It was found **during the attempt, after the ciphertext-only break** of the
alphabet and the first 40 groups, and **used** as a crib for the group values on ll. 9-31. No key was ever published,
but the text is not a first reading: `first_break` false, `prior_solution` in print.

PARES: AHN Estado 8715 N.73, id 12751418 (4 images). Images are not committed; they are in the main checkout under
`targets/vich1511/img/n73_*.jpg` and the line strips under `targets/vich1511/lines/` (re-fetch with
`python ../vich1511/pares.py img 12751418 n73`).

## The letter and its cipher

`n73_transcription.txt` (124 lines, 3,177 tokens, 197 distinct) and `n73_freq.txt`. Mostly three-letter code
groups (`sin` 151, `sud` 97, `no` 93, `zre` 89, `xed` 68) with a smaller set of signs (`X` 171, `TH` 170, `PHI` 163,
`RH` 151). Its clear text: docket "a 26 de octubre 1515", opening "videlicet iterum", ending "en Pedrezuela a xxvj
de otubre de dxv". No deciphered sibling: N.74 of 1519 is Charles I's and a third system (`targets/vich1519`).

**The system (Brackx).** Homophonic letter signs, 37 types including 8 letter-pair signs (`PHI` = s, `RH` = e, `TH`
= o, `O` and `Z` = a, `RS` = u, `KH` and `BO` = i ...), mixed with three-letter code groups that stand for whole
words (`zre` = que, `sud` = de, `yob` = por, `yem` = papa, `teb` = Italia, `xif` = liga) **and for syllables and
single letters inside spelled words** (`tok` = ha, `gso` = l, `no` = t, `xed` = la). That last feature is why the
September attempt failed: it annealed the groups as letters or as whole-word units, never as both.

## How the key was recovered (Brackx, with Claude Code / Claude Opus 5.5)

Details in `brackx2026/notes_solve.md`.

1. **Joint annealer** (`brackx2026/script_wsa4.c`, from his esp318no93 work): a value for every sign (a letter or one
   of the 40 commonest letter pairs) and every code group (a word, syllable or letter from a fixed list, or unknown),
   scored by a Spanish character 5-gram (*Celestina*, *Quijote*) plus an encipherment-cost term n log(n/N) per sign
   and group that keeps the search from collapsing onto a few letters. 16 processes × 3 restarts per run.
2. **Fixing step by step:** values fixed only when the best runs agreed and decoded contexts confirmed them; best
   score -3.73 per token with nothing fixed (shuffled tokens -4.56), -3.37 with every sign fixed.
3. **Groups by context**, three passes (CSP Spain II used for context only: no. 240 of Nov 1515 refers to "the 26th
   of the previous month"): firm 40 types / 1,005 tokens (76%), tentative 29 / 177 (13%), unread 90 / 144 (11%).
4. **`sin` is two groups:** *ſin* (two minims) = *es*, *ſim* (three) = *en*, side by side on p. 3 l. 10; the 151
   tokens split by the 5-gram in context, 6 close calls read on 2× crops. **`X`** given *r*, *s* or *z* by the model.

## Controls

- **Matched control** (`brackx2026/script_control_matched.py`): *Lazarillo de Tormes* (held out of the model)
  enciphered the same way at the same size (3,282 tokens, 38 sign types, 158 group types). The same first step gets
  **every sign token right** and 35-44% of group tokens: the alphabet comes out reliably, the groups only in part.
- **Statistical validation here** (`docs/_validate.py`, `validation.tsv`: tokens as transcribed, firm values only,
  es-golden-age): reading -2.068 per letter, random keys -4.040 (z 8.8), a key annealed onto shuffled text -2.760
  (z 42.5), annealer power -2.036; polyphony 4.5% (the `sin`/`X` splits). **Verdict: pass.**

## The Terrateig crib (Brackx, issue #94 comment of 23 Oct 2026, 21:49)

Terrateig quotes the letter in 15 passages. Each was aligned with the token stream (gapped, anchored on the firm
values) against 12 *Don Quijote* passages of the same length. The long quotation, 1,069 letters, aligns with ll. 9-31
at 0.29 cost per letter (best control 0.98); two short phrases also fit (*salido del cuydado*, l. 7; *no son para
haver plazer*, l. 6). The other 13 align no better than random and were not used. 714 of the quotation's letters fall
on values already firm and agree except at eight places, each checked on the image. It settled 27 groups (`be`
*suycos*, `poz` *capitan general*, `zuy` *rey de francia*, `dik` *voluntad* ...), confirmed 11 tentative values,
corrected `seg` and `soo`, and decided 38 `sin`/`sim`/`X` tokens; four transcription slips corrected on the image.
Four context rounds followed; the last changed nothing. The 1963 text is not reproduced; `work_crib_tokens.tsv` gives
letters and page references.

## Measured (25 Oct 2026)

`research/reading_audit/v10_relabel.share` on `brackx2026/n73_reading.md`, every tentative value counted as a hole:

| | before the crib | after |
|---|---|---|
| read share, ll. 1-124 | 0.636 (839 words, 480 holes) | **0.824** (1,099 words, 235 holes) |
| read share, ll. 9-31 | | 0.949 |
| look-alike readings | 3.9% | 3.09% (165 of 5,337 letters) |
| group tokens firm / tentative / unread | 76% / 13% / 11% | 93% / 1% / 6% |
| `_validate.py` | pass (-2.068 vs shuffled refit -2.760) | pass (-2.025 vs -2.524) |

Grade: *decoded, not read* (look-alikes over 3%, and 0.824 under 95%). Coherent sentences run over 59 of the 124 lines.

What it says, as far as it reads: Ferdinand cannot help being *muy malcontento* that through the *soberuia y locura
de suycos*, who would not wait for his army, and the slowness of *mi uisorrey y capitan general*, *todas las cosas de
Italia* are in danger; worse, *la flaqueza del papa*, set on *concertarse con franceses* against the league's
capitulation that no confederate may make peace or truce without the others. Vich is to strengthen him *de mi parte*.

## Files

- `n73_transcription.txt`, `n73_freq.txt`: the September 2026 transcription (pass 1 labels).
- `brackx2026/` (issue #94 gist, 23 Oct 2026): `n73_reading.md` (all 124 lines, writer's spelling, holes sized:
  `[?3 groups]`, `[?sign]`, `[x]` supplied, `{?word}` tentative), `n73_en.md` (English with the same marks),
  `n73_decryption.md`, `n73_tokens.tsv` (one row per token, 3,163: label, split label, value, status, reading
  word), `n73_sin_x_tokens.tsv` (every `sin`/`sim`/`X` with basis and model margin), `n73_codebook.md`,
  `n73_legend.md`, `key_signs.*`, `key_groups.*`, `notes_solve.md`, the `script_*` solver and control scripts and
  the `work_*` files. The scripts were written to run side by side without the `script_` prefix; not run here.
- `review2026-12/` (20 Dec 2026): `n73_reading_2026-12-20.md` and `n73_en_2026-12-20.md` (Brackx's reading and English
  revised, changes listed in the header), `n73_sin_x_tokens_2026-12-20.tsv` (his look-alike table with the new bases),
  `image_check_sin_2026-12-20.tsv` (the blind crop check: crop ids, boxes on the line strips, judgements),
  `crib_terrateig_snippets.tsv` (the snippet phrases, page and use), `key_additions_2026-12-20.json`.
- `validation.tsv`: the pairs for `docs/_validate.py`.
- `solve73.py`, `solve73g.py`: the failed September annealers.

## What was tried before (18 Sept 2026)

Annealing against the repo's Spanish 5-gram model (`solve73.py`, `solve73g.py`) with the lowercase groups split into
letters, as whole units, and as context breaks around symbol runs: -2.7 to -3.5 per character with seeds disagreeing.
The 1511-12 nomenclator, the N.74 system and the N.79 "Clave de cifra" table were compared: none fits.

## Remaining gaps
- 72 unread code-group tokens (most once, probably names), 28 tentative group tokens and 8 unvalued sign tokens (`V` 5, `7H`, `CII`, `Q`) - blocker: no-key-material; four context rounds after the crib (Brackx), then the Terrateig snippets of 20 Dec 2026, which reach nothing after l. 66; the minute (AGS Estado leg. 847 fol. 125, not digitised) or Doussinague 1944 p. 520 (not online: archive.org; Google Books metadata only; HathiTrust, searched in Chrome on 20 Dec 2026, does not hold it) would give a crib for the rest
- lines outside every printed phrase used (ll. 1-8, 37-44, 46-49, 52-55, 58-62, 67-124; a paraphrase at l. 48 changed nothing) - blocker: needs-physical-access; no crib reaches them online; the minute or a copy of Doussinague 1944
- look-alike readings 1.50% of letters (18 `sin` read *en*, 44 `X` read *s*/*z* by the model), under the 3% limit - blocker: needs-physical-access; `X` is one sign for r, s and z, which no image splits; 5 `sin` tokens judged *ſin* against the model and 13 unclear at the 1,147-px PARES resolution

## Escalation
- [x] siblings: the Vich ciphered letters on PARES (8714 N.12, N.26, N.39; 8715 N.41-N.79) sorted; none of the deciphered ones is in this key; N.72 (16 Oct 1515) is a clear letter on another matter
- [x] clear-pages: the four images carry only the docket, the clear opening and the dateline
- [x] known-keys: the 1511-12 nomenclator, the N.74 (1519) system and the N.79 table compared; none fits
- [x] print: Terrateig 1963 vol. I pp. 631-634 quotes the letter (used as the crib for ll. 9-31; its further phrases on pp. 631-632, reached as Google Books snippets of FTTRAAAAMAAJ on 20 Dec 2026, used for ll. 32-66); its source, the minute AGS Estado leg. 847 fol. 125, is printed in full in Doussinague 1944 p. 520, not found online (archive.org; Google Books record only; HathiTrust searched in Chrome on 20 Dec 2026: not held); CSP Spain II no. 240 refers to it (Brackx)
- [x] key-rebuild: sign alphabet recovered ciphertext-only by joint annealing, groups read by context in three passes (Brackx); validated here (pass)
- [x] retry: four rounds after the crib re-read every unread group; a solver ranking of the remaining repeated groups gave flat margins; the last round changed nothing. 20 Dec 2026: every look-alike and hole in ll. 32-66 retried against the snippets, and the 57 model-read `sin` = *en* tokens checked on blind crops

## Transcription doubts
- `sin` (84.25, 85.1, 86.9, 5.1, 47.1) - read: *en* (model), kept; checked: image (blind crops c19, c06, c27, c52, c07), decode; the crops show three minims (*ſin*, *es*) where the sense at 84-86 needs *en*: judging error on these crops or the writer's form, left model-assigned
- `sin` (13 tokens, `image_check_sin_2026-12-20.tsv` "unclear") - read: as the model; checked: image; crop cut off or too faint to count minims at 1,147 px
- `ZO` (35.18, in *esfuerço*) - read: hole; checked: image, decode, Terrateig's quotation; the strip shows a looped sign transcribed `ZO`, which gives *m* where the print has *rç*; not settled
- `OT` (32.12, *palabra*) and `xed` (32.7, *ni*) - read: holes; checked: image, decode, Terrateig's quotation; firm values give *c* and *la* where the print has *p* and *ni*

## Maintainer decisions, 20 Dec 2026

- **No `outcome.key_file` (coordinator, 20 Dec 2026).** Brackx's `key_signs.json` and `key_groups.json` give one value per transcribed label, but the transcription keeps look-alike and polyphonic labels as one token (`X` = r, s or z; `sin`/`sim`), and the 20 Dec values are per token (`review2026-12/key_additions_2026-12-20.json`, `groups_per_token`). Named as key files they disagree with `validation.tsv` on 145 of 3,035 read tokens for that reason alone, so the key-against-pairs replay does not apply here; the key files are left unnamed, as before 20 Dec, and Brackx's files are not edited.
- Doussinague 1944 p. 520 not found online after archive.org, HathiTrust (403 to scripts; then searched in Chrome: catalogue, title and full-text search, the book is not held), Google Books (feed and ids vhM3zwEACAAJ, VjsvzwEACAAJ) and BHO's CSP Spain II: recorded as an outside blocker, not a workable gap.
- Terrateig's text is used only as short phrases from search snippets (`review2026-12/crib_terrateig_snippets.tsv`); the book is in copyright and its pages are not reproduced.
- A phrase inside Terrateig's quotation marks counts as the minute's words: it may value a group and decide a look-alike at its token. His paraphrase may decide a look-alike or confirm a tentative value only where it repeats three or more neighbouring words of the decode; a group valued from paraphrase alone stays tentative (a hole): `pin pud` *antes*, `xeo` *manera* (63, 65), `ril` *cierta*, `sif` *firme* (45.20, see below).
- Where a firm value and the print disagree (32 `xed` *la*/*ni*, `OT` *c*/*p* in *palabra*; 35 `ZO` *m*/*rç* in *esfuerço*), the word stays a hole; no firm value was changed.
- `PHI` + `SUPNO` is read as the abbreviation *Sᵈ* (*Santidad*), written as the abbreviation with no letters supplied, so it counts as read: it always follows `bac` *su*, and Terrateig's paraphrase has *S. S.* at two of its five places (50-51, 63).
- The blind crop check was made by the model (Claude Opus 5.5), not a person, so it is no `sign_check` or `human_check`; it was judged on shuffled ids before the key was opened, with 6 controls (4 answered, all right; 2 unclear). Only judgements that agree with the model's value become "image-checked"; the 5 contrary and 13 unclear ones stay model-assigned (three contrary ones fall where the sense needs *en*).
- Brackx's files in `brackx2026/` are left as he sent them; the revision lives in `review2026-12/` and the profile points to it. Credit for the key, the reading and the first crib stays his (issue #94).
- Class kept *decoded, not read*: the look-alike share is under 3% now, but 0.842 is under 95% and the unread stretches (ll. 1-5, 40-47, 52-56, 85-89, 95-100, 114-121) are not scattered holes. The open-avenues tier is not claimed: the letter does not build sentences with only scattered holes.
- The read share is now measured with today's `v10_relabel.py`, which gives Brackx's October file 0.832 (222 holes) where it gave 0.824 (235) on 25 Oct; both figures are stated.
- Claims review (later on 20 Dec 2026): `sif` at 45.20 had been made firm (*firme*, in *firmeza*) from Terrateig's paraphrase alone, against the rule above. Conservative choice: `sif` stays tentative, so the reading has *{?firme}za*, a hole; `X` 45.21 = z stays decided by the paraphrase (a look-alike). Re-measured with `v10_relabel.py`: 1,111 of 1,320 words read, 209 holes, 0.842 (0.8417, was 0.8424); ll. 9-31 0.949 and look-alikes 1.50% unchanged; tentative group tokens 28.
- The snippet row *sería muy peligrosa ...* is used at 56 and 66, not across ll. 55-57: its line field now reads 56, 66, and the covered lines are given as 32-36, 45, 50-51, 56-57 and 63-66 (l. 55 joins the lines no printed phrase reaches). The paraphrase at l. 48 changed nothing and is not counted as cover.
- HathiTrust, a 403 to scripts, was searched in Chrome on 20 Dec 2026: its catalogue has one Doussinague item (*Hispanidad y catolicismo*, 1939), a title search finds only Maravall 1956, a full-text phrase search finds the title only in a 1947 exhibition list. Doussinague 1944 is not held there; the blocker stands.

## Log

- 18 Sept 2026: transcribed; letter-level annealing failed.
- 14 Oct 2026: split from vich1511.
- 23 Oct 2026: Brackx's key, reading, English, token table and scripts (issue #94 and gist) taken in; measured 0.636,
  decoded, not read; `_validate.py` pass.
- 25 Oct 2026: Brackx's update of 23 Oct (21:49), which crossed our take-in: the Terrateig crib and four rounds.
  Gist re-copied; 0.824, still decoded, not read; `_validate.py` pass; prior print recorded (Doussinague 1944).
- 20 Dec 2026: Doussinague 1944 sought online, not found; Terrateig pp. 631-632 snippets used for ll. 32-66; blind
  image check of 57 `sin` tokens (37 settled); revised reading 0.842, look-alikes 1.50%; still decoded, not read.
- 20 Dec 2026 (claims review): `sif` at 45.20 made tentative (paraphrase only); re-measured 0.842 (1,111 of 1,320 words read,
  209 holes); HathiTrust searched in Chrome, Doussinague 1944 not held.
