# The Times, Black Seal personal notice, 15 September 1874 (catalogue 10608)

Status: in progress (18 Dec 2026). Decoded, not read: a shared Vigenere key recovered from the ciphertext, with fitted phase breaks, by emelele (issue #2414, with OpenAI Codex); the text is read in fragments only (16 of 38 words as sense, the contributor's count). Not written up yet, because workable steps remain: the sibling Black Seal notices (30 Sept, 29 Jan and 23 Jan 1875, as the contributor cites them) are in the same public OCR corpus and were not opened, and the key-rebuild (refitting the phase breaks on all notices together) and retry steps were not done. The share is under the 80% of the open-avenues tier, and the OCR gaps alone do not block those steps (write-up review, 18 Dec 2026).

## The notice

A longer cipher notice under the heading BLACK SEAL. RICE, restarted at five fitted points, gives TIMES OF AUGUST, SENT, NEUCHATEL, BEJA-LISBON, REGISTERED TO and OXFORD; the rest is OCR noise. Source: the Ciphers of the Times OCR corpus (libraryponders/ciphersofthetimes), file Newspapers/0FFO-1874-SEP15-001.txt, lines 13-17, following PILGRIMAGE TO WHAT. The page images are in the Times Digital Archive (Gale), held material: not downloaded, copied or republished here. The text here is the contributor's quotation of the OCR; the corpus file itself was not downloaded.

## The key

Repeating Vigenere, A = 0, subtract R I C E (17, 8, 2, 4) over the ASCII letters of the body (heading and signature excluded). The original keyword spelling is unknown; CERI, ERIC and ICER are rotations of the same cycle. Segment starts in `key.tsv` are the contributor's estimates: phase breaks are fitted (180 score units charged per change), and the break at letter 35 of September is one letter late for NEUCHATEL.

## What was checked here (15 Dec 2026, integration agent for the maintainers)

- `replay.py` applies key.tsv to the quoted OCR body (181 letters) and gives exactly the issue's mechanical line (`decryption.txt`).
- The English in the output is not chance: runs such as TIMES OF AUGUST, TO NEUCHATEL, BEJA-LISBON, REGISTERED TO, OXFORD come from a period-4 key. The rest is OCR noise.
- Not checked: the print (Gale), the OCR file against the corpus zip, the contributor's model runs (en-modern ranking, controls LAMP and FROG, shuffled refits), the September 30 cross-reference and the January notices he cites, and Jean Palmer, The Agony Column Codes and Ciphers, which was not consulted by either of us.
- The contributor's own count (v10_relabel.measure_text, not reproduced here): 16 of 38 words counted as sense, 22 holes. No clean sentence under the project's test; so decoded, not read.

## Model disagreement, as disclosed by the contributor

With the project's en-modern model alone, RICE ranks 58th on the August text and first on September; the sum of both ranks first. Both texts were used in discovery: exploratory, no hold-out. The two notices are two catalogue entries and two folders, because their segment starts differ.

## Remaining gaps

- the OCR itself against the print (letters wrong in the OCR) - blocker: needs-physical-access; the Times Digital Archive (Gale) is held material and was not opened
- the phase breaks (segment starts) - blocker: illegible; fitted to noisy OCR, cannot be fixed without the print
- the words marked [?] in the reading - blocker: illegible; depends on the print

## Escalation

- [ ] siblings: the other Black Seal notices (30 Sept, 29 Jan, 23 Jan 1875) are cited by the contributor; not opened here (workable: they are in the same OCR corpus)
- [n/a] clear-pages: newspaper notice, no clear copy exists
- [x] known-keys: RICE is the key; no earlier solution found in the contributor's searches
- [x] print: Palmer's Agony Column not consulted; the web search of the review found nothing but the issue
- [ ] key-rebuild: not done here
- [ ] retry: not done here

## Credit

emelele with OpenAI Codex (issue #2414): the key, the segments, the proposed reading and the model tests. Catalogue entry and the Agony Column OCR survey: the maintainers' sweep of 13 Dec 2026 (research/sweep_2026-12-13_blackseal). Replay by the integration agent for the maintainers; no person has checked a letter against the print.
