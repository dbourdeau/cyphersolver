# Apothecary-weight vowel cipher in a late-15th-century Dominican pharmacopoeia (Frankfurt am Main, UB, Ms. Praed. 175, ff. 14r, 22r–30v)

Status: 85 of 96 enciphered pharmacological words exact from the manuscript's own f. 14r key sheet (88.5%; 82 of 96, 85.4%, from glyph shape alone before settling three slightly flattened ounce signs in context), and 93 of 96 (96.9%) identified including five rubricator-glossed slip/smeared words and three unglossed single-letter slips. Key supplied on f. 14r; 64 of the 96 words are unglossed in the manuscript; no earlier modern reading found.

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

- **Blind second-reader check (AI agent):** A second AI pass inspected the f. 14r key sheet and every folio of ff. 22r–30v blindly from full-page scans and zoomed crops, catching an extra unglossed cipher word on f. 22v (*lini*) and an extra corrupt word on f. 26v, auditing every single vowel sign for `℥`/`ʒ` flattening and scribal slips, and confirming the final Gothic round `s` on f. 24v W34 (`e E i r E s`).
- **Strict counts:**
  - **96 enciphered words total** (32 glossed by the rubricator, 64 completely unglossed; 257 vowel cipher signs).
  - **85 of 96 (88.5%)** match the f. 14r key mechanically (11 strict holes listed below; **82 of 96, 85.4%**, from glyph shape alone before settling three slightly flattened `℥` bases — W06 *juiubarum*, W15 *cucurbite*, W17 *melonum* — whose `1`/`s` stroke is crisp and whose vowel is fixed by the manuscript's f. 14r key sheet).
  - **90 of 96 (93.8%)** are confirmed when adding the five words whose red rubricator glosses resolve minor slips or red-paint obliterations (W04, W55, W56, W81, W84), and **93 of 96 (96.9%)** are identified including three transparent unglossed single-letter slips (W09, W45, W67).
- **Validation and readability notes:** Because the full five-vowel key stands on f. 14r, statistical validation (`validation.tsv`, which pairs the 5 apothecary vowel signs with `plain_*` clear consonants for full-word scoring) is supplementary. The low classical-Latin lexicon score from `docs/_check_reading.py` (`0.129`) reflects medieval pharmacological vocabulary (*amigdalis, citonys, juiubarum, raued, sarcocolla, hermodattilis*, etc.) and `(...)` recipe ellipses rather than unreadable cipher text.
- **Scripts:** `python3 decode.py --check` reproduces `decryption.txt` and checks `words.tsv`; `docs/_replay.py praed175 --check` confirms zero unmarked differences and zero added words.

## Transcription doubts

- `℥1` (f. 22r, W06 `juiubarum`) - read: `A` (`a`); checked: image, decode; slightly flattened ounce base before a crisp `1`-stroke (`℥1` vs `ʒ1`), settled to `a` by the manuscript's f. 14r key and confirmed by adjacent plain `j u I U b a r (um)` in W07; excluding the three flattened-ounce words (W06, W15, W17) gives the image-only figure of 82 of 96 (85.4%) beside 85 of 96 (88.5%).
- `℥s` (f. 22v, W15 `cucurbite`) - read: `E` (`e`); checked: image, decode; slightly flattened final ounce base before a crisp `s`-stroke (`℥s` vs `ʒs`), settled to `e` by the f. 14r key and confirmed by the contemporary red gloss *cucurbite*.
- `℥s` (f. 22v, W17 `melonum`) - read: `E` (`e`); checked: image, decode; slightly flattened ounce base after `m` before a crisp `s`-stroke (`℥s` vs `ʒs`), settled to `e` by the f. 14r key in the standard Pseudo-Mesue triad *cucurbite, citrulorum, melonum*.
- `e E i r E s` (f. 24v, W34 `[###]`) - read: `e E i r E s` (`eeires`, unread `[###]`); checked: image, decode; 3× super-zoom confirms an unmistakable final Gothic round `s` after the second `℥s` (matching `e E i r O s` on the line below), genuinely corrupt in the manuscript and counted as a strict hole.
- `?` (f. 26v, W55 `[sticados]`) - read: unread (`?`, contextual `[sticados]`); checked: image, decode; thick opaque red paint buries the cipher vowel signs on the scan, identified only from the red gloss and clear *Rp sticados* on the next line; counted as a strict hole.
- `?` (f. 26v, W56 `[spodio]`) - read: unread (`?`, contextual `[spodio]`); checked: image, decode; thick opaque red paint buries the cipher vowel signs on the scan, identified only from the red gloss and clear *Rp spodii* below; counted as a strict hole.
- `ʒ1` (f. 27r, W67 `[ranis]`) - read: `I` (`i`), scribal slip for `A` (`a`); checked: image, decode; enlarged crop shows a flat dram top (`ʒ1` = `i`, yielding `rinis`) contrasting with the hooked ounce top (`℥1` = `a`) in `r A n I s` on f. 30r; counted as a strict hole.
- `?` (f. 29v, W84 `[nardinum]`) - read: unread consonant `?` before `I` (contextual `[nardinum]`); checked: image, decode; enlarged crop shows a garbled `ʒ`-like loop in place of plain `d` before `I n U m`, resolved by the red gloss *nardinū*; counted as a strict hole.

## Escalation

- [x] siblings: inspected the full UB Frankfurt IIIF manifest (`4540766`) for Ms. Praed. 175 across f. 14r and all 18 recipe pages ff. 22r–30v; no duplicate copy of these enciphered Pseudo-Mesue excerpts appears elsewhere in the codex.
- [x] clear-pages: checked all clear Latin recipe prose (`Rp` ingredient lists) and contemporary red rubricator glosses on ff. 22r–30v; clear text confirms the intended drugs for the smeared headings (W55 *sticados*, W56 *spodio*) and glossed slips (W04, W81, W84), while the three corrupt words (W34, W35, W59) have no clear parallel on the leaf.
- [x] known-keys: read the manuscript's own five-vowel apothecary-weight key sheet on f. 14r (*Nota*: `a, e, i, o, u` above `℥1, ℥s, ʒ1, ʒs, ℈`) and checked it against Bischoff (1954, pp. 15–16); all five cipher signs are fixed by the period key.
- [x] print: checked Powitz (1968, pp. 390–392), Bischoff (1954), Handschriftenportal, and Pseudo-Mesue's printed *Antidotarium* (*Grabadin*) for every recipe context; Powitz prints only the incipit, and Pseudo-Mesue confirms the expected Latin sense (*febres*, *epatis/iecoris*) where W34–W35 are corrupt in the manuscript.
- [n/a] key-rebuild: the complete five-vowel key is supplied explicitly on the manuscript's own f. 14r key sheet and leaves no unmapped cipher signs.
- [x] retry: re-checked all 11 strict holes and all flattened ounce/dram signs on 2×–3× zoomed crops in a second blind AI pass, confirming W34's final Gothic `s` (`e E i r E s`) and verifying that every remaining gap is a scribal slip, exemplar corruption, or opaque red-paint obliteration.

## Remaining gaps

Eleven of the 96 cipher words are counted as strict holes on the mechanical key-alone count:

- f. 22r, W04 (`p E r s I s`, `[persico]`) - blocker: too-short; scribal slip in the unique witness omitting `-c-`/`-co` in the ciphertext (glossed *persico* in red).
- f. 22r, W09 (`A E t O s O r u (m)`, `[acetosorum]`) - blocker: too-short; scribal slip in the unique witness omitting the consonant `c` at the line break (all four cipher vowels match *acetosorum*).
- f. 24v, W34 (`e E i r E s`, `[###]`) - blocker: illegible; unglossed exemplar corruption / dittography with W35 before *antiquas* (where Pseudo-Mesue's *Confectio de raued seni* expects *febres*), beginning with unmistakable plain `e` rather than `f` and ending in Gothic round `s`.
- f. 24v, W35 (`e E i r O s`, `[###]`) - blocker: illegible; unglossed exemplar corruption / dittography with W34 before *opilationem* (where Pseudo-Mesue expects *epatis* or *iecoris*).
- f. 25r, W45 (`(in) f U I o n i s`, `[infusionis]`) - blocker: too-short; scribal slip in the unique witness omitting or fusing `s` in `-si-` before `onis`.
- f. 26v, W55 (`?`, `[sticados]`) - blocker: illegible; thick opaque red paint buries the cipher vowel signs on the leaf (confirmed as *sticados* by the red gloss above and clear *Rp sticados* on the next line; multispectral or infrared imaging would be needed to read beneath the red pigment).
- f. 26v, W56 (`?`, `[spodio]`) - blocker: illegible; thick opaque red paint buries the cipher vowel signs on the leaf (confirmed as *spodio* by the red gloss above and clear *Rp spodii* below; multispectral or infrared imaging would be needed to read beneath the red pigment).
- f. 26v, W59 (`I r i O`, `[###]`) - blocker: illegible; unglossed corrupt string between *pille* and *solutiue* (crisp ink reads `irio`/`ario`, with no tall `l` for *alie*).
- f. 27r, W67 (`r I n i s`, `[ranis]`) - blocker: too-short; scribal slip in the unique witness writing a flat dram top (`ʒ1` = `i`) rather than the hooked ounce top (`℥1` = `a`, contrasting with crisp `r A n I s` on f. 30r).
- f. 29v, W81 (`p A p A U E`, `[papauere]`) - blocker: too-short; scribal truncation in the unique witness stopping cleanly at `E` without writing `-r(e)` (glossed *papaue(r)* in red).
- f. 29v, W84 (`n A r ? I n U m`, `[nardinum]`) - blocker: too-short; scribal slip in the unique witness garbling the consonant `d` before `I` into a `ʒ`-like loop (glossed *nardinū* in red).
