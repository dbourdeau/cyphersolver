# ÍB 45 4to f. 348r: an unread scribe's cipher note of 1684 (lead, 28 Dec 2026)

Taken out of pull request #4594 at the maintainer's request (it is unread) and sent as a lead. The read notes of the same survey are the targets `js61verse1849`, `lbs526rune1781`, `ib25sign1850` and `lbs2121steingrimsson1745`. Andrew Beling, with AI agents.

- **Item:** Reykjavík, Landsbókasafn Íslands, ÍB 45 4to, f. 348r (handrit.is viewer image 698), Þorsteins þáttur uxafóts, under the colophon "Anno 1684, þann 7. maii".
- **Record:** "Villuletur: 348r". Hand I is "[Styr Þorvaldsson]" (bracketed by the cataloguer); hand II is "[Sigurður Björnsson?]".
- **Signs** (`transcription_ib45.tsv`, every shape the image allows, frozen before any attempt): eight black-letter signs set out as a cross: row 1 `1? C D ʀ?`, row 2 `ɋ x ç`, row 3 `ꞓ`. The 1 may be t or ſ; the ʀ is faded.
- **Tried** (`tables_tried.md`, `attempt.py`, output `attempt_output.txt`): 84 tables (Lbs 4858 8vo Yraletr; JS 149 fol. Ramvillingar; the Lbs 908 8vo 26v-27r villuletur column; every shift and atbash on the 23- and 26-letter Latin and the 32-letter Icelandic alphabets), every allowed shape, five reading orders. Nothing fits. The only name fragment is "tyr", from shifts read backwards, and it is chance: twenty random sign sets of the same shape gave a four-letter name fragment in 4 cases.
- **Why it is a lead and not a target:** eight signs with these alternatives are too few for a test. A table used by this hand, a second note by it, or a longer text in the same signs would settle it. Tables not yet tried: the rest of Lbs 2306 8vo 1r-15v (58 entries), AM 247 8vo, AM 687 d 4to.
- **Prior art:** `gh search code` for villuletur, handrit and ÍB 45 finds nothing in this repository before #4594; no printed reading found (Hash 2017, *Dark Letters, Illuminated*, lists tables, not this note). DECODE was not searched.
- **Source:** the handrit.is display image, viewed in a browser one page at a time (handrit.is refuses scripts); the capture is not committed.
- `attempt.py` needs the Icelandic word list of the separate pull request (`lang/lexicons/is.json.gz`, source `is-1830-1920`); without it it stops with a message.
