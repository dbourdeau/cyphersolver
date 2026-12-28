# Qatar Digital Library: the "Cipher" language facet and Arabic terms (28 Dec 2026)

Run for William L. L. Williams V (willwilliams111) by Claude (Anthropic, Claude Opus 5.5) in Claude in Chrome.
It closes the COVERAGE.md item "QDL: no Arabic or Persian terms" (`research/qdl`). **0 leads.**

## Routes

| Route | Result |
|---|---|
| curl to qdl.qa | 403, as in `research/qdl`; not used |
| Chrome, same-origin `fetch` from a qdl.qa tab, 2 s apart | worked for every request (about 25) |

## 1. QDL's "source language: Cipher"

QDL's catalogue gives some items the source language **Cipher** (Arabic interface: شفرة). The facet, with no keyword,
returns **1 record**: IOR/R/15/1/134 f. 32 (Bushire, 17 Jun 1852), "Letter written in cypher ... unreadable". It is
already in `research/qdl` and later sweeps: Armenian cursive, not a cipher. So the facet holds nothing new.

## 2. Arabic-interface terms

QDL's descriptions are English with Arabic translations; the Arabic interface searches the translations. Page text
("المحتوى", content) gave **0** for every term: there is no Arabic page OCR to search.

| Term | Records (description) | Source language Arabic | Source language Persian |
|---|---|---|---|
| شفرة | 25 | 2 (IOR/R/15/2/1060, /687) | 0 |
| رمز | 22 | 4 (Add MS 7492 ff. 49v-52r; IOR/R/15/5/97; IOR/R/15/1/327; Or 8350) | 0 |
| بالرمز | 22 | (same as رمز: the search stems) | |
| الرمز | 22 | (same) | |
| مرموز | 3 | 2 (Add MS 16659, and its ff. 436v-437v) | 2 (the same) |
| شيفرة | 21 | 3 (IOR/R/15/2/179, R/15/1/581, R/15/2/1001) | 0 |
| مشفر | 28 | 0 | 0 |
| تلگراف رمز | 0 | | |

Read and set aside:
- **Add MS 16659 ff. 436v-437v**: Avicenna's *al-Risāla al-marmūza*, "the symbolic epistle". *Marmūz* here means
  allegorical, not enciphered.
- Add MS 7492: a calendar computation; Or 8350: al-Bākuwī's geography (رمز as a sign or abbreviation).
- The IOR/R/15 files are English administrative files (quarantine, propaganda, code-book custody, the Kuwait
  "government telegraph code"); IOR/R/15/2/179 is the code-book custody file already noted in `research/qdl`.

## Duplicates

known.py "R/15/1/134": already in `research/qdl` and five later notes. "Add MS 16659": no entry.

## What is left

Nothing on QDL by these routes. Arabic or Persian ciphertext would only show on the page images of letters whose
description does not mention cipher (the `research/qdl` note), which no term search reaches.

Requests: qdl.qa about 25 (page loads and same-origin fetches).
