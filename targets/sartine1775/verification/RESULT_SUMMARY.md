# Held-out test result (run once, 9 Dec 2026, after the freeze stamped by DigiCert RFC 3161 at 09:48:23 GMT)

FreeTSA returned HTTP 500 twice, so the manifest hash was stamped by timestamp.digicert.com (freeze/MANIFEST_digicert.tsr).

| Test | Tokens | Key coverage | S | Null max (1,000 shuffled keys) | Null 99% | Pass mark | Result |
|---|---|---|---|---|---|---|---|
| T1 24 Oct 1774 (primary) | 226 | 0.735 | 0.657 | 0.299 | 0.276 | S >= 0.70 and > null max | MISS (below 0.70) |
| T2 14 Aug 1775 para 8 (secondary, caveat: seen in a trial run) | 77 | 0.792 | 0.677 | 0.396 | 0.346 | same | MISS (below 0.70) |

Both tests fall short of the 0.70 bar written in PREREG_heldout.md, so the pre-registered test is a miss.
Both beat every one of the 1,000 shuffled-value controls by a wide margin (S about 2.2 and 1.7 times the best control).
The shortfall comes mainly from coverage: a quarter of the 1774 groups never occur in the training paragraphs, and
each unknown group costs its letters. The decodes read as the period decipherment where the key covers the text
(decode lines in RESULT_T1.txt and RESULT_T2.txt).
