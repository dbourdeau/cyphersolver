# Vetting, dbourdeau (2026-12-05)

Run by a Claude Code subagent (Claude Opus 5.5) for dbourdeau, batch `french_misc`, following `research/VET.md`.
Fourteen leads, mostly from Brice Dudout's leads of 25 Nov 2026 (`research/dudout_leads_2026-11-25/`, `-25b/`), plus
3986 (NAF 1045), 3945 (MAP LXXII), 3937 (Condé name table), 4021 (Ancel 1612) and 1564 (Gosellini). The file is
`vetting.json`; `python research/vet.py --check` prints `result: pass`. Result: 1 open, 1 read, 1 not_cipher, 11 unvetted.

Open issues and pull requests were checked through the public GitHub API (the `gh` CLI is not installed here; the search
API rate-limited, so all 31 open issues/PRs were listed and grepped for ids, shelfmarks and names). Hits: #1125 (lead
1564, location correction, already merged into the lead), #1124 (source of 3945), #1215 (Dudout notes, source of 4021).
None is reading a lead now, so no lead is held for that reason.

## Leads

- **3995 BnF fr. 4687 no. 41 (Rome to Nevers, 1593): unvetted.** Leaf seen at 3720 px: about 10 lines of figures
  10-52 with superscript marks and letter-signs, with no gloss. **New finding:** the verso endorsement reads "Tomaso Bozzi ... 1593 /
  R.ta il p.o Maggio", so the writer is Tomaso Bozzi (Bozio) and "Maggio" is the reply date, not a "P. Maggio". The BnF
  catalogue puts it after nos. 39-40, Bozzi's letters of 20 Feb 1593. Cassiani's article on Bozio's letters to Nevers
  "ritrovato a Parigi" (Rivista di storia della Chiesa in Italia 2014) is the edition question; the publisher's page
  answers 403. Correct the lead's correspondents when it is next touched.
- **3999 Besançon Ms 1595 (Grammont-Fallon, 1642-47): unvetted.** Blocked to scripts: the Mémoire vive viewer is JS +
  reCAPTCHA. The notice confirms "Passages chiffrés" at fol. 218 (Anvers, 28 Mar 1642). Glossed leaves would be partly_read.
- **4000 BNP COD. 11495 (Tarouca to Assumar, 18 Mar 1723): open.** 22 numeric groups closing the letter, no gloss. Seen at
  the BNP's native 1089 px, which is the largest image the server gives: the digits are large and legible. No edition, DECODE,
  Cryptiana or Lasry hit.
- **4001 AN AF/IV/1684/B, 4002 AN AB/XIX/5538: unvetted.** The AN inventory (SIV) is a JavaScript page, and FranceArchives
  answers with a JS redirect, so the archive's description could not be quoted. `access` set to "archive".
- **4003, 4004, 4005 HAB 90-92 / 409 / 389 Novi: unvetted.** diglib.hab.de timed out (curl and WebFetch). From its
  quoted wording, 4003 is mostly deciphered over the line and 4004 is a "dechiffrirte Depesche", so both lean read or
  partly_read once seen. 4005 is a treatise, but whether it contains ciphertext is not known.
- **4006 AD Moselle D 9 (Henri IV to Sobole, 25 Jan 1593): unvetted.** archives57.com shows an Anubis bot check. Lettres
  missives t. III and t. VIII were opened at January 1593: no letter of the 25th to Sobole. The item is a copy, and the
  description does not show that the cipher survives in it.
- **4021 Tiroler LA (Ancel to Ramée, 1612): unvetted.** The scans are held privately by the finder. He reports a partial
  interlinear gloss.
- **3986 BnF NAF 1045 ff. 27, 30-33 (Basel, May 1637): read.** Contemporary gloss over every cipher word, seen at full
  resolution on f. 30 and view 66.
- **3945 ASF MAP LXXII c. 215: unvetted.** The ASF server did not answer. The leaf is reported glossed.
- **3937 Condé name table, AD Dordogne 2 E 1841/18: not_cipher.** A names-only key with no ciphertext; it stays in
  `targets/conde1651/key_names_1652.tsv`.
- **1564 Estense, Gosellini cc. 11-14: unvetted.** The image host edl-jarvis.cultura.gov.it does not resolve (DNS).

## Routes

Worked: openapi.bnf.fr IIIF (image and presentation manifest, whose metadata carries the BnF catalogue contents),
BNP permalinkbnd IIIF (`cod-11495_NNNN.tif`), Mémoire vive notice HTML, archive.org djvu text, de-crypt.org search,
cryptiana over https.
Blocked: memoirevive viewer (JS/reCAPTCHA), AN SIV and FranceArchives (JS), archives57.com (Anubis), diglib.hab.de
(timeout), archiviodistatofirenze.cultura.gov.it (timeout), edl-jarvis.cultura.gov.it (no DNS), vitaepensiero.it (403).

## Left

A Chrome pass for 3999, 4001, 4002 and 4006; a retry of HAB, ASF and Estense; Cassiani 2014 for 3995; the finder's
scans for 4003, 4004 and 4021.
