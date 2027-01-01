# Palm 1727 (written after 23 January 1726, probably in February): BL Add MS 32270, DECODE R7927 / R7930

Status: read in part

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue: "Palm (Germany) to Visconti / Staremberg, 2 ciphertexts" (DECODE R7927, R7930). Karl Joseph von Palm was
the Emperor Charles VI's resident in London; he was expelled in 1727. Staremberg is presumably Count Konrad Sigmund
Starhemberg, Imperial envoy (d. 1727). Session 21 Sept 2026.

## What the records actually are

| Record | Folios | Content |
|---|---|---|
| R7927 | ff. 16–17 | Docket "Palm & Staremberg / German". A **German letter fragment**, mostly in clear, with 17 ciphered passages (ff. 16v–17r; counted in `ct.txt`, 24 Dec 2026, earlier given as 14). Images P1 and P4 show only show-through. The Deciphering Branch glossed a few groups interlinearly, some in a second, darker hand. |
| R7928 | f. 18 | **Key fragment**, "Count Windischgrätz & Ct Staremberg": numbers 1–50 → letters, about 30 filled. It is **not** Palm's key: 40=r here, but the glosses on Palm give 40=ſ, and 23=u against 23=n. |
| R7929 | ff. 19–40 | Emperor → Staremberg, 42 pp., "Decrypted", no images on DECODE. |
| R7930 | f. 41 | Cover "Palm to Visconti 1727 … Visconti to Palm" plus a decipherer's **worksheet**: a 1–500 grid with tallies and partial values (Hollande 109, Italie 120, Traité 215, Addresse 21, syllables mo/pe/ca/pi… in the 300s–400s, several numbers marked zero). This is a French/Italian nomenclator, not the German system in R7927. **Visconti's letter itself is not imaged**, so R7930 has no ciphertext to read. |

## The R7927 cipher

(Session of 21 September 2026. The gloss values and the conclusion in this section and the next are replaced by the section of 24 December 2026 below.)

- Transcription: `ct.txt`. It keeps the clear context and has 162 letter tokens across 47 different values (2–79) and
  10 code values (124, 138, 170×5, 210×3, 230×6, 380, 423, 432, 474, 799).
- The contemporary glosses (in Kurrent script) give 33=e, 23=n, 10=d, 15=t, 40=ſ, 230=der, probably 9=u/ü and 4=z; 8 looks like "ch".
- Clear context: the letter is about how England views the coming war (of 1727, over Gibraltar and the Hanover alliance). One passage
  runs "… und 380 d ſ ? e t z e n zu bringen", with some verb in *-setzen*/*-etzen*.
- Solver runs: `anneal.py` and `anneal2.py` (de-modern 5-gram model; codes drawn from a syllable/word list, gloss values fixed).
  Nothing converged. Scores stayed around −1950 and the output was word salad. The text is too short for a homophonic system
  with about two homophones per letter.

## Control: why this is a skip

A longer run (12 restarts × 250k moves, `anneal3.py`) gave scattered scores from −1985 to −2022, and no two runs agreed.
`control.py` builds a synthetic German homophonic text with the same shape: 162 letter tokens over the same 47 values,
the same code groups and the same clear context. It fixes the TRUE values of the six commonest symbols.
The same solver then recovers only 81/162 and 71/162 tokens (seeds 1 and 2), which is unreadable. The real letter has
fewer certain glosses, so a ciphertext-only reading is not achievable with this much text. The target is skipped until a
key or clear copy is found.

## Prior art

Searched the web for a printed decipherment of Palm's 1727 intercepts and found none. As a Deciphering Branch intercept it was
probably read at the time, but the clear copy is not on DECODE. The printed material on Palm's expulsion (his memorial of March 1727)
does not include these letters.

## What would move it

- A clear copy of the letter, or Palm's Imperial key: Vienna HHStA, England Berichte 1727, or a Willes decipher in
  BL Add MS 32xxx or SP 107.
- The rest of Add MS 32270 on DECODE: R7929 is marked "Decrypted" but has no images.

## BL imaging order (26 Oct 2026)

- Ordered from BL Digitisation Services (online order form, submitted 26 Oct 2026): Add MS 32270 ff. 16r-18v and
  f. 41r-v, 8 pages, photography, colour, 300 dpi or higher, digital transfer. Download within 14 days of the
  delivery link.
- ff. 16-17 are the letter (R7927), f. 18 the Windischgrätz key fragment (R7928) and f. 41 the worksheet (R7930).
  When they arrive, re-transcribe the ff. 16v-17r digits and the glosses from the new images.
- The order does not ask the BL to look for a clear copy elsewhere in the volume (the R7929 pages ff. 19-40).


## Word-level solver test (4 Oct 2026, contributed by Feyseel Nur, PR #21)

A word-level annealer on a 30M-character German corpus of 1724-1767 (Deutsches Textarchiv) recovers synthetic German
homophonic texts of the same size (164-177 tokens, ~44 numbers, 6 commonest values given) at 99-100%, 99.4% with 9
syllable code groups mixed in, and 90% with 5% of the numbers corrupted. So 162 tokens is not too short for a word-level
model. On R7927 about 70 runs over 14 settings (gloss values; Latin readings 23=u, 33=n, 40=r, matching R7928; nulls,
syllable or word values for small numbers; code groups as letters) give no German and score like shuffled ciphertext
(real −901 to −961, shuffled −916 to −1006), while IoC (0.024) and 13 repeated pairs look like a real cipher. The block
is the input: the glosses or more than ~5% transcription error (internal contradictions: "d n" twice and "?dt" in P17
if 10=d; 8=ch cannot follow the clear "über" in P6). The clear text matches Palm's reports of Dec 1726 in Coxe, *Walpole*
II 504-510 ("my last P.S." on the King, the ministry and the nation). Next: re-transcribe ff. 16v-17r digits and every gloss from the DECODE images; the full R7928 table.

## Ciphertext-only key recovery (24 Dec 2026, Viktor Kvant, Tydwerk v6)

Preserving the surrounding clear German words in `ct.txt` as fixed 5-gram boundary anchors—without pinning any of the contemporary glosses—broke R7927 ciphertext-only in 0.6 s using Parallel Tempering (`homofon_pt` on a 17th/18th-century German 5-gram model `de17`: `bpt = 2.426`, permutation `z = +17.7`). Inspecting the recovered numerical key immediately exposed an exact mathematical structure:

1. **Parity-interleaved 24-letter boustrophedon (`1–48`, `i=j`, no `y`):**
   - **Row 1 (`1–24`):** even numbers ascending `2, 4, ..., 24 = a..m`; odd numbers descending `23, 21, ..., 1 = n..z`.
   - **Row 2 (`25–48`):** odd numbers ascending `25, 27, ..., 47 = a..m`; even numbers descending `48, 46, ..., 26 = n..z`.
   - Every attested code in `1–48` obeys this rule with zero contradictions.
2. **Extra letter homophones (`8` codes):** `49=a` (5x), `50=l` (2x: `todtfall`, `platten`), `124=a` (2x: `passage`, `platten`), `138=i` (1x: `graeffin`), `170=e` (5x), `210=u` (3x), `230=e` (6x), `380=v` (2x: `verderben`, `gouvernement`).
3. **Null band (`51–79`, 12 distinct values, 16 occurrences):** `51, 53, 55, 58, 59, 60, 62, 65, 67, 73, 77, 79` are pure nulls, heavily concentrated around the most sensitive phrase (`den [65 58 73 59] praet [67 58] end [59] ent [60] en das [62] gouvernement [51]`).
4. **Why earlier solvers failed (corrected prior glosses):** Pinning the contemporary glosses listed above poisoned earlier annealing runs (confirming Feyseel Nur's PR #21 diagnosis that the block lay in the glosses/input). Six glosses in the earlier notes were wrong or shifted by one group:
   - `10 = e` (not `d`; `8 = d`)
   - `15 = r` (not `t`; `11 = t`)
   - `40 = r` (not long `s`; `38 = s` — note that `40 = r` now *matches* the `R7928` Windischgrätz–Starhemberg key fragment!)
   - `4 = b` (not `z`; `26 = z`; `380 10 40 8 33 15 4 33 23` reads `verderben`, not `...etzen`)
   - `8 = d` (not `ch`; `8 2 13 24 10 33 15` reads `das meer` after clear `ueber`)
   - `230 = e` (not `der`; the interlinear gloss `der` probably sat over the 3-token sequence `8 230 40 = d e r` in `niderlanden`).
5. **Historical verification and dating correction (after 23 January 1726, probably February):** The decoded text refers to `[474]` (King George I) being *"sehr unruhig und pensif"* after *"seine gefaehrliche passage ueber das meer"* (George I's famous winter-storm landing at Rye on 3 January 1726 Old Style, *Dictionary of National Biography*) and the *"todtfall der graeffin von platten"* at `[432]` (Countess Sophie Caroline von Platen-Hallermund died in Hanover on 23 January 1726, person database of the Leibniz edition; some genealogies give 23 April). It then reports London rumours that, in case of a war (`ruptur`), Vienna might entrust *"den praetendenten das gouvernement deren niderlanden"* (James Francis Edward Stuart as governor of the Austrian Netherlands) to bring `[423]` into *"aeusserste zerrittung und verderben"*. This puts R7927 after 23 January 1726, probably in February 1726, and not in 1727. The letter itself has no date.
6. **Control (PR review, 24 Dec 2026):** the decode with this key scores −2.05 per letter under the `de-1740s` model (order 4). With the same table and the alphabet shuffled, 2,000 times, the mean is −6.72 and the best −4.67. The rule covers 33 different numbers and 139 of the 185 tokens. The solver itself (Tydwerk v6) is not in the folder.
7. **Statistical test (24 Dec 2026, `docs/_validate.py`, `validation.tsv`):** pass. The reading scores −2.054 per letter; 200 random keys of the same structure: mean −5.315, best −4.499; keys fitted to the shuffled numbers: best −2.749.
8. **Partial look at the leaf (24 Dec 2026, an AI agent, on the published crop `docs/palm1727_lead.jpg`, the top of f. 16v):** the 43 cipher numbers of the first three cipher lines (from `53. 474.` to `39.`) agree with `ct.txt`. Three clear words were misread and are corrected in `ct.txt`, `decryption.txt` and `reading.md`: `seith` (was `sich`), `hier` (was `seiner`), `kommt` (was `koennt`). So the sentence runs "[474] selbst ist seith se[799]nr ankunft hier zu land sehr unruhig und pensif", since [799]'s arrival in this country; the sense expects `i` or `ei` for 799, which stays open. The other 142 numbers were not compared, and no person has checked any.

Token counts (`verify_replay.py`): **181 of 185 cipher tokens decoded (`97.8%`)** — 165 letter tokens + 16 nulls — leaving 4 single-occurrence underlined codes open (`474`, `799`, `432`, `423`). Cipher-word share: **22 of 26 cipher words read as sure (`84.6%`)**, 4 open-code holes.

## Transcription doubts

Note: `ct.txt` was transcribed by an earlier LLM session from DECODE images (`IMG_R7927_I35710_P1-P4`); no new image check was performed in the pass of 24 Dec 2026 by the contributor; the first three cipher lines were compared on the published crop afterwards (item 8 above). BL high-res photography was ordered 26 Oct 2026.

- `799` (line 4, `38 33 799 48 40 49 23 20 210 48 35 36`) - read: open (`se[799]nr ankunft`); checked: image, decode, transcription; the number is written 799 and underlined on the crop, inside `seith se[799]nr ankunft hier` (seit seiner Ankunft hier); one occurrence, so the value is not fixed.
- `ms kaui` (line 10, clear text `bey denen ms kaui geringes nachdencken`) - read: clear text left as transcribed; checked: transcription; probable Kurrent misreading of `ministern kein` or `uns kein` in the clear passage.

## Remaining gaps

- `474` (line 4, 1 occurrence, underlined) — blocker: open-codes; single-occurrence nomenclator code before `selbst ist ...` (historically King George I, unverified without a second occurrence or key sheet).
- `799` (line 4, 1 occurrence, underlined) — blocker: open-codes; single-occurrence underlined code inside `se[799]nr ankunft` (needs image check or key sheet).
- `432` (line 8, 1 occurrence, underlined) — blocker: open-codes; single-occurrence nomenclator code in `die zu [432] erfolgen todtfall der graeffin von platten` (historically Hanover, where Countess Platen died 23 Jan 1726, unverified without a key sheet).
- `423` (line 11, 1 occurrence, underlined) — blocker: open-codes; single-occurrence nomenclator code in `man um [423] in die aeusserste zerrittung und verderben zu bringen` (contextually England / King George I, unverified without a key sheet).

## Escalation

- [x] siblings (checked `R7928` Windischgrätz–Starhemberg fragment: shares `40=r`, differs on `23=u` vs `23=n`; checked `R7930` French/Italian worksheet: different system)
- [x] clear-pages (interspersed clear German passages in `ct.txt` used as 5-gram boundary context; no clear copy of the enciphered words on DECODE)
- [x] known-keys: R7928 (Windischgrätz and Starhemberg) tested and does not fit; R7930's worksheet is another system; no other key for this letter known on DECODE
- [x] print: web searches of 21 Sept and 3 Nov 2026 (BHO, Cryptiana, the literature on the Deciphering Branch): no printed decipherment of this letter
- [x] key-rebuild: the rule gives every number from 1 to 48; the four open codes occur once each and no context fixes them
- [x] retry: the whole letter was decoded again with the finished key (`verify_replay.py`), 181 of 185 numbers
- [x] key-structure (24-letter parity-interleaved boustrophedon `1–48` + extra homophones + `51–79` null band completely recovered)
- [ ] images (waiting on the 26 Oct 2026 BL 300 dpi imaging order for ff. 16v–17r to verify `799` and Kurrent clear passages)
- [ ] archives (Vienna HHStA England Berichte 1726 or BL Add MS 32270 `R7929` ff. 19–40 not yet inspected for the 4 single-occurrence nomenclator codes)


