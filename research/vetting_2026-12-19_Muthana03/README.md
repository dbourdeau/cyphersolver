# Vetting, Muthana03 (2026-12-19)

Ten leads vetted under `research/VET.md`, reserved in issue #2824. Run by Muthana03 with Claude Code (Anthropic Opus 5.5
coordinating, five Fable agents, two leads each). `python research/vet.py --check vetting.json` prints `result: pass`.
Per-lead notes (what was looked at, routes that worked and blocked) are in `notes/<id>.md`.

| Lead | Verdict | In short |
|---|---|---|
| 3973 | open | Hume to Perrenot, Banquibazaar 4 Oct 1730 (not 1732): Dutch translation in NA VOC 1.04.02 inv. 8765 ff. 381-387 keeps 22 code numbers (19 distinct), no gloss, no key. Possible key: FelixArchief IC 5781 "Brieven in cijferschrift 1731. Met sleutel" (not online, untested). `lead_updates` corrects year, shelfmark, captain's name. |
| 7044 | partly_read | Spinelly to Wolsey, Galba B VIII ff. 10r-11v: two cipher passages (not three), Tuke's decipherment on the leaf (f. 10v glossed at head and margin, contrary to the lead); burnt margin has taken some gloss line starts. |
| 7048 | partly_read | BnF fr. 15952: cipher on about 60 views in three systems, glossed between the lines; a few bare lines on ff. 44r, 45r, 45v, 60r (1606). |
| 7047 | partly_read | BnF fr. 15954: Russy to the King, Nov-Dec 1609, about 190 cipher lines glossed with gaps; Du Maurier 1623 glossed group by group. |
| 3949 | partly_read | Stafford to Burghley, 25 Jan 1584/5: CSP Foreign vol. 19 p. 259 prints "Batson, Aldred" in italics under "Names in cipher, undeciphered". Leaf (SP 78/13 f. 16r) only on State Papers Online, not seen. |
| 7046 | duplicate | BnF fr. 15956 is the same material as target `dumaurier1615` (signed Dumaurier, The Hague, 23 Sept 1615). |
| 11301 | unvetted | Gotha Ms. orient. A 2094: invented signs seen (title page and leaf 2, not ff. 1v-2r); Pertsch catalogue entry (Bd. 4 no. 2094) could not be opened. |
| 6119 | unvetted | OeNB Fragm. 1087: about 120 letter grids, each with a motto and a sentence beneath; looks like an anagram or oracle workbook; needs grids transcribed to choose read or not_cipher. |
| 3983 | unvetted | Borja to Villahermosa, BNE Mss/2408-2409: BNE Digital refuses scripted access (not retried, per COVERAGE.md). Printed BNE Inventario: f. 374 is "en cifra, con su traducción" (14 Dec 1678). |
| 3945 | unvetted | 1514 letter glossed with Bernardo de' Rossi: the ASF site reset every connection; leaf not seen. |

Blocks met and left alone (no CAPTCHA or challenge was solved): `gallica.bnf.fr/iiif` Cloudflare challenge (`openapi.bnf.fr`
worked, capped at 1500 px, 1984 with `max`); Gale State Papers Online (subscription); BNE Digital; ASF Florence (connection
resets); HathiTrust (Cloudflare), Halle (Anubis), Qalamos (proof-of-work page).
