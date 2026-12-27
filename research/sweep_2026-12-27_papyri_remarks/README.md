# Remarks about cipher in the papyri.info data (27 Dec 2026)

Claude session, model claude-opus-5-6. The open data set behind papyri.info (github.com/papyri/idp.data, one zip) was searched word by word with
`scripts/scan.py <zip>`: every record file (documents, literary papyri, HGV and APIS catalogue notes) for cipher, cryptogram, undeciphered or
unidentified writing, strings of letters, isopsephism, in English, German, French and Italian.

**Result: no new lead; `candidates.json` is empty.** 281,859 files gave 82 hits, many of them the same text in two parts of the data set.

- **P.Duk.inv. 311 V** (2nd c., 12 lines on the back of a land report) and **673 V** (7th c., 11 lines), "cryptograph or tachygraph(?)": the pictures
  on Duke's site were seen again. By their look both are Greek shorthand, as `sweep_2026-12-27_ancient_ciphers` had found. Not cipher.
- **Berkeley apis.65** (census declaration, 161, four lines on the back) and **P.Leid. schoolbook v012-014** (4th c., two lines): "unidentified"
  writing or characters. Not seen.
- **O.Col. inv. 183** (6th-7th c.): one line of badly traced letters, thought to be an exercise. Not seen.
- **P.Oxy. I 90** (179-180): "writing exercise (or cryptogram?)" in the data. Closed on main on 27 Dec 2026: plain Greek, read by N. Litinas (ZPE 227, 2023); see `targets/oxyrhynchus90`.
- Already known: P.Mich.inv. 534 and P.Oslo III 75 (read), O.Mich. III 1102, BKT 10 28, PSI 16 1643 (a list of clothes and food in cipher, read),
  TM 128462, O.Frange 140, O. TT 29 Coptes 484: see `sweep_2026-12-27_ancient_ciphers`.
- **O.Crum 489** (HGV 83378, British Museum EA 33001, 6th-8th c., "Cryptogram"): Crum, *Coptic Ostraca* (1902), handwritten texts p. 80, prints the
  reading beside it (it includes `ⲙⲁⲑⲏ`). His no. 488 (pp. 79-80), a letter with each letter replaced by the one before or after it in the alphabet, is
  read there too, and so is a second system on the same piece. Not leads, but useful as keys for other Theban ostraca.
- **O.Mon.Epiph. 577** (HGV 87113, MMA 14.1.32) is titled "Syriac Cryptogram". This is our lead 12887. Crum's edition does not call it Syriac as far as noted here;
  the hint was added to the lead. One web search found no reading.
- **SB 26 16591** (HGV 97088, ostracon, IFAO, 6th-8th c.?; BIFAO 99, 1999, p. 215): "9 undecipherable lines", kind of text not known. Not seen.
- The other hits are isopsephisms, "series of letters" in the sense of correspondence, illegible backs, and notes by the database editors.

The search finds only what a cataloguer wrote in these words. Most records have no description beyond a title.
