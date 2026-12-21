# Worklog — `acciaiuoli1513sep` (Catalogue `#11296`)

Prior PR #2791 work (19 Dec 2026, Brice Dudout / Claude Opus 5.5 & Fable 5.2) is documented in `NOTES.md`.

## 2026-12-21 — Visually verified glyph pass, reading, and reproducible control (`KubaFracek`, PR #10)

Models/tools: `Gemini Helium High` orchestrated by `Gemini Neon` with `KubaFracek`; Python 3 + Pillow (crop generation, outside repo), `decode.py`, `score_control.py`, `lang/lexicons/it.json.gz`.

1. **Duplicate / "one key, one entry" check**
   - Fetched `https://cyphersolver.com/solve/11296.html` and inspected `targets/acciaiuoli1513/` and `targets/acciaiuoli1513sep/` on `upstream/main`.
   - Confirmed `#11296` (BNCF Ginori Conti 29.79, cc. 1r–2v, Roberto Acciaiuoli to Niccolò Capponi, Amiens, 10 Sept 1513) is **already** at `targets/acciaiuoli1513sep/` (PR #2791) and uses `../acciaiuoli1513/key.tsv` (Gabbrielli no. 120) unchanged.
   - Queried GitHub API for open PRs mentioning `11296`, `acciaiuoli1513sep`, or `29.79`: zero open PRs (only closed/merged PRs #2791, #2759, #2789, #2752).
   - Decision: upgrade `targets/acciaiuoli1513sep/` in place rather than creating a duplicate folder.

2. **Image acquisition & max-resolution test**
   - Downloaded `1r.jpg` (`BNCF0003831110`, 825×1105), `1v.jpg` (`BNCF0003831111`, 825×1117), `2r.jpg` (`BNCF0003831112`, 823×1120), `2v.jpg` (`BNCF0003831113`, 836×1118) into temp storage outside the repo (no images committed).
   - Tested `reduce=1&height=3000`, `reduce=0&height=4000`, and `reduce=0.5&height=2234`: all returned identical 825×1117, 237,404-byte JPEG.

3. **Visual glyph verification & `key-hand.tsv` / `corrections.tsv`**
   - Built 2x–4x enhanced line strips and glyph super-zooms for `1v`, `2r`, and `2v`; inspected visually.
   - Identified five G120 / `key.tsv`-documented shapes missing or unmapped in `key-hand.tsv`: bare `g = a` (25/25 clean Italian contexts), bare `Ø = t`, bare `t# = tt`, bare `p# = pp` (`2rL30` *sappiamo*), word `Q^u = più` (`2rL20`, `2rL24`, `2vL09`).
   - Kept `T^5`, `M^1`, `D^3`, `[~°]`, `[&]`, `0^2`, `0^5`, `σ^2`, `σ^5`, `h^3`/`h^4`/`n^2`/`n^3`/`Γ^5`/`ϖ^4` unmapped.
   - Recorded 61 visually verified token corrections in `corrections.tsv` (programmatically validated line/index match) and dropped the non-cipher comment row `2vL20`:
     - `ϕ` → `Ø` (24), `5^4` → `S^4` (15), `5^5` → `S^5` (1), `g#` → `t#` (10), `[Cu]` → `Q^u` (3), `D^3` → `D^n` (2), `D^2` → `D^e` (1), `D^n` → `D^e` (1), `t` → `Γ` (2), `6#` → `g#` (1), `[p barré]` → `p#` (1).
   - Regenerated `literal.txt` deterministically via `decode.py` (70 lines, 2,594 symbol tokens excl. markers, 142 distinct tokens).

4. **Reproducible matched control (`score_control.py`)**
   - Wrote `score_control.py` using `lang/lexicons/it.json.gz` (18,464 words len ≥ 4, count ≥ 20), DP maximum non-overlapping character coverage, 200 shuffled keys per class (seed `20261221`).
   - PR #2791 baseline (70 lines, 4,255 letters): `S = 0.5420` (2,306/4,255).
   - Updated (70 lines, 4,320 letters): **`S = 0.5741` (2,480/4,320)** (**+3.21 pp**), vs. 200 shuffled keys: median `0.3217`, p95 `0.4014`, max `0.4315`, margin **+0.1425** (**200/200** beaten).
   - `2vL01–L05` subset (307 letters): `S = 0.5407` (166/307).

5. **Reading, translation, and honesty audit**
   - Drafted `reading.md` (prose paragraphs, clear framing italicized, MiC/BNCF credit line, every departure from `literal.txt` bracketed as `[?...]`, gaps as `[...]`) and mirroring `translation_en.md`.
   - Exact cipher-word breakdown of `reading.md`: 749 plain (75.7%) + 8 code (0.8%) = 757 (76.5%) unedited key output; 138 `[?proposed]` (13.9%) → 895 (90.4%); 95 `[...]` gaps (9.6%); 990 total cipher words.
   - Folded substring audit against `literal.txt`: 499/543 (91.9%) exact + 10 (1.8%) `ff`/`ss` key equivalence = 93.7%.
   - Corrected earlier draft misreadings: `[Cristianissimo]` → `[?Papa]` at `2rL01`, `2rL11–12`, `2rL24` (*Giulio*) and `1vL18`; kept `2rL26` `c`/`b` ambiguities bracketed rather than silently altered.

6. **Status decision & validators**
   - Conservatively kept `outcome.class: "not read"` (`state: "decoded, not read"`) and omitted `reading_review` (maintainers grade it), because `_check_reading.py` reports `clean_share: 0.25` (32/128 sentences) on `reading.md` due to honest `[?...]`/`[...]` bracketing at 825 px.
   - Ran `docs/_check_profile.py`, `docs/_check_reading.py`, and `docs/_reading_verdict.py` with `PYTHONUTF8=1` (exact outputs in PR description).

## 2026-12-21 — Second transcription, reading, blind check (Claude Opus 5.6 for Daniel Bourdeau)

1. Found PR #2994 open on this letter; worked on top of it instead of starting again.
2. BNCF viewer: images 1-18 fetched, 825 px confirmed as the largest; cc. 3r-9v clear, no key.
3. 4x line crops; all lines transcribed again into `aligned.txt`; G120 word signs and code numbers applied; π = m and barred bb found; two hands seen.
4. First count 984 of 1,048 words as key output, before false flags were removed.
5. Blind transcription by four agents. Caught errors of mine: *a cedere [el] suo* (now *del desiderio suo*), *[m]ai* (*noi*), a T for F, *fructuo[s]a* and several superscripts silently normalised. All corrected or marked.
6. Final count 994 of 1,043 (95.3%); control S = 0.751 against best 0.446.
7. Web search for a print of the letter: nothing found. DECODE had been searched in the vetting of 18 Dec 2026: not there.
8. Reading review by a separate agent (grade A) and key replay: *subito*, *posiamo*, *si giudica resti*, 6 = Inghilterra and four translation passages corrected; the null no longer counted as a word. Count now 995 of 1,042 (95.5%); control S = 0.752 against best 0.447.
