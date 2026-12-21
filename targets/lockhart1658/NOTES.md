# lockhart1658: [Ambassador Lockhart] to Thurloe, Paris, 31 March / 10 April 1658 (catalogue 10725)

Status: read. 3 cipher words (6 number groups, 5 distinct), all read with nothing supplied (short-text floor: 0 holes in 3 words).

## What it is

An extract printed in the Calendar of State Papers, Domestic 1657-8, p. 352 (Vol. CLXXX), from a dispatch the editor attributes to Ambassador William Lockhart in Paris. Mary Anne Everett Green printed the passages already deciphered in italics and left six figures, five of them distinct, "undecyphered": 486 (twice) and the run 23, 150, 222, 264.

It reports a Royalist intrigue in Madrid: Charles II's agent there was to send a bill for 3,000 crowns "on a merchant in [London]"; the man who managed the business was "one [Barrier], who was formerly with the Protector from Charles Stuart"; finding his correspondent in [London] would tell more.

## The system and the key

Lockhart wrote to Thurloe in a numerical code with numbers for single letters, for syllables and for names and places. Birch's Thurloe State Papers print many of Lockhart's dispatches with the decipherment written over the numbers. Each value used here is printed there over the same number in Lockhart's own letters:

- 486 = London: "it cannot be sent 212 486", with "to London" over 212 486 (Paris, March 1656/7; Birch VI, pp. 106-107).
- 23 = ba: "359 23 283 108" under "de ba t ed" (debated) (Aug 1656; Birch V, pp. 266-267).
- 150 = r and 264 = er: "263 150 359 171 264 61 182 264" under "cordelier frier" (Paris, 20 June 1656; Birch V, pp. 108-109).
- 222 = ri: "305 222 140" under "pi ri ts" (spirits) (Chaulny, July 1656; Birch V, pp. 200-203) and "303 222 220" under "ma ri ner" (mariner) (Paris, 8 Nov 1656; Birch V, pp. 531-532).

The decryption is the key's output unchanged: london, ba-r-ri-er, london. The same writer, the same correspondent and dates under two years apart; the editor's attribution to Lockhart is consistent with the five values.

No statistical control: five groups, each read from a contemporary decipherment of the same code, not from a recovered key.

## Who Barrier was (not part of the reading)

Probably Monsieur de Barrière, the Prince of Condé's agent: Birch prints his letters from Brussels (March 1657), and in August 1657 he was reported on his way to Spain ("I believe that monsr. de Barriere is in Spain by this time", Birch VI). He is reported as Condé's agent in London in 1653-54 (Birch I, as cited by the Gemini agent; not checked here). The calendar's deciphered phrase "formerly with the Protector from Charles Stuart" does not fit Condé exactly; it may be the decipherer's or the editor's wording. Held as probable.

## Transcription doubts

- none: the six figures (five distinct) are clear on the page image of p. 352 (Internet Archive leaf n411), and Green's text agrees with the OCR; the manuscript SP 18/180 was not seen.

## Remaining gaps

- The manuscript (SP 18/180) - blocker: needs-physical-access; Green's print is the witness; the original might show interlinear work or a different figure.
- The identity of Barrier - blocker: no-key-material; the name is read, the person is probable only.

## Escalation

- [x] siblings: Lockhart's dispatches in Birch V-VI supply every value.
- [x] clear-pages: the calendar's deciphered italics frame the figures and agree.
- [x] known-keys: the values are printed decipherments, not a reconstructed table.
- [x] print: CSPD 1657-8 p. 352; Birch V-VI; the parallel Clarendon calendar copy not opened.
- [x] key-rebuild: not needed.
- [x] retry: not needed; no hole.

## Checks

- `python3 targets/lockhart1658/decode.py`; `python3 docs/_replay.py lockhart1658 --check`

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the values in Birch and proposed the reading. Anthropic Claude Opus 5.5 checked the calendar page image and every value in the Birch text, dated the source letters and wrote this folder.
