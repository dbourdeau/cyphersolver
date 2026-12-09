# Vetting, dbourdeau (2026-12-05)

Run by a project session on 5 Dec 2026 (Claude Opus 5.5 subagent, batch qumran_b), following `research/VET.md`.
The leads are fifteen passages from `research/sweep_2026-11-22_ranked_qumran_passages/`: nine in 4Q362 (Cryptic B)
and six in the 4Q249 group (Cryptic A). Each is a set of unread or uncertain signs inside a manuscript whose script
is already deciphered, so the question for each was whether the reading is on record, not whether a cipher survives.

## Verdicts

| lead | passage | verdict | why |
|---|---|---|---|
| 3875 | 4Q362 Oliveiro fr. 14 l. 3 | unvetted | Oliveiro's DSD edition blocked to scripts; needs Chrome |
| 3876 | 4Q362 Oliveiro fr. 7 l. 1 | unvetted | same blocker |
| 3877 | 4Q249k fr. 1 ll. 4-5 | partly_read | DJD 36 text in Qumran-Digital; damaged traces |
| 3878 | 4Q362 Oliveiro fr. 18 l. 2 | unvetted | same blocker as 3875 |
| 3879 | 4Q362 Oliveiro fr. 2 l. 5 | unvetted | same blocker |
| 3880 | 4Q362 Oliveiro fr. 6 l. 2 | unvetted | same blocker |
| 3881 | 4Q362 Oliveiro frs. 9-10 l. 3 | unvetted | same blocker |
| 3882 | 4Q362 Oliveiro fr. 8 l. 2 | unvetted | same blocker |
| 3883 | 4Q249m fr. 1 ll. 5, 8 | partly_read | DJD 36 text in Qumran-Digital; damaged traces |
| 3884 | 4Q249p fr. 1 ll. 2-3, 11 | partly_read | DJD 36 text in Qumran-Digital; damaged traces |
| 3885 | 4Q362 Oliveiro fr. 3 l. 4 | unvetted | same blocker as 3875 |
| 3886 | 4Q249n fr. 1 l. 3 | partly_read | DJD 36 text in Qumran-Digital; damaged traces |
| 3887 | 4Q249l fr. 1 l. 7 | partly_read | DJD 36 text in Qumran-Digital; damaged traces |
| 3888 | 4Q249s fr. 1 ll. 2-3 | partly_read | DJD 36 text in Qumran-Digital; damaged traces |
| 3889 | 4Q362 Oliveiro fr. 20 ll. 1-3 | unvetted | same blocker as 3875 |

Counts: partly_read 6, unvetted 9.

**4Q249 (Cryptic A).** The Qumran-Digital diplomatic transcriptions (version 2026-10-06), opened for each fragment,
give every identifiable sign in Hebrew letters. The passages these leads name are circles, which mark traces too
damaged to identify. The Cryptic A sign values have been known since Milik (1955) and are tabulated by Pfann in
DJD 36 (2000). The gaps come from damage to the papyrus, not from an unknown cipher, so each lead is closed
`partly_read`. DJD 36 itself is not online and was not opened. Its text reaches Qumran-Digital through Abegg's
transcription. The Leon Levy photographs were not seen (see Routes).

**4Q362 (Cryptic B).** Oliveiro's edition (DSD 33, 2026, CC-BY) is the decipherment these leads come from. The
Crossref abstract confirms a full decipherment, transcription and translation of 4Q362, but the article's text
could not be opened at the cited lines, so the leads stay `unvetted`. Once the page has been read in Chrome, the
expected verdict is `partly_read` (residual letter choices in a deciphered text).

## Routes

- Worked: Qumran-Digital (`lexicon.qumran-digital.org`, curl). The `decode_search.py` and `known.py` helpers.
  Cryptiana GL.htm and unsolved.htm (https, Shift_JIS). Crossref, OpenAlex and Semantic Scholar metadata for the
  Oliveiro DOI.
- Blocked to scripts:
  - `brill.com`, both the article page and downloadpdf (403).
  - `research.rug.nl/files/1536541346/dsd-article-p159_4.pdf`, the Groningen repository copy (Cloudflare "Just a
    moment"). WebFetch also got a 403.
  - `www.deadseascrolls.org.il`, which serves a JS-only shell and showed no IIIF identifiers. Two
    `iaa.iiifhosting.com` hashes for IAA 901-9 and 901-22 are known from `research/pam43697/README.md`. Others
    would need the SQE API (`api.qumranica.org` and `api.sqe.deadseascrolls.org.il` did not resolve from here).
  - `orion-bibliography.huji.ac.il`, a WAF error page to curl (read through search results and one WebFetch).
- GitHub: `gh` is not installed in this environment. Unauthenticated REST searches for open issues and PRs
  matching 4Q362, 4Q249, Qumran and Oliveiro found none. The searches on lead numbers hit the rate limit, so
  `gh` should rerun them.

## Left to do

- In Chrome, open Oliveiro DSD 33 (doi 10.1163/15685179-bja10074) at the 4Q362 transcription and section 5.1
  for the nine 4Q362 leads, look at the IAA 901 images, and close them.
- Optionally view the 4Q249 plates (IAA 589, 590, 598) at full size to confirm the traces. This would not change
  the verdicts.
