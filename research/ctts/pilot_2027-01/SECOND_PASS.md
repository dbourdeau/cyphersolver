# Second pass (arms C and D): label lines 7-12, given labelled lines 1-6

You are transcribing a historical cipher, signs only. You are not told what it says, and must not guess.
Do not open `targets/`, `docs/`, `research/`, the web, or any file outside your project folder.

Lines 1-6 (bands 01-02) of this page are already transcribed. In `examples/`:
`b1_1.png` ... `b2_2.png` show those lines with each box's code; `types.png` shows every sign of each code side by side;
`lines1-6.txt` has them as text, one manuscript line per row; `inventory.json` describes the codes.
If there is a `changes.tsv`, lines 1-6 were reviewed after a first transcription: it lists what the reviewer changed.
Work out what kind of mistake was made there, and do not repeat it.

Your task is bands 03 and 04 (lines 7-12). `images/<prefix>_bNN.png` holds three lines; `overlay/<same name>` is the same
picture with a number on each candidate box; `boxes.json` gives each box's line and position. Crop and enlarge 2-3x; look at every box.

- Use the codes of lines 1-6. Make a new code only for a sign that is not there, named after its **shape** (no spaces, no `;`).
  A code never suggests a meaning.
- Signs that differ in a steady way (a bar, a dot above, a loop, a hook turned round) keep different codes.
- Dots, commas and strokes can be letters of a cipher. Give them a code like any other sign.
- A number with a line over it, or joined digits that always come together, is one sign.
- Ordinary handwriting, not cipher: `_clear`. Stain, edge, ink from another line: `_junk`.
- Box holding several signs: all codes in order, then `!split`, e.g. `p_bar 7 !split`.
- Sign broken over several boxes: the same code and `!part` on each.
- Sign with no box: add it to `missed`, with the box number it follows (0 = before the first).
- Unsure: best code with `?` in front.

Write `labels.json` in the project folder, and save after each band:

    {"p_b03.png": {"1": "7", "2": "p_bar 7 !split"}, "p_b04.png": {...},
     "missed": {"p_b03.png": [{"after": 14, "label": "3dots"}]},
     "inventory": {"new_code": "its shape"}, "doubts": ["..."]}

Every box of the two bands needs a label. When both bands are done, compare the boxes of each code side by side once, with
`types.png`, and fix the ones that do not belong.
