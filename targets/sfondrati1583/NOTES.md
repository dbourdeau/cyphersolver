# sfondrati1583: Carlo d'Aragona Tagliavia, Duke of Terranova (Governor of Milan) to Baron Paolo Sfondrati (Ambassador in Savoy), Aug-Oct 1583 (BYU Vault MSS 771, catalogue 2077, and Vault MSS 518 f. 3 item 2, catalogue 2518)

Status: read (all texts together 9,059 of 10,252 cipher words, 88.4%, 2 Jan 2027, each letter counted once, every text at 75% or more; 7,668 of 8,910 until 1 Jan 2027). **2 Jan 2027** (Craig Vander Galien): `reading_2077.md` now 1,504 of 1,820, `reading_2518.md` 159 of 204, `items_5493/` 1,298 of 1,511 (issue #6073), and items 7, 9 and 15 added, 1,064 of 1,290 (`items_7_9_15/`, issue #6082). First edition: (`#2077`: `read_share = 0.719`, 1,272 sure cipher words and 496 explicit holes of 1,768 cipher words with `clear_markup=⟨⟩`; companion `#2518`: `read_share = 0.653`, 128 sure cipher words and 68 explicit holes of 196 cipher words; combined `1,400/1,964 = 0.713`, measured identically by `word_audit.py` and `research/reading_audit/v10_relabel.py`). The factored syllabary and short-word layer of this 1583 Spanish Milanese chancery cipher were recovered from the ciphertext of `#2077` (`2,874/3,116 = 92.23%` mapped) and confirmed on held-out companion `#2518` (`286/323 = 88.54%` pre-revision transfer; `288/323 = 89.16%` revised joint `key.tsv`), while unglossed semantic nomenclators, literal numerals, Grade-3 singletons, and editorial repairs remain explicitly bracketed. **30 Dec 2026:** six more letters of MSS 771 (1,234 of 1,519 words at that time, `items_5493/`, issue #5493), and Doria's letter of 21 December 1585 is read (545 of 565 words, `doria1585/`, issue #5498); with the first edition 3,179 of 4,048 (78.5%). **31 Dec 2026:** six more letters from Simancas by Brice Dudout. Three of the Count of Olivares, Rome, 17 May 1585, are read (1,479 of 1,508 words) and two of Juan Andrea Doria are read in part (262 of 285; `olivares1585/`, PR #5546). One of Pedro de Mendoza, Genoa, 28 November 1582, is read in part (285 of 320; `genova1582/`, PR #5547). The same day, four more messages of 1582 by Brice Dudout: Mendoza, 1 December, read beside its clear copy (642 of 663; `genova1416_161/`, PR #5642); Mendoza, 19 December and 28 November, in part (407 of 506 and 37 of 49; `genova1582_171_172/`, PR #5643); Doria, 29 October, in part (550 of 649; `doria1582/`, PR #5644).

Leads: catalogue **2077** (`BYU Vault MSS 771`, vetted 3 Nov 2026) and companion catalogue **2518** (`BYU Vault MSS 518`, Folder 3, Item 2, vetted 11 Nov 2026 with the note *"it belongs with catalogue 2077 and should be worked with it"*). No manuscript images are committed; full studio color IIIF scans are public on BYU CONTENTdm (`https://cdm15999.contentdm.oclc.org/digital/collection/SCMisc/id/50211` for `#2077` Item 6, and `https://cdm15999.contentdm.oclc.org/digital/collection/SCMisc/id/53906` for `#2518`).

## Documents

Brigham Young University, L. Tom Perry Special Collections:
- **Cat. 2077 (`Vault MSS 771`, *Sfondrati Family Papers*, 14 Aug - 26 Sep 1583):** Twelve cipher-bearing items out of 27 digitized records (6 flagship multi-page solid-cipher dispatches: Items 6, 9, 12, 14, 16, 21; 6 partial-cipher items: Items 7, 13, 18, 19, 25, 26; zero key sheet and zero contemporary decipherment across all 27 items). This submission covers **5 selected items** from MSS 771 (`transcript_2077_v2.txt`, `diplomatic_2077_core.txt`): **Items 6, 16, and 21** in full, the inline cipher passages of **Item 19**, and a **2-line transition excerpt of Item 26** (`p. 1 L01-L02`; the rest of Item 26 onto p. 2 remains untranscribed and is listed in the catalogue follow-up below): `170` cipher lines, `3,116` factored tokens across `413` surface types (`IC = 0.01171` surface / `0.01838` base+vowel; 19 lines revised at 4x zoom, documented in `V2_CORRECTIONS.md`).
- **Cat. 2518 (`Vault MSS 518`, Folder 3, Item 2, Milan, 5 Oct 1583; CONTENTdm `53906`, pages `53902-53905`):** Companion Terranova-to-Sfondrati dispatch from a separate archival fonds 9 days later, held out blind during `#2077` key recovery (`transcript_2518.txt`, `diplomatic_2518.txt`: `19` cipher lines across p. 1 and p. 2, `323` factored tokens across `149` surface types; 3 water-stain gaps on p. 1 L01-L03 marked `[stain]` in `diplomatic_2518.txt`). Combined surface inventory across both transcripts is **`431` distinct types** (`3,439` tokens).

## The system and the key (`key.tsv`, `SIGN_CONVENTIONS.md`)

Described directly from `#2077` and `#2518` (and matching Satoshi Tomokiyo's secondary summary of Philip II's 1582 general cipher `Cg.12` at `https://cryptiana.web.fc2.com/code/spanish3.htm`, sections `Cp.30 (1581)` and `Cg.12 (1582)`, which notes that substitute letters use the next letter of the alphabet; no period key sheet or printed Devos/Jensen table was consulted directly):
- **Factored syllable grammar (`<Base>[<VowelMark>][<CodaMarks>]`):** Five right-attached vowel marks (`|` = `a`, `e` = `e`, `+` = `i`, `.` = `o`, `@` = `u`), four coda consonant marks (`'` = `n`, `^` = `s`, `,` = `r`, `:` = `l`), gemination cross (`*`, which mechanically emits doubled `ll, rr, ss, ff` across both transcripts; zero `nn` onsets are emitted mechanically), vowel+`m` dots (`8. = am`, `7. = em`, `5_m = im`, `14|. = tam`, `96. = cum`), literal-numeral overbar (`~`: `11~`, `100~`, `2~`, `3~`, `5~`, `10~`), and cancellation circle (`°`).
- **Bare vowels, `f = e` letter substitute, and consonant bases:** Bare vowels and homophones (`7, f = e`, `8, Δ = a`, `5 = i`, `21 = o`, `18 = u`, `{, 17 = y`), 19 single-consonant bases (`1..22` plus `D = ch`, `15 = x`), consonant-cluster bases in the `23..34` series (`23=bl, 24=br, 26=cr, 27=dr, 29=fr, 31=gr, 32=pl, 33=pr, 34=tr` attested; slot `25` is unattested, and `28` and `30` remain Grade-3 singletons), and inflected stem **`60 = auis-`** (`auisa, auisar, auise`). Bare `31=fa` / `31:=fal` and singleton `31.=gro` (*peligro*) are separated in `key.tsv`.
- **Handwritten `<1-digit>+{1,4,6}` forms vs. contextual alternatives:** Because attached `|`, `+`, and `@` resemble digits `1`, `4`, and `6`, `36=fu, 41=ha, 46=hu, 56=ju, 61=ga, 66=gu, 91=ca, 96=cu, Di=cha` and bare `24=di` (distinct in the grammar from vowel-bearing `24=br-`) reproduce directly in `decrypt.py`. By contrast, bare `21` emits `o`, bare `16` emits `z`, and bare `26` emits `a`; proposed readings *da*, *bu*, and *du* are contextual alternatives and are bracketed `[word]` everywhere in `reading_2077.md` and `reading_2518.md`, as are cursive `11+/11|` vs. `14+/14|` disambiguations and `32+` vs. `34` scan doubts.
- **Recovery provenance and crib check (`scripts/`):** No clear passage was used as a crib during syllabary recovery: `scripts/solve_cg12.py` and `scripts/refine_cg12.py` read only the cipher token stream `transcript_2077_v2.txt` (seeding `f = e` from Tomokiyo's `spanish3.htm` note and boosting general 1580s diplomatic terms in `scripts/lm_goldenage1583.py`), while the clear Spanish framing (`Item 19`, `Item 26`, and `Item 7`'s clear `Duque de Joyosa`) was consulted afterward to check historical context and reading boundaries. The held-out `mendoza1589` synthetic control (`scripts/synthetic_control_1583.py`) encrypted individual letters with homophones and nulls rather than a factored syllabary; manual contextual analysis and 4x scan checks then produced `key.tsv`. The packaged decoder (`decrypt.py`) and validator (`validate.py`) are strictly mechanical and unboosted.
- **Provenance-graded nomenclator layer (`key.tsv`, `holes.md`):** Eleven short structural/morphemic codes (`56' = jun`, `56^ = jus`, `23=/23=^ = cosa/cosas`, `xe = manera`, `quol = qual`, `79/79^ = carta/cartas`, `224/224^ = mi/mis`, `12° = ''`) are in `key.tsv`; all 91 remaining unglossed nomenclators and overbarred numerals stay open (`?`) in `key.tsv` and explicitly bracketed `{tok?}` in the readings (for example, *franceses* for `{98e=^?}` remains an unverified contextual hypothesis).

## Transcription doubts

- `35| 12|` (`Item 6 p. 2 L15`) - read: `35| 12|` (*haya passado*); checked: image, decode; initial `v2` log row #6 mistakenly proposed `35| 21` (*jornada*, which actually sits on `L14`), whereas the separate initial upright of `12|` is clear on the crop and `transcript_2077_v2.txt` retains `35| 12|` (corrected in `V2_CORRECTIONS.md`).
- `24` vs. `22+` (`Item 16 p. 2 L23-L24`) - read: `24` kept in `transcript_2077_v2.txt` (*codision* on `L23`, *que dio* on `L24`); checked: image, decode; `L24` shows a single `2` plus cross (*que dio*) while `L23` *codision* (`[comision]`) is a plausible missed `22+` candidate (`V2_CORRECTIONS.md` row #11 updated).
- `22,` vs. `22|,` (`Item 21 p. 3 PS02`) - read: `22,` kept open in `transcript_2077_v2.txt` (`[22,]gen`, bracketed `[margen]`); checked: image, decode; two `2`s and a lower comma are visible with a faint terminal upright that favors `22|,` (*mar* compositionally), left unedited pending independent palaeographer review.
- `32+` vs. `34` (`#2518 p. 1 L08` `[pliego]`, `#2518 p. 1 L15` `[cumplimiento]`, `Item 21 p. 3 PS07` `[suplico]`) - read: bare `34` kept open in both transcripts; checked: image, decode; a visible intermediate `2`-hook on the crops favors `32+` (*pli*) compared against the angular `34.` on `#2518 L14`, so these are likely transcription slips rather than proof that bare `34` equals *pli*.
- `11+/11|` vs. `14+/14|` (recurring cross-bearing forms across `#2077` and `#2518`, e.g. `Item 21 p. 2 L25` *ni lo uno ni lo otro*) - read: `14+`/`14|` in transcripts, disambiguated inside `[word]` brackets; checked: image, decode; `11e` and `14e` separate cleanly on the crops, whereas cross-bearing `11+` and `14+` are harder to separate visually and are kept bracketed rather than claimed as a systematic scribal merger.
- `46` (`Item 6 p. 1 L06`, mechanical `eldehumala`) - read: `46` in `transcript_2077_v2.txt`, bracketed `[?humala]` in `reading_2077.md`; checked: image, decode; unclear whether `46` is a `4@=hu` syllable or a separate code/name fragment.
- `[stain]` (`#2518 p. 1 L01-L03`, 3 bleached water-stain spots) - read: `[stain]` in `diplomatic_2518.txt` and `{stain?}` in `reading_2518.md`; checked: image, decode; ink is bleached out across 2-3 tokens per line on the scan and the surrounding decoded clauses break off at each gap without fixing the missing signs, so zero conjectural tokens are transcribed.

- items_5493, words where the key gives another letter than the reading - read: as copied, bracketed; checked: image (contributor, with the decoded text at hand), decode.
- olivares1585, fifteen signs listed in olivares1585/NOTES.md - read: as listed there; checked: image (contributor), decode, transcription (blind second copies of part of the pages); where the image does not settle the sign, the word is a hole.
- genova1582, *auiso*, *hombre*, *Blasio*, *uaria*, *cesara* - read: as in the merged blind copy; checked: image (two blind copies, a third for the differences), decode; the signs give other letters; holes.
- genova1416_161, the number 11, *hermano*, *Aumena*, *que*, *dizes* in the clear copy; a sign copied as 4 that stands for p - read: as copied, holes; checked: image (two blind copies, a third for the differences), decode.
- genova1582_171_172, *diz que* (copied *dia que*; the sign is a cursive a = z) and 14 signs with `?` - read: *diz*, probable, a hole; checked: image (blind copies), decode, the second encipherment.
- doria1582, `2?` (p1 L09, probably `{` = y), `18|`/`18+` (p1 L04), and `19@`, `19.`, `14|` that look like slips - read: as copied; checked: image (blind copies), decode, the duplicate no. 191.
- doria1585, `Jim` or `Jum` (también or tanto) and the badly written signs of page 1 - read: as copied; checked: image (contributor), decode.

## Validation (`validate.py`, `validation.txt`)

`validate.py` loads every mapping directly from `key.tsv`, normalizes decoded text via `clm.norm(..., scheme="early", spaces=False)` so `j->i` and `v->u` fold cleanly before scoring, and evaluates against Cyphersolver's built-in order-5 `DenseLM` (`es-golden-age-nospace`, zero overlap) and unboosted `lang/lexicons/es.json.gz` (ZERO custom boosts; `var > 1e-12` variance guard; zero hardcoded PASS strings; zero dummy CLI flags):
1. **Cat. `#2077` v2 (`transcript_2077_v2.txt`, `2,874/3,116 = 92.23%` mapped, `6,196` chars):**
   - Real text: `LM/ch = -2.1567`, `WordHit = 0.9444`, `Len3Hit = 0.9244`, `Cov>=4 = 0.5077`, `Cov>=5 = 0.3773`.
   - 200 shuffled keys: `LM/ch = -4.5663 +/- 0.2640` (`max = -3.8823`, **z = +9.13**), `Cov>=4` **z = +8.53**, `Cov>=5` **z = +8.30** (`0/200`, `p = 0.0050`).
   - 200 shuffled streams: `LM/ch = -3.3114 +/- 0.0216` (`max = -3.2643`, **z = +53.42**), `Cov>=4` **z = +30.26**, `Cov>=5` **z = +39.23** (`0/200`, `p = 0.0050`).
2. **Cat. `#2518` pre-revision transfer (`286/323 = 88.54%` mapped, `632` chars, dropping post-OOS additions `14|.=tam`, `96.=cum`, `31.=gro`):**
   - Real text: `LM/ch = -2.2090`, `WordHit = 0.9330`, `Len3Hit = 0.9160`, `Cov>=4 = 0.5047`, `Cov>=5 = 0.3718`.
   - 200 shuffled keys: `LM/ch = -4.5010 +/- 0.2683` (`z = +8.54`), `Cov>=4` `z = +6.90`, `Cov>=5` `z = +6.52` (`0/200`, `p = 0.0050`).
   - 200 shuffled streams: `LM/ch = -3.3211 +/- 0.0652` (`z = +17.05`), `Cov>=4` `z = +10.16`, `Cov>=5` `z = +12.96` (`0/200`, `p = 0.0050`).
   - *(The earlier standalone pre-revision script `scripts/oos_test_2518.py`, which also retained `17=de`, scored `LM/ch = -2.2025`, `Shuf-Key z = +7.87` to `+8.31`, `Shuf-Strm z = +16.12` to `+17.25`, `p = 0.0050`.)*
3. **Cat. `#2518` revised joint edition (`key.tsv`, `288/323 = 89.16%` mapped, `638` chars; adds `14|.=tam` and `96.=cum` [0x in `#2077`, 1x in `#2518`], so not strictly blind):**
   - Real text: `LM/ch = -2.2203`, `WordHit = 0.9333`, `Len3Hit = 0.9167`, `Cov>=4 = 0.5047`, `Cov>=5 = 0.3793`.
   - 200 shuffled keys: `LM/ch = -4.5014 +/- 0.2670` (`z = +8.54`), `Cov>=4` `z = +7.37`, `Cov>=5` `z = +7.22` (`0/200`, `p = 0.0050`).
   - 200 shuffled streams: `LM/ch = -3.3397 +/- 0.0645` (`z = +17.36`), `Cov>=4` `z = +10.56`, `Cov>=5` `z = +13.73` (`0/200`, `p = 0.0050`).
4. **Cyphersolver standard order-4 refitting test (`docs/_validate.py`):**
   - Independently run against both documents (shuffling ciphertext and refitting a key): **`#2077` PASS** (`-2.074` vs. best of 6 shuffled-ciphertext refits `-2.385`); short **`#2518` UNDERDETERMINED** (`-2.178` vs. `-1.980`). The chunk-shuffle order-5 test in `validate.py` is complementary and does not certify individual sparse rows.
5. **Mutated-key negative controls (zero CLI flags):**
   - Replacing all non-open values in `key.tsv` with `'e'` AND separately with `'a'` both dynamically produced `LM/ch = -5.69..-5.61`, `z = +0.00`, `p = 1.0000`, `DECISION: FAIL`, and exit code `1`.
6. **Independent blind held-out test on `BYU Vault MSS 771`, Item 25 (`#1023`, 28 Nov 2026):**
   - Pre-registered blind test by Brice Dudout (`@bdudout`, manifest SHA-256 `6c934413...`) applying `key.tsv` once to an unseen, blindly transcribed dispatch (`H1_item25_p2.txt`, `369` tokens): **`329/369 = 0.892` mapped** (`718` chars), **lexical coverage `L = 0.829`** vs. best of 200 shuffled controls `0.515` (median `0.331`, gap `+0.314 >= 0.30`): **PASS**.

## Decryption, reading, and extent (`decryption_*.txt`, `reading_*.md`, `translation_*.md`)

- **Unedited mechanical decryption (`decrypt.py` -> `decryption_2077.txt`, `decryption_2518.txt`):** Applies `key.tsv` strictly to `transcript_2077_v2.txt` (`2,874/3,116 = 92.23%`, `242` open mechanical tokens) and `transcript_2518.txt` (`288/323 = 89.16%`, `35` open mechanical tokens) with zero LM or overrides.
- **Readings and hole audit (`reading_2077.md`, `reading_2518.md`, `holes.md`, `word_audit.py`):** Restores the Item 21 p. 2 L26-27 to p. 3 L01 clause, preserves mechanical doubled-consonant spelling, declares minor `c/ç` normalization and Item 19 circled cancellation (`2° 3°`), and brackets every unglossed nomenclator, literal numeral, water-stain lacuna, absorbed open sign, Grade-3 singleton, graphic alternative, and scribal repair. `word_audit.py` and `research/reading_audit/v10_relabel.py` (`clear_markup=⟨⟩`) agree identically: `#2077` measures **`1,272/1,768 = 0.719`** (`496` holes) and `#2518` measures **`128/196 = 0.653`** (`68` holes; combined `1,400/1,964 = 0.713`), placing both in **partial** extent.

## Historical verification (Milan and Turin, Aug-Oct 1583)

- **Joyeuse, Nevers, and Turin's garrison (`#2077` Item 6, 14 Aug 1583):** Reports the alarm in Savoy over the arrival of Anne, Duc de Joyeuse (*el de Joyosa*, independently written in clear as `Duque de Joyosa` in MSS 771 **Item 7**, and attested in Florence on 15 July 1583 in Giuliano de' Ricci's chronicle, fol. 508r) and news of Louis Gonzaga, Duke of Nevers (*la del `{58=?}` de la Neuers*); praises `{hom?}`'s decision to ride out by post to meet Joyeuse rather than antagonize those `{cem^?} {98e=^?}` and approves reinforcing Turin's garrison with infantry.
- **Asti, Savoy succession contingency, and Montmorency negotiations (`#2077` Item 16, 6 Sep 1583):** Refutes rumors about troops toward Asti while confirming secret contingency discussions *"in case the death of the `{58=?}` should occur"* (*sobre lo que en caso que sucediera la muerte del `{58=?}` se debria hacer*). Joan Davies (*Historical Journal*, *"Neither Politique nor Patriot? Henri, duc de Montmorency and Philip II, 1582-1589"*, n. 23) independently documents the September 1583 *Propositión y respuesta de Memoransi* signed by **Alessandro Constantino** and **Ferrante Pagano** enclosed with Terranova's 25 September 1583 letter to Philip II (`AGS Estado 1258, ff. 165-166`). In Item 16 p. 2 L25, Terranova expresses astonishment at a **reported offer** of `{100~?} mil [ducados] de rrenta` (mechanical `[100~] mil acados de rrenta`: currency `[ducados]` uses contextual `26=du` and "annual income" interprets *renta*).
- **Gian Andrea Doria, Don Pedro de Aragón, and Languedoc maritime fortresses (`#2077` Item 21, 21 Sep 1583):** Proposes sending the original Montmorency draft and signed note to `{him?}` aboard the `{ca^?}` of `{nul?}` Doria (named `[juan] Andrea` on p. 2; `{ca^?}` stays open rather than forced to "galleys") on the departure of **Don Pedro de Aragón, my `[hijo]`**, with Ferrante going to `[barcelona]` and `[embiar]`ing the papers in his `[compañia]`; the cipher postscript quotes an Italian marginal clause concerning a firstborn son and Montmorency's consent to `{2~?}` or `{3~?}` maritime fortresses, asking whether it was a *yerro de pluma*.
- **Genoa frigate and St. Gotthard route (`#2518`, 5 Oct 1583):** Coordinates `{5~?} mil {71=^?}` by the `{10~?}` of October and writes to `Genoua` to `[embaxador] Don Pedro de [mendoça]` so `la fragata` is `[patroniçada]` by a trustworthy `{hol?}`; the clear postscript cites **Pompeo della Croce** (*Pompeo de la Cruz*) on a traveler crossing the St. Gotthard Pass toward Varese.

## Prior work (checked 3 Nov, 11 Nov, and 20 Nov 2026)

No prior decipherment or edition of `BYU Vault MSS 771` (`#2077`) or `Vault MSS 518` f. 3 item 2 (`#2518`) was found in BYU finding aids, DECODE, Satoshi Tomokiyo's Cryptiana (`https://cryptiana.web.fc2.com/code/spanish3.htm` and `savoy.htm`), George Lasry's `GL.htm`, or web literature. DECODE record `R9318` (*"Duca di Terranova"*, Munich, noted on catalogue 2518) was **not tested** here; likewise, `BYU Vault MSS 518` folder 4 item 24 (CONTENTdm pointer `54152`, catalogued as *"deciphered text sent by Aragona Tagliavia"*) was not tested and may provide an independent check on the open codes. Tomokiyo's web survey (`https://cryptiana.web.fc2.com/code/spanish3.htm`, sections `Cp.30 (1581)` and `Cg.12 (1582)`) summarizes offline studies by J. P. Devos (1950) and De Lamar Jensen (1964) without reproducing a numeric key table.

## Remaining gaps

- **Unglossed semantic nomenclators and literal numerals (`91` open types: `242` mechanical tokens in `#2077`, `35` mechanical tokens in `#2518`, total `277`)** - blocker: open-codes; the counts are those of the first edition; `sim`, `hom`, `him`, `58=`, `cem`, `ful`, `sa`, `95`, `Si`, `hol`, `Co` and `48=` have since been read from other letters, while `{xol?}`, `{71=^?}`, `{21=?}`, `{38=?}` and others and overbarred numerals require an archival key sheet or a contemporary decipherment (such as `BYU Vault MSS 518` f. 4 item 24, pointer `54152`, or DECODE `R9318`) to fix exact Spanish headwords.
- **Three bleached water-stain lacunae on `#2518 p. 1 L01-L03` (`[stain]`) and ambiguous cursive strokes / graphic collisions (`268` repaired words + `30` uncertain spans)** - blocker: illegible; ink is bleached out at the three `#2518` stain spots on the scan, and cross-bearing `11+/11|` vs. `14+/14|`, `32+` vs. `34`, graphic collisions (`21`, `16`, `26`), and Grade-3 singletons stay bracketed in `reading_2077.md` and `reading_2518.md`.
- **The small loop sign ("o") and its marked forms (o+, o-, o°, o-^, o., oe) untested; the large looped ℓ = d only probable** - blocker: open-codes; Brice Dudout's frozen test of "o" = n on MSS 771 items 7, 13, 18 (29 Nov 2026) had no power (0 occurrences), ℓ = d is in the key graded probable only (3 of 4 through restorations); the next step he names is to count each form on unread letters, freeze, and measure once. N = m (18/24 on held-out item 15) and bare N = me are in the key since 1 Dec 2026 (`key_addendum_2026-12-01.tsv`).

- **items_5493: 213 words, reading_2077.md 316, reading_2518.md 45** - blocker: open-codes; each is in `items_5493/gaps.tsv` with its signs and the reason: open code words, slips, doubtful signs, `b = a` in item 25.
- **items_7_9_15: 226 words** - blocker: open-codes; each is in `items_7_9_15/gaps.tsv`: a sign value the key does not give (86), doubtful on the scan (74), written so by the clerk (34), open code words (20), `ℓ = d` only probable (12).
- **doria1585: 9 words on a doubtful sign or a code word that is only probable, and the code `ne`** - blocker: open-codes; each stands once or twice.
- **doria1585: 10 words with a slip** - blocker: illegible; the cipher has another letter than the word.
- **olivares1585: code words and two syllables with a value only proposed there** (*galeras*, *copia*, *Señoria*, *particular*, *quantas*, *tiempo*, *franceses*, *quanto*, *hombre*, *platica*, *Cardenales*, *auiso*, *Jaen*, *enojado*, *Inglaterra*) - blocker: open-codes; most stand at one place.
- **olivares1585: words with a sign that the image does not settle** (*Nauers*, *Esta*, *Rey*, *Borbon*, *tenia*, *pudiese*, *transferido*, *muda*, *biue*, *de*, *platica*, *aduertido*, *España*) - blocker: needs-physical-access; the images are about 950 pixels wide.
- **olivares1585: words whose letters are not the ones needed, or lack one** (*Adelantado*, *fue*, *paño*, *Su Santidad*, *Baston*, and ten in no. 145) - blocker: illegible.
- **olivares1585: *sado* and a second *el* (80), *diz* (145), the 29 closing signs of no. 80** - blocker: workable; not understood.
- **genova1582: 23 code words without a published value, or in an inflected form, 7 words that are only probable** - blocker: open-codes; proposals are in genova1582/reading.md.
- **genova1582: *auiso*, *hombre*, *Blasio*, *uaria*, *cesara*** - blocker: illegible; the signs do not spell the word that the sense asks for.
- **genova1582: images 3 and 4** - blocker: workable; not opened.
- **genova1416_161: 21 words of no. 161 and 4 of no. 160** - blocker: illegible; doubtful in the clear copy, variants, or only in no. 161; the sense is known.
- **genova1582_171_172: code words, and the run of eight words at 171b L20** - blocker: open-codes; the run looks like filling.
- **doria1582: code words without a published value, or in an inflected form** - blocker: open-codes; the proposals are in doria1582/NOTES.md.
- **doria1582: Doria's other letter of the same day, no. 183, and the decipherment noted on the back of no. 190** - blocker: workable; not looked for.
- **A key addendum for Cg.12 from the letters of 1582** - blocker: workable; values with a clear text stand in genova1416_161.
- **mendoza1587: 19 words of 1419,5 and 15 of 1419,7** - blocker: open-codes; *así*, *bien*, *gente*, *más* and *Señoría* rest on the sense and the alphabetical order; the others are slips or doubtful signs.
- **olivares1585/nos81_82: 32 words, 13 of them with `him` (S.M.) or `som` (V.m.)** - blocker: open-codes; a passage of the time that shows either sign would settle them.
- **The three-line note in cipher on the back of EST,LEG,1418,81 (image 4)** - blocker: workable; not copied.

## Catalogue 2077 follow-up

The first edition covers MSS 771 items 6, 16 and 21, the cipher in item 19, item 26 p. 1 L01–L02, and the MSS 518 companion. Items 12, 13, 14, 18, 25 and 26 were filed on 30 Dec 2026 (next section).

- MSS 771 items 7, 9 and 15 are in `items_7_9_15/` (Craig Vander Galien, with Gemini and Claude, 2 January 2027): 1,064 of 1,290 cipher words. Every open word is in `items_7_9_15/gaps.tsv`. Brice Dudout decoded items 7 and 9 first and tested a value on item 15 in [PR #1017](https://github.com/dbourdeau/cyphersolver/pull/1017). Item 22 has no cipher, by Craig Vander Galien's report.
- With these three every item named in catalogue entry 2077 has a reading, so the entry left `catalogue.json` on 2 January 2027. In its BYU numbering it listed items 7, 9, 12, 13, 14, 18, 25 and the rest of 26; it did not name item 15.

## Six more letters of MSS 771 (`items_5493/`, Craig Vander Galien, issue #5493, 30 Dec 2026)

Terranova to Sfondrati, 31 August to 26 September 1583. The key is used unchanged, with the addendum of 1 Dec 2026. Brice Dudout was the first to use it on items 12 and 14 and tested it on item 25.

| Item | Date | Cipher words that come out exactly |
|---|---|---|
| 12 | 31 August 1583 | 351 of 417 (84.2%) |
| 13 | 31 August 1583 | 51 of 63 (81.0%) |
| 14 | 31 August 1583 | 516 of 585 (88.2%) |
| 18 | 8 September 1583 | 57 of 66 (86.4%) |
| 25 | 15 September 1583 | 170 of 202 (84.2%) |
| 26 | 26 September 1583 | 153 of 178 (86.0%) |

- The table has the counts of issue #6073 (2 Jan 2027), 1,298 of 1,511. On 30 December 2026 we had 1,234 of 1,519, with 21 words counted as holes for a letter that differed without a mark; the new files have no such word. The contributor's first count, 1,206 of 1,467, took the two-word codes (`sim`, `hom`, `him`, `gal`) as one word.
- 26 code words, each in at least three places in at least two letters. Thirteen were already proposed in sfondrato1582 or genova1418 and seven in `holes.md`; six are new: gel parte, 40 agora, gal para que, yul Saboya, 40= después, cel ocasión.
  They rest on the sense. Carlos Ortega's order of the table (next section) supports them: 324 of 325 pairs are in alphabetical order, by his count. Since 2 January 2027 they are in the older readings too.
- Item 25 is dated 15 September 1583 on its third page; the library's list has 25 September. We opened that page and saw the date.
- Images opened in the review: https://cdm15999.contentdm.oclc.org/digital/iiif/SCMisc/50234/0,300,1721,900/1721,/0/default.jpg (item 14, p. 1, no sign-by-sign comparison) and
  https://cdm15999.contentdm.oclc.org/digital/iiif/SCMisc/50290/full/1000,/0/default.jpg (item 25, p. 3).
- Not checked: the signs against the scans; the contributor's test with shuffled keys. No person has checked the reading.

### Second pass and items 7, 9 and 15 (Craig Vander Galien, issues #6073 and #6082, 2 Jan 2027)

- Item 25 was copied twice more from the scan without the key, by two AI models. In eleven places the copies had `xe`; the sign is `re` by the rule of the next letter, *que* (*la gente que se leuanta*). We opened the page (SCMisc 50289): the sign is large, with a loop at the top, and is not the small `2e` of the same page. The sense takes *que* in all eleven. Without them item 25 is 159 of 202 (78.7%).
- Items 7, 9 and 15: 116 of 136, 639 of 799, 309 of 355. Brice Dudout decoded 7 and 9 first and tested N = m on 15 (#1017). The large `Xe` (*que*) stands beside the small `re` (*manera*) in item 15.
- Checked in the review with our own script: every word without a mark is what the signs give under the folder's `key.tsv` in all nine letters, and every added code word stands in another merged folder of this cipher (some here with a capital, `Lim`, `Sa`, `Co`, `Xa`, `Xal`); the single letters follow the rule of the next letter. Words in `reading_2077.md` and `reading_2518.md` compared with the key output in the same way.
- Some values stand at one place only in the folder they come from (`vil` *resolucion*, `pim` *uerdad*, `48=` *dinero*, `49=` *dios*, `gil` *particular*).
- Not checked: the signs of items 7, 9 and 15 against the scans. No person has checked the readings. Run on 2 January 2027 when the files were put in: `docs/_replay.py sfondrati1583 --check` (no unmarked difference) and `decode.py --check` in `items_5493/` and `items_7_9_15/` (both pass).

## Juan Andrea Doria to Philip II, Loano, 21 December 1585 (`doria1585/`, Carlos Ortega, issue #5498, 30 Dec 2026)

EST,LEG,1418,77, [PARES 3582510](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3582510), one of the 30 letters of catalogue 745. Same cipher (Cg.12), read with the key of this folder: 545 of 565 cipher words (96.5%).

- Added: `;` below = m, 25 = cl, 4 = h and 16 = z in this hand, a ring cancels a sign, and about forty code words. A single letter stands for the one before it in the alphabet (S. Tomokiyo's rule).
- **The code words follow the alphabet**, in five series: plain numbers (a to co), underlined numbers (co to f), syllables (g to n), syllable + l (n to s), syllable + m (s to v). In the syllables the order is by consonant and then by vowel.
  This rule narrows every open code word of this folder, of sfondrato1582 and of genova1418.
- The code `ne` is not read. Eight code words are only probable: Venecia, cuidado, comissión, sospecha, officio, ministro, Constantinopla, grande.
- Checked in the review: the key of this folder gives 815 of 924 signs, the added rules the rest; `docs/_replay.py` reproduces the text. Not checked: the photographs (PARES answered 403 to one plain request, and we stopped); the contributor's tests, which we read but did not run. No person has checked the reading.

## Olivares and Doria, 1585-86 (`olivares1585/`, Brice Dudout, PR #5546, 31 Dec 2026)

Five duplicates of EST,LEG,1418, all from the list of catalogue 745, read with the key of this folder, the next-letter rule and the code words published in issues #5493 and #5498 and in `targets/genova1418`.
Full notes: [`olivares1585/NOTES.md`](olivares1585/NOTES.md). The profile of the pull request is kept as `olivares1585/profile_PR5546.json`; the entries in force are in `profile.json` here.

| EST,LEG,1418 | From | Date | Cipher words | Sure | State |
|---|---|---|---:|---:|---|
| 79 ([PARES 3582531](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3582531)) | Olivares, Rome | 17 May 1585 | 345 | 338 (98.0%) | read |
| 80 ([PARES 3582543](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3582543)) | Olivares, Rome | 17 May 1585 | 498 | 490 (98.4%) | read |
| 83 ([PARES 3582760](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3582760)) | Olivares, Rome | 17 May 1585 | 665 | 651 (97.9%) | read |
| 46 ([PARES 3581176](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3581176)) | Doria, Genoa | 11 July 1585 | 129 | 122 (94.6%) | read in part |
| 145 ([PARES 3583823](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3583823)) | Doria, Genoa | 27 February 1586 | 156 | 140 (89.7%) | read in part |
| All | | | 1,793 | 1,741 (97.1%) | |

- With the published key and the letter rule alone: 1,582 of 1,793 (88.2%). Values proposed in the pull request (hombre, tiempo, Señoria, galeras and others) are marked P in `olivares1585/key.tsv` and count as holes.
- The 29 closing signs of no. 80 give no words and are not counted.
- Nos. 46 and 145 have a full blind second copy; nos. 79, 80 and 83 have one of the first cipher page only. On each letter the key scores above 200 shuffled tables. Both controls were run again in the review, with the same result.
- **Print (31 Dec 2026).** Hübner's *Sixte-Quint* (Paris 1870, three volumes, https://archive.org/details/sixtequint03hbne) prints letters of Olivares from Simancas, Estado, Roma, leg. 945 and following.
  We searched the machine-read text and the tables of contents: none is of 17 May 1585. The first ones of that spring are to the Duke of Nevers (30 May) and to the King (4 June). The pages themselves were not read through.
  Hübner agrees with no. 79 on one point: the Archbishop of Nazareth, Fabio Mirto Frangipani, was made nuncio in France, and Cardinal d'Este said that Nazareth had once called the Duke of Guise as king the only way to save France (vol. 1, pp. 312-313).
  In no. 79 the Archbishop says that the Pope and everyone should help the Duke of Guise to reign.
- Not checked: the images; Vargas-Hidalgo (2002); Devos (1950); the originals of these duplicates. No person has checked the reading.

## Pedro de Mendoza to Philip II, Genoa, 28 November 1582 (`genova1582/`, Brice Dudout, PR #5547, 31 Dec 2026)

EST,LEG,1416,153, [PARES 6713199](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/6713199), images 1 and 2. On no list of our catalogue. Read in part with the key unchanged. Full notes: [`genova1582/NOTES.md`](genova1582/NOTES.md);
the profile of the pull request is kept as `genova1582/profile_PR5547.json`.

- Two blind copies and a third for the differences, hashed before the decode. The key gives a value to 470 of 536 signs, 496 with the next-letter rule (decoded again in the review), and scores above all 400 shuffled keys.
- **Count.** Two AI readers worked apart. 266 of 320 words are certain for both, and 19 more are code words with a value published before: 285 of 320 (89.1%). This is the figure used here, by the same rule as for the other letters.
  The contributor's figure "by sense" is 292 (91.2%); it adds 7 words that are only probable.
- 28 = *fl* (in *enflaquecer*) is a good candidate for the key, which has 28 = *tu* from one place. Not added here.
- Images 3 and 4 were not opened; they may hold the rest of the letter or a note on a decipherment.
- *hombre*, *tiempo* and *Señoria* for `hi`, `lim` and `cim` were proposed here and in `olivares1585/` on the same day by the same contributor. They still count as holes.
- Not checked: the images; the contributor's test with shuffled keys; the files of the two readers, which are not in the folder. No person has checked the reading.

## Four more messages of 1582 (Brice Dudout, 31 Dec 2026)

All from EST,LEG,1416, with the key unchanged and the next-letter rule. Each folder has its own full notes.

| Folder | EST,LEG,1416 | From, date | Cipher words | Counted | State |
|---|---|---|---:|---:|---|
| [`genova1416_161/`](genova1416_161/README.md), PR #5642 | 161 ([PARES 6713921](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/6713921)) | Mendoza, Genoa, 1 December 1582 | 663 | 642 (96.8%) | read, known in clear at the time |
| same | 160 ([PARES 3578849](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578849)), nine struck passages | same letter | 57 | 53 (92.9%) | read in part, known in clear at the time |
| [`genova1582_171_172/`](genova1582_171_172/README.md), PR #5643 | 171 and 172 ([PARES 3578918](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578918), [3578922](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578922)) | Mendoza, Genoa, 19 December 1582 | 506 | 407 (80.4%) | read in part |
| same | 158 ([PARES 6713522](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/6713522)), passages | Mendoza, Genoa, 28 November 1582 | 49 | 37 (75.5%) | read in part |
| [`doria1582/`](doria1582/NOTES.md), PR #5644 | 190 and 191 ([PARES 3579006](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3579006), [3579013](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3579013)) | Juan Andrea Doria, Genoa, 29 October 1582 | 649 | 550 (84.7%) | read in part |
| All | | | 1,924 | 1,689 (87.8%) | |

- **No. 161** is a duplicate of no. 160, which has the same message in ordinary writing. A clear copy of the same message gives the word (#4889). By the published key and code words alone it is 539 of the 655 words that both letters have (82.2%). The 11 cipher words that only no. 161 has are holes.
  So this is no new text, but a test of the key: on a reserved paragraph the decode agrees with the clear copy at 0.904, best of 200 shuffled keys 0.375 (published key alone 0.750).
- **Nos. 171 and 172** are one message enciphered twice, with other signs. Each scores above 400 shuffled keys. The second half of the rule, the agreement of the two, was not met: 37 of 74 places (50%), 60% asked. It was not run again.
- **The two ways of counting.** In `genova1582_171_172` and `doria1582` only words that are certain for both AI readers count; a code word with a value published before is a hole. In `olivares1585` and `genova1582` such a word counts. Counted that way the new figures would be 460 of 506, 46 of 49 and 594 of 649, and the sum of the folder 7,000 of 8,085. No state would change.
- **Values for the key, with a clear text beside them** (`genova1416_161/key-additions.tsv`, `key-after-measure.tsv`): go *hermano*, hi *hombre*, 28= *cuenta*, 92= *Flandes*, bum *seguridad*, nem *turco*, Ji *importancia*, lim *tiempo*, cim *Señoria* and others; 30 = *gl*.
  The three pull requests agree wherever two of them give the same sign. 35 stands for *vr* in `deurian` and for *br* in *Ginebra* and *sabra*, where the key has y. Nothing is added to `key.tsv` yet. No. 153 (`genova1582/`) has about nine of these words and could then be counted again.
- Written in the review: `genova1416_161/decode.py`, `decryption_161.txt`, `decryption_160.txt`, `reading_160.md` and `translation_160.md`.
- No. 160 has no grade from the review of the pull request, because it is nine short passages and not a text. The grade B in the profile is from the write-up stage.
- Checked in the review: hashes, counts, `doria1582/decode.py`; the readings and translations read in full. Not checked: the images (PARES answered 403 to one plain request, and we stopped); the measures, whose word lists or scripts are not in the folders; the files of the two readers of `doria1582`, which are not there; DECODE, CODOIN, Devos (1950). No person has checked the readings.
- **A test, not a reading:** EST,LEG,1419,5 (Mendoza, 21 June 1587, catalogue 754; `dudout/mendoza1587_1419_5/`, PR #5665). None of six published keys passes the hashed rule. Cg.12 comes nearest (0.800 for 0.85) and gives plain Spanish in places, so it is probably the key. Not counted anywhere.

## Three more letters: Mendoza 1587, Olivares 1585 (Carlos Ortega, issues #5944 and #5948, 1 Jan 2027)

Read with the known key, by Carlos Ortega (coforfe) with Claude; texts CC BY 4.0. The copies were made in the PARES viewer by a reader who knew the cipher. We did not open the scans.

| Letter | PARES | Cipher words | | Folder |
|---|---|---:|---:|---|
| Pedro de Mendoza to Philip II, Genoa, 21 June 1587, EST,LEG,1419,5 | 3665845 | 521 of 540 | 96.5% | `mendoza1587/` |
| the same letter, duplicate, EST,LEG,1419,7 | 6706518 | 530 of 545 | 97.2% | `mendoza1587/` |
| Copy of a letter of the Count of Olivares to "Your Serenity", Rome, 10 May 1585, EST,LEG,1418,81 | 3582537 | 176 of 198 | 88.9% | `olivares1585/nos81_82/` |
| Olivares to Juan de Idiáquez, Rome, 17 May 1585, duplicate, EST,LEG,1418,82 | 3582744 | 77 of 87 | 88.5% | `olivares1585/nos81_82/` |

- **Mendoza, 1587.** News from London a year before the Armada, and a plot in Avignon. The duplicate was worded and enciphered on its own; it has Antibes for Avignon. In the sums the letter counts once, with no. 5. Brice Dudout had copied both and tested six keys on them (`dudout/mendoza1587_1419_5`, `_7`, PRs #5665 and #5677): a test, not a reading. The contributor started from those copies; the changes are in `corrections.tsv`.
- **New code words**: `pum` *ugonote* (the other copy spells it), 57 *así*, 64 *bien*. The last two are not counted.
- **Olivares, 1585.** 81 is probably the copy that 82 speaks of. "Your Serenity" is probably the Grand Duke of Tuscany, and "the Cardinal" his brother (the contributor's inference). Catalogue 753 had 82 as a duplicate of the other items; it is a letter of its own, of 17 May, and 81 is of 10 May.
- **Sign 9 alone.** `key.tsv` has p. In Mendoza's letter it is c: *dasterlinc*, *hamburc*, *puncto*, *factiones*. In nos. 81 and 82 the key gives *eleptión* and *respepto*, where c is right too. Both values are recorded; the words count, because the choice is between two values of the key's own letter rule.
- **Sign 6 alone** is g in *yndignados* (1419,5); the key has *en*. Seen once.
- Counts: `count.py` in each folder. These letters are not in `replay.py`. `mendoza1587/decode.py` writes the key output of nos. 5 and 7 (`decryption_5.txt`, `decryption_7.txt`): ten signs of each have no value, and the rest follows the reading, but for the places in brackets and sign 9 or 6 alone.

## Signs missing from the key: Brice Dudout's tests after the merge (29 Nov 2026)

Brice Dudout (with Claude), two comments on PR #1017 after the merge (29 Nov 2026,
https://github.com/dbourdeau/cyphersolver/issues/1017). [contributor's report, not checked here: his transcriptions,
manifests and scripts (`followup_dudout/`) are not in the repository. The N, bare N and ℓ rows were added to the key on
1 Dec 2026 (next section); the decryptions and readings of this target did not change.]

- **Cursive N = m (held-out test passed).** MSS 518 f. 3 item 6 read badly because of two signs `key.tsv` does not
  list. On a blind shape sheet (planche 2911, 3/3 hidden controls) Brice Dudout rejected every offered sign (11, Δ, 2,
  ∂, the e-hook ...) and named them himself: a cursive **N** (4/4 places), distinct from 11, Δ and 2, and a large **l
  with a tilde-like loop** (ℓ, 2/2). Found by template matching and checked by eye: MSS 518 item 6 has 8 N and 4 ℓ;
  items 1, 25, 27, 30 none; N is common in MSS 771 (item 9 about 36 on pp. 1-2, item 15 25), where his 28 Nov
  transcriptions wrote it `11e`/`11+`, which may be why some `11e` in this target's transcripts need a contextual "me".
  The N takes all five vowel marks (Ne, N., N+, N|, N@), so it is not a null, a fixed syllable or a code word. Proposed:
  N + vowel = m + vowel (a second m beside 22), bare N = me, ℓ = d (probable), `1+e` = ne (probable). Held-out test on
  MSS 771 item 15 (2 Sep 1583; transcribed 3 Nov, before the key existed, with N already kept apart), values,
  conversion script, lexicon and decoder frozen in a SHA-256 manifest, run once; criterion fixed before: of the words
  containing N, at least 60% read by sense with N's letter unchanged and at least 30 points more than with N = n.
  Result: **18 of 24 N-words (0.75) with N = m, 0 with N = n**; real values rank 1 of 201 shuffled assignments (seed
  2077): **passed** for N = m. ℓ = d reads 3 of 4, only through restorations: kept probable. Effect on his readings:
  MSS 518 item 6 65.0% → 75.2%, MSS 771 item 15 68.7% → 74.5% of words read by sense.
- **Small loop "o" = n: frozen test without power.** Held-out portion: all cipher passages of MSS 771 items 7, 13
  and 18 (448 tokens), chosen by rule (letters never transcribed or decoded) and hashed first; criterion: at least 8
  words with the sign, then at least 60% read with n and n in the top 10 of 201 values. Manifest RFC 3161-timestamped by
  FreeTSA (29 Nov 2026 08:26:34 UTC) before the single run. **The three letters contain the sign 0 times: not
  conclusive**, nothing changed (the portion was fixed before the sign was counted in it). Mechanical coverage of
  the three new letters with `key.tsv`: item 7 89.7%, item 13 90.2%, item 18 93.9% (not read word by word). Recount
  with N = m: MSS 518 item 6 75.2%, MSS 771 item 15 74.5%, item 9 73.4% (unchanged); none reaches 95%.
- **Second blind shape sheet (29 Nov 2026; 12 questions, 3 hidden controls, all right; options were image crops, no
  values; rule hashed first):** the loop is a sign of its own (3 of 4 item 15 loops matched to it, not to 6, the 0 of
  "10" or Δ; the fourth answered "an o+"); the "Δ." tokens of MSS 771 item 9 p. 2 L05 and L09 are the same loop, not
  the triangle Δ of MSS 518 item 6 (so "Δ + vowel" tokens in item 9 are probably this sign); the accented ℓ of item 15
  p. 1 L3-L4 is the large looped l of MSS 518 item 6 (ℓ = d stays probable); the "16°" of item 13 p. 2 L02 is the loop
  with a small circle above. The loop carries several marks (o+, o-, o°, o-^, o., oe), so "o" = n may hold for some
  forms only; each form is to be transcribed as its own token.
- The key's author (tttzqw, 29 Nov 2026, same thread) accepted the N, bare N and ℓ rows for `key.tsv`, to be added
  with Brice Dudout's follow-up files, and noted two `decrypt.py` points: write ℓ (Unicode), not `l~` (line 61 reserves
  `~` for numeral overbars), and generalize the line 68 exception so that `Ne`, `Ne^`, `Ne,` and `oe` are not taken
  for Latin nomenclator codes. (Applied 1 Dec 2026: see the next section.)

## Key addendum of 1 Dec 2026 (decision by Daniel Bourdeau, 1 Dec 2026)

- **What was added.** Brice Dudout's cursive N = m (held-out MSS 771 item 15, 18/24 N-words), bare N = me, and the large
  looped l, written `ℓ` (Unicode, not `l~`), = d graded probable, as `key_addendum_2026-12-01.tsv`. Bare `ℓ` has its own
  row (*merced*), as bare `15` = x has. `key.tsv` itself is unchanged, so the version Dudout froze for the item 25 test
  in #1023 (blob `8d83fa7d`) stays reproducible. **The key now in force is `key.tsv` plus `key_addendum_2026-12-01.tsv`**,
  which `decrypt.py` loads in that order. `validate.py` still reads `key.tsv` alone; its figures are unaffected, because
  no filed transcript has an N or ℓ token.
- **`decrypt.py`: tttzqw's two notes applied.** The addendum uses `ℓ`, so the `~` numeral guard is not hit. The letter-base
  exception to the Latin-nomenclator guard now covers every letter base in the key (`D`, `N`) followed by a vowel mark,
  so `Ne`, `Ne^`, `Ne,` decode as *me*, *mes*, *mer*; multi-letter codes (`xe`, `Si`, `Co`, `quol`) behave as before.
- **Regenerated and recounted.** `decryption_2077.txt` and `decryption_2518.txt` came out byte-identical (2,874/3,116 and
  288/323 tokens mapped), because the filed transcripts (MSS 771 items 6, 16, 19, 21, 26 p. 1, and MSS 518 f. 3 item 2)
  contain no N or ℓ token: where an N may have been written `11e` (the "contextual me" Dudout points to), the
  transcription was not changed here, since nobody has re-read those signs on the images. Recount with `word_audit.py`
  and `docs/_check_reading.py`: before 1,272/1,768 = 0.719 (#2077) and 128/196 = 0.653 (#2518); after the same; combined
  1,400/1,964 = 0.713. Class unchanged: read in part.
- The new rows matter for Dudout's follow-up transcriptions (MSS 518 item 6, MSS 771 items 9 and 15), which are not in the
  repository. Credit: Brice Dudout (key corrected); tttzqw (decrypt.py notes).

## Escalation

- [x] siblings: identified companion Cat. `#2518` (`BYU Vault MSS 518 f. 3 item 2`) as an exact same-system witness; compared 1570s-1590s Philip II ciphers in `cyphersolver_repo` and Cryptiana (`https://cryptiana.web.fc2.com/code/spanish3.htm`; `BYU Vault MSS 518` f. 4 item 24, pointer `54152`, noted for follow-up).
- [x] clear-pages: transcribed clear Spanish framing across the selected MSS 771 items and `#2518` (`diplomatic_2077_core.txt`, `diplomatic_2518.txt`), including Item 7's clear `Duque de Joyosa` (used for historical verification, not as a solver crib).
- [x] known-keys: checked `philip1574`, `mendoza1589`, `ibarra1593`, `sessa1593`, `sessa1597`, and Cryptiana `spanish3.htm` (DECODE `R9318` not tested).
- [x] print (31 Dec 2026, letters from Simancas): Hübner, *Sixte-Quint*, searched, none of the letters of 17 May 1585 in it; Vargas-Hidalgo (2002), Devos (1950) and CODOIN not seen.
- [x] print: checked Tomokiyo's `spanish3.htm` summary, Joan Davies (*Historical Journal*, `AGS Estado 1258 ff. 165-166`), Ricci's chronicle (15 July 1583), DECODE, and Lasry; no prior edition of the BYU letters found.
- [x] key-rebuild: recovered the factored syllabary (`key.tsv`, `92.23%` of `#2077` tokens / `88.54%` pre-revision transfer / `89.16%` revised joint on `#2518`) via assisted SA on the cipher stream alone (`f=e` seeded) and manual/4x-zoom refinement; validated with unboosted order-5 200-shuffle controls (`z_LM = +9.13/+53.42` on `#2077`, `+8.54/+17.05` pre-revision `#2518`, `+8.54/+17.36` revised `#2518`, `p = 0.0050`), Cyphersolver standard order-4 refitting test (`#2077` PASS `-2.074` vs `-2.385`; short `#2518` UNDERDETERMINED `-2.178` vs `-1.980`), and dual mutated-key negative controls (`'e'` and `'a'`, both FAIL exit `1`).
- [x] retry: applied pre-PR adversarial audit fixes (OpenAI Codex `gpt-6.2-astra`): separated pre-revision transfer from revised joint `#2518`, fixed `clm.norm` character dropping in `validate.py`, restored Item 21 p. 2 L26-27 to p. 3 L01, bracketed all unmarked repairs/absorbed open signs/Grade-3 singletons, fixed `word_audit.py` to match `v10_relabel.py` identically (`1,272/1,768 = 0.719` and `128/196 = 0.653`), corrected `V2_CORRECTIONS.md` rows #6 and #11, and packaged recovery/control scripts under `scripts/`.
- [x] key-rebuild (1 Dec 2026): Brice Dudout's N = m, bare N = me and ℓ = d (probable) added as `key_addendum_2026-12-01.tsv` with tttzqw's two `decrypt.py` fixes (decision by Daniel Bourdeau, 1 Dec 2026); decryptions regenerated (byte-identical) and recounted (unchanged, 0.719 / 0.653).
- [ ] key-rebuild: test the marked forms of the small loop sign on a portion where they occur; re-check on the images the `11e` tokens that need a contextual *me* (possible N).
- [ ] siblings (31 Dec 2026): open images 3 and 4 of EST,LEG,1416,153, and nos. 152 and 154 beside it; the letters of `targets/genova1418` are in the same key and stay in their folder.
- [ ] key-rebuild (31 Dec 2026): decide on 28 = *fl* and on *hombre*, *tiempo*, *Señoria* (`hi`, `lim`, `cim`), which fit in letters of two writers.
- [x] clear-pages (31 Dec 2026): no. 160 of leg. 1416 is a clear copy of no. 161; read beside it (`genova1416_161/`).
- [ ] key-rebuild (31 Dec 2026): make the addendum from nos. 160 and 161, then count no. 153 again.
- [ ] siblings (31 Dec 2026): 1416,183 and Doria's other letter of 29 October 1582; 1419,5 and its duplicate 1419,7, done on 1 January 2027 (`mendoza1587/`).
- [x] key-rebuild (30 Dec 2026, done 2 Jan 2027, issue #6073): the code words that are sure in the merged folders are in the readings of items 6, 16, 19, 21 and of #2518: 1,504 of 1,820 and 159 of 204. Values that only the alphabetical order suggests stay in brackets.
- [x] siblings (2 Jan 2027, issue #6082): items 7, 9 and 15 of MSS 771 (`items_7_9_15/`); every item of MSS 771 known to have cipher now has a reading (thirteen: the list of twelve under Documents leaves out item 15).
