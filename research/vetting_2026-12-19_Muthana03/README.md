# Vetting, Muthana03 (2026-12-19)

Ten leads vetted under `research/VET.md`, reserved in issue #2824. Run by Muthana03 with Claude Code (Anthropic Opus 5.5
coordinating, five Fable agents, two leads each). `python research/vet.py --check vetting.json` prints `result: pass`.
Per-lead notes (what was looked at, routes that worked and blocked) are in `notes/<id>.md`.

**Revised 21 Dec 2026 after review (rebased on main):** the project's own wave 4/5 vetting of 18-19 Dec reached 7044,
7046, 7047, 7048 and 3973 first. The 7046 block is dropped (main already closes it the same way; `notes/7046.md` is
kept as the record). 7048, 7047, 7044 and 3973 now carry `supersedes` saying what this pass adds to main's verdicts.
`python research/vet.py --check vetting.json` prints `result: pass` on the rebased branch.

| Lead | Verdict | In short |
|---|---|---|
| 3973 | open | Hume to Perrenot, Banquibazaar 4 Oct 1730 (not 1732): Dutch translation in NA VOC 1.04.02 inv. 8765 ff. 381-387 keeps 22 code numbers (19 distinct), no gloss, no key. Possible key: FelixArchief IC 5781 "Brieven in cijferschrift 1731. Met sleutel" (not online, untested). `lead_updates` corrects year, shelfmark, captain's name. |
| 7044 | partly_read | Spinelly to Wolsey, Galba B VIII ff. 10r-11v: two cipher passages (not three), Tuke's decipherment on the leaf (f. 10v glossed at head and margin, contrary to the lead); burnt margin has taken some gloss line starts. |
| 7048 | partly_read | BnF fr. 15952: cipher on about 60 views in three systems, glossed between the lines; a few bare lines on ff. 44r, 45r, 45v, 60r (1606). |
| 7047 | partly_read | BnF fr. 15954: Russy to the King, Nov-Dec 1609, about 190 cipher lines glossed with gaps; Du Maurier 1623 glossed group by group. |
| 3949 | partly_read | Stafford to Burghley, 25 Jan 1584/5: CSP Foreign vol. 19 p. 259 prints "Batson, Aldred" in italics under "Names in cipher, undeciphered". Leaf (SP 78/13 f. 16r) only on State Papers Online, not seen. |
| 7046 | (dropped) | BnF fr. 15956 is the same material as target `dumaurier1615`; main's wave 4 block (19 Dec) already closes it as read, so this block was removed. |
| 11301 | unvetted | Gotha Ms. orient. A 2094: invented signs seen (title page and leaf 2, not ff. 1v-2r); Pertsch catalogue entry (Bd. 4 no. 2094) could not be opened. |
| 6119 | unvetted | OeNB Fragm. 1087: about 120 letter grids, each with a motto and a sentence beneath; looks like an anagram or oracle workbook; needs grids transcribed to choose read or not_cipher. |
| 3983 | unvetted | Borja to Villahermosa, BNE Mss/2408-2409: BNE Digital refuses scripted access (not retried, per COVERAGE.md). Printed BNE Inventario: f. 374 is "en cifra, con su traducción" (14 Dec 1678). |
| 3945 | unvetted | 1514 letter glossed with Bernardo de' Rossi: the ASF site reset every connection; leaf not seen. |

## New leads: bare passages found

Cipher lines with no contemporary gloss, found while vetting leads that main had closed as read:

- **BnF fr. 15952 (from lead 7048)**, 1606-1607 system, whose table the glossed lines on the same pages would give:
  Buzanval to Villeroy, 29 Sept 1606, f. 44r (view 92), six lines; 11 Oct 1606, f. 45r (view 94), the last four
  lines, and f. 45v (view 95), the last line; Franchemont to Villeroy, 9 April 1607, f. 60r (view 124), the last line
  and parts of others. Views read only at 780 px were not checked line by line for more.
- **BnF fr. 15954 (from lead 7047)**, Russy to the King, The Hague, Nov and 5 Dec 1609: f. 29v (view 64) two lines;
  f. 30r (view 65) the last line; f. 30v (view 66) two lines; ff. 32r, 32v, 33r, 34r, 34v, 35r (views 69-75) one to
  three lines each; f. 42r (view 89) line 4 and part of line 3; f. 43r (view 91) lines 5-7 and the last three cipher
  lines. The sign set is that of the Jeannin-Russy dispatches of 1609 in fr. 15952 (not tested).

Not a new lead: the unglossed "Duplicata" of ff. 412r-415 in fr. 15956 (lead 7046), whose glossed original on f. 416r
gives its text; it is already within target `dumaurier1615`. Lead 7044 has no bare passage left (f. 10v is glossed).
Lead 3973 is itself the bare text (22 scattered code numbers on inv. 8765 scans 1555, 1559, 1560; see its block).

Blocks met and left alone (no CAPTCHA or challenge was solved): `gallica.bnf.fr/iiif` Cloudflare challenge (`openapi.bnf.fr`
worked, capped at 1500 px, 1984 with `max`); Gale State Papers Online (subscription); BNE Digital; ASF Florence (connection
resets); HathiTrust (Cloudflare), Halle (Anubis), Qalamos (proof-of-work page).
