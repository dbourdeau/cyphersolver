# Apothecary-weight vowel cipher in a late-15th-century Dominican pharmacopoeia (Frankfurt am Main, UB, Ms. Praed. 175, ff. 14r, 22r–30v)

Status: 88 of 96 enciphered pharmacological words exact from the manuscript's own f. 14r key sheet (91.7%; 83 of 96, 86.5%, from the image alone before settling five doubtful signs in context), 93 of 96 (96.9%) confirmed by key or contemporary red rubricator gloss, and 94 of 96 (97.9%) identified including one unglossed single-letter slip. Key supplied on f. 14r; 64 of the 96 words are unglossed in the manuscript; no earlier modern reading found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Source and prior work

- **Manuscript:** Frankfurt am Main, Universitätsbibliothek Johann Christian Senckenberg, Ms. Praed. 175, f. 14r (key sheet) and ff. 22r–30v (18 pages of Latin recipes excerpted from Pseudo-Mesue's *Antidotarium*). Open IIIF manifest `https://sammlungen.ub.uni-frankfurt.de/i3f/v20/4540766/manifest` (`urn:nbn:de:hebis:30:2-44122`), scanned at 1500 px width.
- **Date and origin:** Late 15th century, German-Latin medical miscellany (*Arzneibuch*) from the Dominican convent in Frankfurt am Main, copied in part by Peter Selbstman.
- **Prior publications:**
  - Gerhardt Powitz, *Die Handschriften des Dominikanerklosters und des Leonhardstifts in Frankfurt am Main* (Frankfurt am Main, 1968), describes Ms. Praed. 175 (p. 390–392), notes the key on f. 14r (*Geheimschriftschlüssel*), and remarks that drug names on ff. 22r–30v are partly written in secret script using apothecary weight signs (*Gewichtszeichen*) and partly resolved above the line by the rubricator; it cites Bernhard Bischoff, *"Übersicht über die nichtdiplomatischen Geheimschriften des Mittelalters"* (1954), pp. 15–16, but prints none of the enciphered text beyond the incipit *Oleum de amigdalis dulcibus*.
- **No earlier reading found:** No transcription or edition of the 96 enciphered words on ff. 22r–30v (64 of which have no rubricator gloss) appeared in web searches, Handschriftenportal, or this repository.

## How the cipher works

At the top of f. 14r, under the heading *Nota*, the scribe gives an explicit five-sign vowel key formed from medieval apothecary weight symbols, with minuscule Latin vowels written directly above each sign:

| Code | Weight sign | Plain vowel | Basis |
|---|---|---|---|
| `A` | `℥1` (ounce sign + vertical stroke) | `a` | f. 14r key sheet (*uncia una*) |
| `E` | `℥s` (ounce sign + curved s-stroke) | `e` | f. 14r key sheet (*uncia semis*) |
| `I` | `ʒ1` (dram sign + vertical stroke) | `i` | f. 14r key sheet (*drachma una*) |
| `O` | `ʒs` (dram sign + curved s-stroke) | `o` | f. 14r key sheet (*drachma semis*) |
| `U` | `℈` (scruple sign) | `u` (and `v`) | f. 14r key sheet (*scrupulus*) |

Consonants and standard medieval Latin abbreviations remain in plain script (often with mid-dots separating syllables, a tall open-top `Λ`-like `p`, and a `9`-like `t`), though genuine apothecary dosages (`℥ j`, `ʒ iij`, etc.) also appear in the same recipes and must be distinguished from enciphered words. A contemporary rubricator struck through 30 enciphered headings in red and wrote the clear drug name above (plus two un-struck red glosses on ff. 22r and 27r), leaving 64 enciphered words across the 18 pages completely unglossed.

**Worked line (f. 30r, fox-oil recipe, unglossed):**

- Plain: `Recipe` | Cipher: `U U l . p E m` -> `℈`(u) + `℈`(u) + `l` + `p` + `℥s`(e) + `m` = **UULPEM** ("a fox")
- Plain: `... aquam` | Cipher: `f O n t I U (m)` -> `f` + `ʒs`(o) + `n` + `t` + `ʒ1`(i) + `℈`(u) + `(m)` = **FONTIUM** ("of springs")
- Plain: `et aquam` | Cipher: `m a r I . n E` -> `m` + `a` + `r` + `ʒ1`(i) + `n` + `℥s`(e) = **MARINE** ("of the sea")

## What was happening

Ms. Praed. 175 is a practical bilingual medical handbook compiled at the Frankfurt Dominican priory in the late 15th century. Folios 22r–30v contain a Latin antidotary drawn from Pseudo-Mesue's *Antidotarium* (*Grabadin*), covering therapeutic oils (almond, walnut, hazelnut, violet, dill, elderflower, wallflower, elecampane, poppy, fox, frog, egg, juniper), syrups (sorrel, poppy, licorice, lavender), confections (quince, Chinese rhubarb *raued seni*, asafoetida, camphor, sandalwood), and pills (rhubarb, sarcocolla, hermodactyl). Disguising key materia medica with apothecary weight symbols was a well-known late medieval physician's trade-secrecy convention (Bischoff 1954, pp. 15–16); here a subsequent rubricator resolved most recipe titles in red for easier lookup while leaving two-thirds of the enciphered ingredient names inside the recipes untouched.

## Verification and counting

- **Blind re-copy (AI agent):** Following an AI-drafted maintainer review of ff. 24v and 26v, a fresh blind sign-by-sign re-copy was made of f. 14r and all 18 recipe pages (ff. 22r–30v) from full-resolution scans and 3× grayscale/red-channel zooms without consulting the first copy, then diffed against the original transcription. This verified all reviewer catches on ff. 24v and 26v (`A s s A`/`A s s E`, W35 `e E i r E s`, W32 doubts, W55/W56 strokes visible through red paint, W59 `A l i E` = *alie*, W60 `s A r c O c O l l E` = *sarcocolle*) and caught ten further transcription fixes across the other 16 pages, including closing two additional strict holes (W09 *acetosorum* has a crisp `c` between `A` and `E`; W45 *infusionis* has a tall long `s` between `U` and `I`), restoring `U` and double `ll` in W16 (*citrullorum*), restoring `U` in W96 (*junipero*), and removing spurious cipher vowels where the scan has plain letters in W03, W13, and W76.
- **Strict counts:**
  - **96 enciphered words total** (32 glossed by the rubricator, 64 completely unglossed; 256 vowel cipher signs).
  - **88 of 96 (91.7%)** match the f. 14r key mechanically (8 strict holes listed below).
  - **83 of 96 (86.5%)** from the image alone before settling five doubtful signs in context (W06 *juiubarum*, W10 *frigida*, W15 *cucurbite*, W17 *melonum*, W32 *papaueris*).
  - **93 of 96 (96.9%)** are confirmed when adding the five holes whose red rubricator glosses resolve minor slips or red-paint smears (W04, W55, W56, W81, W84), and **94 of 96 (97.9%)** are identified including one unglossed single-letter slip (W67 *ranis*).
- **Validation and readability notes:** Because the full five-vowel key stands on f. 14r, statistical validation (`validation.tsv`, which pairs the 5 apothecary vowel signs with `plain_*` clear consonants for full-word scoring) is supplementary. The low classical-Latin lexicon score from `docs/_check_reading.py` reflects medieval pharmacological vocabulary (*amigdalis, citonys, juiubarum, raued, sarcocolla, hermodattilis*, etc.) and `(...)` recipe ellipses rather than unreadable cipher text.
- **Scripts:** `python3 decode.py --check` reproduces `decryption.txt` and checks `words.tsv`; `docs/_replay.py praed175 --check` counts all 96 cipher words in the denominator (including the two red-smeared headings W55 and W56 as `unread`), matching the site figure of **88 of 96 (91.7%)** with zero unmarked differences and zero added words.
- No person has compared the signs with the images (both the transcriptions and the maintainer review of ff. 24v and 26v were carried out by AI agents).

## Transcription doubts

- `℥1` (f. 22r, W06 `juiubarum`) - read: `A` (`a`); checked: image, decode; slightly flattened ounce base before a crisp `1`-stroke (`℥1` vs `ʒ1`), settled to `a` by the manuscript's f. 14r key and confirmed by adjacent plain `j u I U b a r (um)` in W07; excluding the five doubtful-sign read words (W06, W10, W15, W17, W32) gives the image-only figure of 83 of 96 (86.5%) beside 88 of 96 (91.7%).
- `f r` (f. 22r, W10 `frigida`) - read: `f r`; checked: image, decode; enlarged crop shows `f` with an elongated flat top bar and short hanging right-side stroke (`r` tucked/ligated under the top bar vs `f` omitting `r`), settled to *frigida* by *aqua frigida uel aqua niuis* and excluded from the image-only count.
- `℥s` (f. 22v, W15 `cucurbite`) - read: `E` (`e`); checked: image, decode; slightly flattened final ounce base before a crisp `s`-stroke (`℥s` vs `ʒs`), settled to `e` by the f. 14r key and confirmed by the contemporary red gloss *cucurbite*; excluded from the image-only count.
- `℥s` (f. 22v, W17 `melonum`) - read: `E` (`e`); checked: image, decode; slightly flattened ounce base after `m` before a crisp `s`-stroke (`℥s` vs `ʒs`), settled to `e` by the f. 14r key in the standard Pseudo-Mesue triad *cucurbite, citrullorum, melonum*; excluded from the image-only count.
- `p` and second `℥1` (f. 24v, W32 `papaueris`) - read: `p` and `A` (`a`); checked: image, decode; enlarged crop shows an unusual `8`-like looped initial letter (`p` vs `8`/`s`) and a flattened dram-like top on the second weight sign before `1` (`℥1` vs `ʒ1`), settled to *papaueris* by the f. 14r key, following clear *albi*, and clear *papaueris* on ff. 25v and 27v; excluded from the image-only count.
- `e E i r E s` (f. 24v, W34 and W35 `[###]`) - read: `e E i r E s` (`eeires`, unread `[###]`); checked: image, decode; 3× zoom confirms both lines carry the same sequence with ounce+s (`E`) in both vowel positions and a final Gothic round `s`, genuinely corrupt in the manuscript and counted as two strict holes.
- `?` (f. 26v, W55 `[sticados]`) - read: unread (`?`, contextual `[sticados]`); checked: image, decode; heavy red paint covers the heading, though inspection of the scan and red channel reveals the initial tall `s`, dram+1 (`I`), ounce+1 (`A`), and the ascender of `d` peeking above/below/through the smear (`s [t] I [c] A d [O s]`), while middle consonants and the opaque right half remain obscured; kept open as a strict hole.
- `?` (f. 26v, W56 `[spodio]`) - read: unread (`?`, contextual `[spodio]`); checked: image, decode; heavy red paint covers the heading, though inspection of the scan and red channel reveals the initial tall `s`, `p`, dram+s (`O`), the ascender of `d`, and a following `I`/`i` stroke (`s p O d I [O]`), while the final sign remains obscured; kept open as a strict hole.
- `ʒ1` (f. 27r, W67 `[ranis]`) - read: `I` (`i`), scribal slip for `A` (`a`); checked: image, decode; enlarged crop shows a flat dram top (`ʒ1` = `i`, yielding `rinis`) contrasting with the hooked ounce top (`℥1` = `a`) in `r A n I s` on f. 30r; counted as a strict hole.
- `?` (f. 29v, W84 `[nardinum]`) - read: unread consonant `?` before `I` (contextual `[nardinum]`); checked: image, decode; enlarged crop shows a garbled `2`/`ʒ`-like loop in place of plain `d` before `I n U (m)`, resolved by the red gloss *nardinū*; counted as a strict hole.

## Escalation

- [x] siblings: inspected the full UB Frankfurt IIIF manifest (`4540766`) for Ms. Praed. 175 across f. 14r and all 18 recipe pages ff. 22r–30v; no duplicate copy of these enciphered Pseudo-Mesue excerpts appears elsewhere in the codex.
- [x] clear-pages: checked all clear Latin recipe prose (`Rp` ingredient lists) and contemporary red rubricator glosses on ff. 22r–30v; clear text confirms the intended drugs for the smeared headings (W55 *sticados*, W56 *spodio*) and glossed slips (W04, W81, W84), while the two corrupt words (W34, W35) have no clear parallel on the leaf.
- [x] known-keys: read the manuscript's own five-vowel apothecary-weight key sheet on f. 14r (*Nota*: `a, e, i, o, u` above `℥1, ℥s, ʒ1, ʒs, ℈`) and checked it against Bischoff (1954, pp. 15–16); all five cipher signs are fixed by the period key.
- [x] print: checked Powitz (1968, pp. 390–392), Bischoff (1954), Handschriftenportal, and Pseudo-Mesue's printed *Antidotarium* (*Grabadin*) for every recipe context; Powitz prints only the incipit, and Pseudo-Mesue confirms the expected Latin sense (*febres*, *epatis/iecoris*) where W34–W35 are corrupt in the manuscript.
- [n/a] key-rebuild: the complete five-vowel key is supplied explicitly on the manuscript's own f. 14r key sheet and leaves no unmapped cipher signs.
- [x] retry: made a fresh blind sign-by-sign re-copy of f. 14r and all 18 pages (ff. 22r–30v) from zoomed grayscale and red-channel crops, closing three former holes (W09 *acetosorum*, W45 *infusionis*, W59 *alie*), fixing seven further word transcriptions, and verifying that every remaining gap is a scribal slip, exemplar corruption, or red-paint obliteration.

## Remaining gaps

Eight of the 96 cipher words are counted as strict holes on the mechanical key-alone count:

- f. 22r, W04 (`p E r s I s`, `[persico]`) - blocker: too-short; scribal slip in the unique witness omitting `-c-`/`-co` in the ciphertext (glossed *persico* in red).
- f. 24v, W34 (`e E i r E s`, `[###]`) - blocker: illegible; unglossed exemplar corruption / dittography with W35 before *antiquas* (where Pseudo-Mesue's *Confectio de raued seni* expects *febres*), beginning with unmistakable plain `e` rather than `f` and ending in Gothic round `s`.
- f. 24v, W35 (`e E i r E s`, `[###]`) - blocker: illegible; unglossed exemplar corruption / dittography with W34 before *opilationem* (where Pseudo-Mesue expects *epatis* or *iecoris*), carrying the exact same `e E i r E s` sequence as W34.
- f. 26v, W55 (`?`, `[sticados]`) - blocker: illegible; heavy red paint smear covers the heading (initial `s`, `I`, `A`, and the ascender of `d` are visible through the paint/red channel, while middle consonants and the opaque right half remain obscured; confirmed as *sticados* by the red gloss and clear *Rp sticados* on the next line; multispectral or infrared imaging would be needed to read the obscured strokes).
- f. 26v, W56 (`?`, `[spodio]`) - blocker: illegible; heavy red paint smear covers the heading (initial `s`, `p`, `O`, `d`, and a following `I`/`i` stroke are visible through the paint/red channel, while the final sign remains obscured; confirmed as *spodio* by the red gloss and clear *Rp spodii* below; multispectral or infrared imaging would be needed to read the obscured final sign).
- f. 27r, W67 (`r I n i s`, `[ranis]`) - blocker: too-short; scribal slip in the unique witness writing a flat dram top (`ʒ1` = `i`) rather than the hooked ounce top (`℥1` = `a`, contrasting with crisp `r A n I s` on f. 30r).
- f. 29v, W81 (`p A p A U E`, `[papauere]`) - blocker: too-short; scribal truncation in the unique witness stopping cleanly at `E` without writing `-r(e)` (glossed *papaue(r)* in red).
- f. 29v, W84 (`n A r ? I n U (m)`, `[nardinum]`) - blocker: too-short; scribal slip in the unique witness garbling the consonant `d` before `I` into a `2`/`ʒ`-like loop (glossed *nardinū* in red).
