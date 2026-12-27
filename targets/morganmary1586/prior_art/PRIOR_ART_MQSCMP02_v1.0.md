# PRIOR ART MQS-CMP-02 v1.0 25Dec2026: Morgan to Mary, 21 Mar 1586 (TNA SP 53/17 nos.32-33; DECODE R3884-R3886)
Test: only a published, human, line-by-line comparison of this cipher against its decipherment counts as NOT FIRST. Our own Zenodo deposits never count.
AI-checked; no person has checked this by hand.

| # | Source | How checked | Positive control | Result |
|---|---|---|---|---|
| 1 | Boyd, CSP Scotland VIII no.305 (pp. c.255-270) | local pdftotext b08.txt, lines 28035 ff. | entry found | Calendar abstract, modernised from the decipherment. Notes: "Cipher. Decipher of the same ... In the hand of Mr. Phelippes ... In cipher, deciphered by Phelippes." No comparison. It follows the fair copy (no.33): "the said ambassador". It leaves out the sentence "And further offred ... in that point" (calendar abridgement). [sourced] |
| 2 | Tomokiyo, cryptiana mary.htm (local copy 22 Dec 2026) | grep | Morgan entries found | "SP53/17 no.32 ... Interlined decipherment (deciphering worksheet?). The key is SP53/22 f.43 ... deciphered in no.33." Key named only; no comparison. [sourced] |
| 3 | Murdin (1759) | local OCR m.txt, "Nicholas Bacon", "Harry Howard" | Bacon 1573 entry found | Not printed. [searched] |
| 4 | Zenodo API (Chrome, same-origin fetch, explicit AND) | 6 queries: Mary Queen of Scots AND cipher; Morgan AND Mary Queen of Scots AND cipher; Phelippes AND decipherment; "SP 53/17"; Morgan AND 1586 AND cipher; "Nicholas Bacon" AND Morgan AND cipher | first query returns 3 hits | Only our own deposits (McBratney x2) and an unrelated lecture series. Nothing on this letter. [searched 25 Dec 2026 ~03:50Z] |
| 5 | GitHub REST: repositories and is:issue | Mary Queen Scots cipher; Morgan cipher Mary; Morgan 1586 cipher; SP 53 Morgan | "cipher language:python" = 30,420 repos | No repo; issues: none on this letter (Cyphersolver #553 Moray, #1656 TAMIS unrelated). [searched] |
| 6 | Cyphersolver clone ea8775f (3 Dec 2026) | grep targets/*/NOTES.md | sp53 target found | No target for SP 53/17 no.32; sp53 target is SP 53/16/78-79 only. Clone is 22 days old: NOT re-checked live. |
| 7 | Lasry, Biermann, Tomokiyo 2023 | from MQS_SWEEP_01 inventory | - | Castelnau letters only. [sourced, not re-read] |
| 8 | Pollen, Mary Queen of Scots and the Babington Plot (1922); Hicks; Alford; Bossy | NOT CHECKED: no copy reachable here | - | Open. Pollen prints Morgan material of 1586; must be read before filing. |

Verdict: no published human line-by-line comparison found. NOT a clean verdict: item 8 open, Cyphersolver not checked live, no non-Anthropic check yet.
