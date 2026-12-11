AI work (Claude, for Malcolm McBratney), not checked by a person.

# PLAN J1 v1.0 (6 Dec 2026): Ogrodzki 1774, page 2 (s584), a fresh full pass

**One fresh, declared, full measurement of page B (ZbPop 84 scan 584, L02-L17).** Every group is re-read by blind readers, combined 2-of-N, decoded once with the frozen R4 key and decoder, judged once by a fresh blind strict judge, and scored once.

## Figure of record now
- **PR #1298** (near-miss pass, 5 Dec): page B = 334/352 = 94.89%. The read bar is ceil(0.95 × 352) = 335.
- **R4** (4 Dec): 218/352 = 61.93%.
- #1023: plan issuecomment-7438554683, declaration -7439124562, result -7439258854.

## Packet (label-blind)
- **Files:** `README.txt`, the same card used for #1298, verbatim. `TEMPLATE.txt`, the #1298 template cut to the page-B section (L01-L17) and its header notes on marks and hand. Image `02_ZbPop84_s584.jpg`, sha256 0d9b0c18… (PACKET_MANIFEST of #1298).
- **Crops:** PAGE_STRIP_01L-07R, full-resolution crops of the same image (7 overlapping bands, each split into overlapping left and right halves), so readers can zoom. They are image only. The TEMPLATE header names them.
- **Not in the packet:** the key, decodes, readings, judge files, catalogue text and expected words.

## Readers (each independent and label-blind; one fresh agent each)
1. **Fable**: model fable, effort max. Read and Write tools only, in its own folder.
2. **Opus**: model opus. Read and Write tools only, in its own folder.
3. **Gemini**, via Perplexity with web search off, run by the Mac main chat.
4. **GPT-6 Astra**, via Perplexity with web search off, run by the Mac main chat.

**Fallback:** if Gemini or Astra are not back within 4 hours of this declaration, an amendment dropping them is posted before scoring.

## Fixed chain (frozen hashes, LF bytes as in #1298)
- **Combiner:** `ogrodzki_convert.py` (#1298), 2-of-N with readers in the order fable, opus, gemini, astra. A token stands if at least 2 readers give the same figures and marks and no other value has as many. Otherwise it is a hole (∅).
- **Key:** `key_spa_v4.tsv`, sha256 4caa8a3e5a202349d6b117d49af65a92e93d1da0a2489b97216f2e996a42d79e.
- **Decoder:** `decode.py`, sha256 8afae7c59f9d802a8c47133f1d5405ffb96fea1aedf308ba66a33703ec1fd6f2, with `--dash cut`. One run.
- **Packet maker:** `make_packet_j1.py` = `make_packet_nm.py` (#1298) with paths changed, the page list cut to s584 and utf-8 set on file opens (diff frozen). Only page_B is judged.
- **Judge:** a fresh blind strict judge (model fable, effort max, Read and Write only) working to INSTRUCTIONS.txt sha256 38325726d9da6703f54339bf5b60bc697194f47b47c3f1dc46e19fb079883702, verbatim. Every ∅ is NOT (#1023 ruling 1).
- **Scorer:** `score_j1.py` = `score.py` (#1298) with the base path changed and the page loop cut to B (diff frozen). One run.

## Gate (stated now)
- **Read:** SENSE / groups shown ≥ 95%, which is SENSE ≥ ceil(0.95 × groups shown). If 352 groups are shown, that means **335/352 or better**.
- **65% line:** reported, and binding.
- **Figure of record:** this pass **becomes the figure of record for page B**, whatever the result, because it is a full fresh measurement. The #1298 figure (334/352) is reported beside it.
- **Never pooled.** Only page B is in this pass.

## Disclosures
- **Earlier passes:** this is a further pass after R4 (4 Dec), R5 (secondary) and the #1298 near-miss pass (5 Dec).
- **Possible exposure:** Fable on this account read page B in #1298. Fresh agents carry no memory of that, but the possibility is disclosed. The coordinating chat (Opus) has seen #1298's figures and its file structure, but not its reader outputs or decodes for page B in this session. It does not see any reader output before the combined freeze.
- **The checks were done with AI tools and no person checked each record by hand.**
