# FREEZE v1.0: independent recount, Gerlach MS.309 against Aureum vellus 1598 "Modus procedendi"

Frozen 11 Dec 2026 14:42 AEST, before any count was run. Written by an independent recount agent (Claude). av_ngram.log and scripts/av_ngram.py were NOT opened or run; check_v1_0/scripts/ngram.py was NOT opened either. Only the method notes in CHECK_v1_0.md and the addendum were read. AI tools only; no person checked each record by hand.

## Inputs (fixed)

- Gerlach: check_v1_0/gerlach_reading_pages.json (reading text, slips corrected; 114 page keys).
- Aureum vellus (Rorschach 1598), archive.org aureumvellusoder01tris, prior2_v1_0/raw/aureumvellusoder01tris.txt, sha256 64e9f84c0ac7a1a86d14e0a88a2fb1dd3d7c65165e15453cf758597ade0825a9.
- Target text: file lines 14995 ("Modus procedendi in præparatione lapidis") to 15823 inclusive (the line before "Dialogus Philoſophiæ." at 15824). 1-based line numbers.

## Gerlach sections (page keys)

- A: p.20 to p.29
- B: p.30 to p.38 (extra, for comparison with the addendum)
- C: p.40 to p.68 (keys present: p.40-p.57, p.68)
- D: p.69 to p.98
- E (as the brief defines it): p.99, p.100, p.100a, p.102 to p.106 (the multiplicatio)
- F: p.107 to p.178 (the addendum's "E"; internal control)

## Normalisation rule (both texts, applied in this order)

Gerlach pre-clean, per line:
1. Cut the line at the first run of 3 or more spaces (what follows is an editor's note: "clear, margin ...", "[illustration ...]").
2. Delete every [...] group and its content, with no space put in its place (so "ein[?]em" becomes "einem", "drein[1]" becomes "drein").
3. Delete the token "clear:" and a line that is wholly in round brackets (e.g. "(joined to 46.05)").
4. Lines are joined with a space (the reading has no hyphen breaks).

Aureum vellus pre-clean:
1. Take the lines as above; a line whose stripped text ends in "⸗", "-", "¬" or "=" is joined to the next with no space (hyphen dropped); other lines are joined with a space.

Both texts, then:
1. Unicode NFD. A combining tilde (U+0303) or macron (U+0304) over a letter becomes "n" after that letter ("ẽ" -> "en"). Every other combining mark is dropped (umlaut, superscript e "uͤ", acute, etc.).
2. Letter replacements: ſ->s, ß->ss, ꝛ->r, æ->ae, œ->oe, & -> "et" as its own word.
3. Lower case.
4. Any character not a-z becomes a space; split on spaces to get words. Digits and punctuation vanish.
5. Spelling levelling, per word, in this order: j->i; y->i; v->u; w stays; "ph"->"f"; "th"->"t"; "dt"->"t"; "tz"->"z"; "ck"->"k"; "c"->"k"; then delete every "h" that is not the first letter of the word; then collapse any doubled letter to one ("ss"->"s", "ll"->"l").
6. Words that are empty after this are dropped.

## Measure

- A 4-word run = 4 consecutive normalised words. Gerlach runs are built page by page (no run crosses a page break). Aureum vellus runs are built over the whole slice.
- Count = number of Gerlach 4-word run positions in the section whose run occurs anywhere in the comparison slice (exact match after normalising). Also reported: distinct shared run types.
- Rate = count / (normalised Gerlach words in the section) x 1,000.
- No stop list; no fuzzy matching.

## Controls (fixed rule)

- L = number of normalised words in the "Modus procedendi" target slice.
- Whole-book word stream from the same file, same normalisation. Exclusion zone = target slice plus 500 words either side.
- Control slices: consecutive non-overlapping windows of length L starting at word 5,000 (skips title, contents and preface), stepping by L; a window that touches the exclusion zone is skipped; a part window at the end is dropped. Every qualifying window is used (expected well over 6).
- Pass mark set now: the target is "above control" for a section if its count exceeds the highest control count for that section. Report max, mean and the target's rank.

## Comparison with the addendum

After the run, compare with PRIOR_ART_ADDENDUM_v1_0.md Finding A table (A 9 / 8.9; B 5 / 6.7; C 5 / 3.0; D 87 / 26.6; E[pp.107-178] 0 / 0.0; controls 0-2). The addendum gives no figure for pp.99-106 against Aureum vellus; it says only that AV does not carry the Arcanum. Agreement = same picture (which sections stand above control) and rates within about 20% where counts are over 20.

Script: verify_av.py (this folder), run with python3 -I. Output: verify_av.log, verify_av.json.
