# Earlier work — nassau1525 (two letters of Heinrich III of Nassau-Breda, 1525 and 1523, one key)

Both letters have their own contemporary decipherments in their files, so the method is "read from existing decipherment". The 1523 letter was first submitted as `nassau1523` (PR #2817) and is combined here.

## Letter 1 — 28 October 1525, HHStAW Abt. 170 III Nr. 30 (catalogue 561)

The cipher has its own contemporary decipherment: a clear copy of the ciphered passages, in another hand, filed in the same volume (ff. 128r–129r). This folder transcribes the cipher, rebuilds the key from the cipher against that clear copy, and reads the cipher passages with the key. No modern reading, edition or key of this letter was found.

| Source | Searched (19 December 2026) | Result |
|---|---|---|
| HHStAW Abt. 170 III Nr. 30, ff. 126v–131 (digitalisate-he.arcinsys.de, files 126–133) | read on the images | Cipher on ff. 126v, 127r, 127v, 130r (with a gutter insert), 130v; contemporary clear copy of blocks 1–6 on ff. 128r–129r (the clear copy does not carry the gutter insert or the phrase "damit" of block 4 l.13). |
| cyphersolver catalogue 561 and its vetting (2 Nov 2026) | read | Open. Vetting saw only 5 sample microfilm frames, not the report; no DECODE record, no Tomokiyo page, no Lasry reading, no edition found. |
| `targets/` and `research/` on main for "170 III", Nassau, Heinrich | git grep, 19 Dec 2026 | Only lead lists (`research/archivportal_d/`, `research/archive_sweep_2026-10/merged.json`, which lists a sibling 1523 file as a separate lead). No target folder. |
| Pull requests and issues of dbourdeau/cyphersolver for 561 and Nassau | 18 Dec 2026 (GitHub web search) | None. |
| The AI Relay first pass (Google Gemini, 18 Dec 2026) | read | A first key and transcription; it reported the cipher as having no decipherment and as 96 % read. Both are corrected here: the clear copy is in the file, and the Gemini transcription had many misread signs (NOTES.md). |
| Web, for the letter (Heinrich von Nassau, Toledo, 1525, Wilhelm, Katzenelnbogen, chiffriert) | one German web search, 19 Dec 2026 | Only finding-aid entries of neighbouring 170 III files on the Katzenelnbogen inheritance (1522–1524, 1556) and later Nassau letters; no print or reading of this letter. Printed Nassau correspondence editions were not read. |

## Letter 2 — 20 March 1523, HHStAW Abt. 170 III Nr. 29 (lead 2026)

The cipher has its own decipherments in the same file: a contemporary working decipherment with the plaintext written over the cipher (images 024–025), a later fair clear copy of the whole letter and postscript (fols. 22–26, images 025–029), and the clear text of the postscript (fol. 29, image 030). This folder transcribes the cipher passages, reads them with the key of Heinrich's 1525 letter (catalogue 561), checks every passage against the clear copy, and gives the differences. No modern reading or edition of this letter was found.

| Source | Searched (19 December 2026) | Result |
|---|---|---|
| HHStAW Abt. 170 III Nr. 29, images 022–031 (digitalisate-he.arcinsys.de) | read on the images | The letter with twelve cipher passages (fols. 19r–19v, 30r), the cipher postscript (fol. 28), the glossed decipherment (images 024–025), the clear copy (fols. 22–26), the postscript's clear text (fol. 29). |
| research/leads.json lead 2026 and its vetting (3 Nov 2026) | read | "Nassau-Dillenburg correspondence of 1523 with partly ciphered letters", vetting verdict "read": the cipher letter of 20 Mar 1523 on ff. 19–20, the glosses on images 24–25, the clear copy on f. 22; one run compared. No transcription, key or reading was made there. |
| catalogue 561 / targets/nassau1525 (PR #2795, open) | read | The same writer's 1525 letter; its key, rebuilt there against that letter's clear copy, reads this one. |
| `targets/` and `research/` on main for "170 III", Nr. 29 | git grep, 19 Dec 2026 | Lead 2026 only; no target folder. |
| The AI Relay (Google Gemini, report 22, 19 Dec 2026) | read | A first key table from the glosses and a mechanical decode of images 023, 030, 031. Superseded here by blind transcriptions; Gemini's decode of image 023 was largely garbled. |
| Web (Heinrich von Nassau, Mencía de Mendoza, Zenete, 1523) | one web search, 19 Dec 2026 | Biographies of Mencía de Mendoza and Heinrich III (marriage 26 June 1524, encouraged by Charles V); no edition of this letter. The Dutch and Spanish biographies (Roest van Limburg 1908, Lasso de la Vega 1942) were not read. |

## Both letters

- DECODE (de-crypt.org): no record of either file (catalogue 561 vetting, 2 Nov 2026; lead 2026 vetting, 3 Nov 2026).
- S. Tomokiyo (Cryptiana): no page on Nassau ciphers of the 1520s seen.
