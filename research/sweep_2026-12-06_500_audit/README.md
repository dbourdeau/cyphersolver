# Audit of the additional 500 cipher cases

The baseline is `08a4e1c83113a057b47373f59e6181df3a6d88ae`, with 2,399 entries. The audit corrected the earlier 201-entry checkpoint. Four further cases were admitted, and 19 earlier promotions were withdrawn or returned to leads. The resulting net is **186 additions**, 2,585 catalogue entries. The goal remains active with 314 promotions remaining.

Four entries failed admission: one duplicate, one published reading and two unsupported cipher identifications. Fifteen entries remain pending because of possible clear counterparts, ambiguous cipher drafts or insufficient item-level source evidence. A hold does not assert that a cipher has been solved or is not a cipher.

| ID | Audit result |
| --- | --- |
| 4252 | Primary-source recheck: the 13 March 1570 Vitelli item at MdP 650 cc. 181–182 bears note 22, which says only “Con annotazione.” The cited partial-cipher phrase belongs to another item. Ciphertext is unconfirmed until the original or an independently exact description is seen. |
| 4254 | Primary-source recheck: the 7 July 1572 Valenti item at MdP 651 cc. 73,75 bears note 8, which says only “In allegato c. 74.” Note 9 links the enclosure back to cc. 73,75. Neither note establishes cipher. Ciphertext is unconfirmed. |
| 4318 | The inventory identifies an outgoing draft of a cipher telegram. It is not yet established that the surviving draft contains cipher signs rather than the clear text prepared for encoding. Obtain the draft and Corfu enclosure before readmission. |
| 4321 | The same file contains four cipher telegrams and four minutes from 5–7 August 1862. These may be paired ciphertext and plaintext drafts. Compare the original pages before treating the cipher text as unread. |
| 4324 | The inventory designates this outgoing cipher telegram as a minuta. Actual cipher signs versus a plaintext outgoing draft remain unverified. Obtain the original before readmission. |
| 4342 | Held after exact source audit: the potential plaintext counterpart, Quirno inventory 846, is from the same sender and date (16 March 1893), not 14 March as previously reported. Both respond to the 13 March wire. Cipher existence is explicit, but overlap with that clear witness cannot be excluded without textual comparison. |
| 4348 | Quirno inventory 1254, f. 152, shares sender, recipient and date (30 November 1895) with adjacent 1255, whose cipher at ff. 153–156 has clear text at ff. 120–122. Exact message identity or distinction needs manuscript comparison. |
| 4358 | Quirno inventory 1283, ff. 146–147, shares the 9 January 1896 route and date with clear inventory 1285 at f. 164. Inventory 1284 is demonstrably a different Guerrero message, but the generic 1283 subject does not exclude an overlap with 1285. Hold pending payload comparison. |
| 4380 | The France inventory note discusses Rondinelli's correspondence across several years, including notices from 1587 onward, despite placement in the b.91 row. It does not locate an exact cipher witness in b.91 or date it to 1585–1586. Hold the broader b.91–95 lead pending exact cipher enclosure identification. |
| 4397 | Santa Cruz D.77, 16 July 1632, has the same sender, recipient and date as D.68/69 (cipher and decipherment) and D.70/71 (partly paired). Exact copies must be compared before readmission; an actual duplicate is not yet established. |
| 4404 | Exact item-level primary cipher clause and date were not independently retrieved. PARES confirms the parent shelfmark and date range only. The project item list is a lead, not the quoted original archive description required for archive-access admission. Hold pending the exact official entry or original manuscript. |
| 4405 | Exact item-level primary cipher clause and date were not independently retrieved. PARES confirms the parent shelfmark and date range only. The project item list is a lead, not the quoted original archive description required for archive-access admission. Hold pending the exact official entry or original manuscript. |
| 4406 | Exact item-level primary cipher clause and date were not independently retrieved. PARES confirms the parent shelfmark and date range only. The project item list is a lead, not the quoted original archive description required for archive-access admission. Hold pending the exact official entry or original manuscript. |
| 4407 | Santa Cruz D.170, 3 September 1635, shares date and correspondence with D.202 and its decipherment D.203 under another PARES parent. The old item-level unread list does not settle same-message overlap. Hold pending original comparison. |
| 4408 | Exact item-level primary cipher clause and date were not independently retrieved. PARES confirms the parent shelfmark and date range only. The project item list is a lead, not the quoted original archive description required for archive-access admission. Hold pending the exact official entry or original manuscript. |
| 4409 | Exact item-level primary cipher clause and date were not independently retrieved. PARES confirms the parent shelfmark and date range only. The project item list is a lead, not the quoted original archive description required for archive-access admission. Hold pending the exact official entry or original manuscript. |
| 4410 | Exact item-level primary cipher clause and date were not independently retrieved. PARES confirms the parent shelfmark and date range only. The project item list is a lead, not the quoted original archive description required for archive-access admission. Hold pending the exact official entry or original manuscript. |
| 4420 | Duplicate of catalogue 2923: BL Add MS 32093 f. 423, item 113, the same undated Monck movements fragment in the Malet papers. Repository wording differs but manuscript, folio, topic and archival item are identical. |
| 4449 | Published reading located in CSP Spain, vol. III part II, no. 462 (17 June 1528), translating the same Sánchez-to-Gattinara dispatch from cipher. The original inventory’s lack of an appended decipherment does not make the letter unread. |

The withdrawn entries retain their original IDs in `research/leads.json`. Their canonical sweep rows stay at the same indices with `counted: false`; the merge register preserves historical mappings. This prevents accidental re-import. Held vetting assertions are retained separately from active admission evidence.

The nine retained early Santa Cruz entries now cite exact official PARES cipher clauses and "[Sin descifrar]" descriptions. Their originals still require scan inspection. Caracena #4273 was corrected to the 1651-1700 period; Percy #4317 now cites Scott's printed pp.342-345, PDF pp.343-346 for the transcription.

The reference triage in `reference_review.json` flags 336 pairs (21 against baseline) after normalizing institutional names. It is a snapshot from before all withdrawals, not an automatic duplicate verdict. Exact dates, boxes, folios and cipher payloads govern the decisions. Milan #4417 is in 1591/43, whereas existing #2630/R5517 is in the separately numbered 1598/43.

The Italian and Americas/Spain audit notes record complete source-row and adjacent-reading checks. European checks also covered the full Piot IV-V indexes; the full 2024 Percy and 2012 Wallis editions were unavailable. Archive-only cases remain subject to manuscript comparison.

The second and third Salazar handoffs remain unimported. Moncada 12 February 1528 and both Soria 2 August 1528 letters have calendar readings and were rejected before promotion.

Only these 19 lead additions belong to this audit. Other-chat changes in the shared leads file and unrelated research folders must remain unstaged. Reviewed source downloads were deleted; permanent source URLs and evidence notes remain.
