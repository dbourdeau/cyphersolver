# Source identification: Gerlach, Occulta scripta chymica (Wellcome MS.309), pp.40-106

11 Dec 2026. Contributed for the project by Claude (AI agents) for Malcolm McBratney. These checks were done with AI tools; no person checked each passage by hand. Counted against poor OCR; no person has checked each record by hand.

This note adds no reading and changes no key, transcription, decryption or reading. No emendations; no change to the reading. It says where part of the deciphered text comes from.

## Finding

Gerlach's Practica (pp.40-98) and multiplicatio (pp.99-106) are an earlier German redaction of the pseudo-Lullian *Tractatus de benedicti lapidis philosophici praeparatione* and the *Arcanum de multiplicatione philosophica in qualitate* printed by Benedictus Figulus in *Thesaurinella Olympica aurea tripartita* (Frankfurt 1608), Part 3. The second half of the Practica (pp.69-98) runs close to the print, with pages near word for word (pp.87, 95, 98), and p.98 ends with the tract's closing sentence; pp.99-106 follow the Arcanum near word for word. The first half (pp.40-68) and the gold process of pp.20-29 are the same matter in different words. Part of the same tract, the part that matches Gerlach pp.69-98 (densest pp.74-85), had already been printed anonymously in *Aureum vellus* (Rorschach 1598) as "Modus procedendi in praeparatione lapidis Philosophici". No published study we found links either print to Gerlach. Gerlach's cipher (by 1572) is the earliest witness we found. Counted against poor OCR; no person has checked each record by hand.

Tags: [measured] for the counts below; [derived] for "earlier redaction" (Gerlach predates both prints, so neither print is his exemplar; which version came first is a theory, not a diagnosis).

## Sources

| What | Where | sha256 |
|---|---|---|
| Gerlach text | this target, blind/p20-178/assembled/reading_p20-178_de.md, at commit a613365d610c0a9078df5e25ac523ccfc8ab4257 (still main on 11 Dec 2026) | 3230c3bad46065adccc056a745fbc1b4578b6ceeb56a6f9f179b6df8dc8fd91e |
| Same, split by page (input to both counts) | gerlach_reading_pages.json (project working file, not committed) | 34d73403da523a20cf5f5c09534a6279ac0eddceea0ace5f22d559a4053b3a14 |
| Figulus 1608 | archive.org [10220431bsb](https://archive.org/details/10220431bsb), _djvu.txt; Tractatus printed pp.112-140 (leaves 111-139), Arcanum printed pp.141-143 (leaves 140-142) | eed5830e0bf88c6e7f44fa85159cd7cdef627f99b6478f5166aef6dd9b2f62b9 |
| Aureum vellus 1598 | archive.org [aureumvellusoder01tris](https://archive.org/details/aureumvellusoder01tris), _djvu.txt; "Modus procedendi" printed p.126 to p.~145 (OCR lines 14995-15823) | 64e9f84c0ac7a1a86d14e0a88a2fb1dd3d7c65165e15453cf758597ade0825a9 |

Page images were read for Figulus leaves 125, 129, 140 and 141 (printed pp.126, 130, 141, 142). No images or PDFs are committed here; use the archive.org links.

## Per-section table 1: Gerlach against Figulus 1608 (word-level alignment)

Smith-Waterman on normalised words (match +2, mismatch -1, gap -1); an aligned passage scores 14 or more, set from the controls (highest control score on any page: 13). [measured]

| Section | Pages | matched | partial | none | aligned passages | words in common / words | max control score |
|---|---|---|---|---|---|---|---|
| A pp.20-29 mercurius solis process | 10 | 0 | 0 | 10 | 0 | 0 / 1,011 = 0.0% | 10 |
| B pp.30-38 | 9 | 0 | 0 | 9 | 0 | 0 / 744 = 0.0% | 8 |
| C pp.40-68 Practica, first part | 19 | 0 | 1 | 18 | 1 | 22 / 1,664 = 1.3% | 8 |
| D pp.69-98 Practica, second part | 30 | 3 | 19 | 8 | 24 | 584 / 3,276 = 17.8% | 13 |
| D2 pp.99-106 multiplicatio | 8 | 1 | 5 | 2 | 6 | 173 / 768 = 22.5% | 8 |
| pp.107-178 (internal control) | 35 | 0 | 0 | 35 | 0 | 0 / 3,240 = 0.0% | 8 |

Matched = 40% or more of a page's words in aligned passages. These are lower bounds: the 1608 OCR keeps under 100 of about 330 words on some leaves. Pages with an aligned passage map to Figulus leaves in rising order; the only out-of-order passages are the Geber quotation (p.42) and a Turba saying (p.79).

Controls: four other tracts of the same 1608 volume (Part 1; "Raymundi Lullii Extract"; Xamolxidis; Colloquium Spiritus Mercurii) and the Hortulus Olympicus bound after it: 0 of 111 pages at 14 or more (highest 13). Target tract and Arcanum: highest page score 141 (p.98), 29 pages at 14 or more.

## Per-section table 2: Gerlach against Aureum vellus 1598, shared 4-word runs per 1,000 Gerlach words

Two counts by different agents with different normalisation rules. The second was frozen and stamped before it was run, without opening the first agent's script or log (verify/FREEZE_v1_0.md). [measured]

| Gerlach section | First count (prior-art agent) | Independent recount (verify/) | Recount controls: 17 slices of Aureum vellus, 5,784 words each (max) |
|---|---|---|---|
| A pp.20-29 | 9 / 8.9 | 10 / 990 words = 10.1 | 5 |
| B pp.30-38 | 5 / 6.7 | 5 / 743 = 6.7 | 1 |
| C pp.40-68 | 5 / 3.0 | 12 / 1,625 = 7.4 | 2 |
| **D pp.69-98** | **87 / 26.6** | **115 / 3,212 = 35.8** | **3** |
| pp.99-106 | not counted | 1 / 767 = 1.3 | 1 |
| pp.107-178 | 0 / 0.0 | 0 / 3,242 = 0.0 | 2 |

First count's controls: 6 slices of the same length, 0 to 2 per slice.

Reading of the table [derived]:
- pp.69-98 is the one strong match: 115 shared runs against a control maximum of 3. Densest pp.74-85 (p.78 14, p.85 12, p.76 11, p.80 11, p.84 11), including pp.78, 82 and 83, which have no aligned passage against Figulus 1608. Example: Gerlach p.78 "darumb ist die sel ein bandt des geistes" = Aureum vellus "darumb ist die Seel ein bandt deß Geists".
- pp.20-29 and pp.40-68 clear their controls only on small counts of stock recipe wording ("und setze es in ein", "es in ein balneum") and one Latin passage (p.45, "complexio eius est temperata ..."). They are not claimed as matching Aureum vellus.
- pp.99-106: no match. Aureum vellus does not carry the Arcanum.
- The two counts agree on the picture and on A, B and pp.107-178. The recount's rate for D is about 35% higher (115 against 87), most likely because its normalisation levels spelling harder (c to k, inner h dropped, doubled letters collapsed). Give the D figure as the range 26.6 to 35.8.

Aureum vellus against Figulus 1608 directly (first count only): shared runs on Figulus leaves 122, 127, 130-133 and 138, none on the Arcanum. So the 1598 text is a shorter, different redaction of the middle of the tract. [measured, not recounted]

## Prior art

**CLEAR as far as checked.** No scholar found who ties the tract, the Arcanum or the 1598 "Modus procedendi" to Wellcome MS.309 or to Gerlach. No source checked lists a manuscript of the tract earlier than 1608. [measured: 30 logged searches and readings, 11 Dec 2026]

Checked: Wellcome catalogue entry for MS.309 and Moorat (1962) index (no source named); Ferguson, *Bibliotheca Chemica* (1906), Figulus, Lullius, Neander and "Modus procedendi" entries (no Gerlach, no Lull link for the 1598 text); Pereira, *The Alchemical Corpus Attributed to Raymond Lull* (1989), all 126 pages through OCR (no hit; Latin manuscripts only, and no Wellcome MS.309 in her manuscript index) and her 1998 web edition; Paulus, "Alchemie und Paracelsismus um 1600" (1994); archive.org full-text and catalogue searches; HAL; web searches.

Gaps, not searched or not reached:
- **Telle**, "Benedictus Figulus. Zu Leben und Werk eines deutschen Paracelsisten", *Medizinhistorisches Journal* 22 (1987) 303-326: not read (paywalled).
- **Telle (ed.), Corpus Paracelsisticum**: not read; no open text found.
- **Kahn**, *Alchimie et paracelsisme en France* (2007): not read (HAL copy gave HTTP 504).
- **Google Books and HathiTrust**: not searched.
- Llull DB manuscripts catalogue (needs a sign-in); Heidelberg full-text server (bot check, not bypassed).

Leads, not settled: Dresden SLUB Mscr.Dresd.N.54 holds the Arcanum (Bl. 28), date unknown; Neander, *Heptas Alchymica* (1621), prints the Arcanum with Johannes de Padua. A Strathclyde manuscript (Andersonian MS. Young 7) is a late 18th-century copy from the 1682 reprint, not an earlier witness.

## Stamps (Sectigo RFC 3161; FreeTSA returned HTTP 500 each time; OpenTimestamps submitted)

| What | Manifest sha256 | Sectigo time (GMT) |
|---|---|---|
| Alignment check against Figulus (CHECK v1.0) | c3ab88b562573f5831c67c68b410150fe6ebbdcbca18ec779ba8a5d0cced08be | 11 Dec 2026 04:15:31 |
| Disagreements and prior-art top-up (CHECK v1.0b) | 9119804e5fc7d31aa8d2485aa9081a96fb40870f778967f701bfdc8433ea1769 | 11 Dec 2026 04:17:40 |
| Prior-art addendum (Aureum vellus finding) | 3f11782639a45115f60fa27895e722851d308f10a7ff4579de04d40271f3b9bf | 11 Dec 2026 04:39:37 |
| Recount freeze, before the run (copy in verify/stamps_freeze/) | cfaf4c63d65168c5f3dda897acd766cf211b0770fb314a6136be428e12fefc73 | 11 Dec 2026 04:41:50 |
| Recount result | c216913e60ab366d44382dc6efee6565ab6b00ae5e1fd3750ad3d9e23c09a0f8 | 11 Dec 2026 04:42:39 |
| Recount result, time line corrected | 7ef712d034a38d167259c09fcba455f522bab61e1ab2a2deff325f199d05035d | 11 Dec 2026 04:42:49 |
| This folder | see stamps/STAMP_LOG.txt | |

File hashes inside those stamps: CHECK_v1_0.md f078ea9d...e85ed2; CHECK_v1_0b.md 647cc670...3cbbb0; PRIOR_ART_ADDENDUM_v1_0.md c76df606...2d13d22d. The working folders are kept in the project's records; the recount files are committed here. verify/RECOUNT_v1_0.md differs from its stamped version only in its last line (file list), changed for this folder; the folder stamp covers it.

## Reproduce the recount

```
python3 -I verify/verify_av.py <gerlach_reading_pages.json> <aureumvellusoder01tris_djvu.txt> verify/run_v1_0
```
Rule and controls: verify/FREEZE_v1_0.md. Output: verify/run_v1_0/verify_av.log and .json (per page counts and every shared run).

## Documents this bears on

ms309-pp40-49, ms309-pp50-69, ms309-pp70-79, ms309-pp80-89, ms309-pp90-99, ms309-pp100-109 (source of the text); ms309-pp20-29 (same process, different wording). Their states are unchanged.
