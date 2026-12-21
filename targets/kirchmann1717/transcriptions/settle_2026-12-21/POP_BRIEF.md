# Blind digit calls, 31 tiles (Loc. 00695/05, an 18th-century chancery copy in numbers, microfilm frames)

Each tile B01-B31 (`Bnn.png`, with an autocontrast copy `Bnn_enh.png`; `SHEET_*.png` shows them together) is an
enlargement (x3) of a strip of one page in the same clerk's hand, centred on one group of digits. Groups are separated
by dots; some groups are struck through by a thin line (that line is part of the writing), and some tiles are crossed by
a later long pen line (ignore it).

For every tile: the group at the centre ends in the digit 4. Is the digit IMMEDIATELY BEFORE that 4 a 0 or a 6?
Write one line per tile in `CALLS.tsv` (tab-separated, header `tile	value	confidence	feature`):
- value: 0, 6, or ? (cannot tell)
- confidence: sure, likely, or cannot tell
- feature: what in the ink decided it (closed oval; stem or ascender rising from the left of the bowl and how high;
  loop; how the stroke joins the 4), in a few words.
Judge each tile on its own ink. Do not try to decipher anything and do not look for any other file: use only the files
in this folder (`pop/blind/`). You may crop or enlarge the tiles further with your own tools.
