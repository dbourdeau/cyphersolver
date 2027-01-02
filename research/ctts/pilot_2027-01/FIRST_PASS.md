# First pass (arm B): label numbered boxes

You are transcribing a historical cipher, signs only. You are not told what it says, and must not guess.
Do not open `targets/`, `docs/`, the web, or any file outside your project folder and this one.

`images/<prefix>_bNN.png` holds three lines of the page; `overlay/<same name>` is the same picture with a number on each
candidate box. `boxes.json` gives each box's line and position. Work on bands 01-04 only. Crop and enlarge 2-3x; look at every box.

Give each distinct sign a short code that describes its **shape** (`7`, `+`, `p_bar`, `x_stroke`, `3dots`): no spaces, no `;`.
Define each code once in `inventory`. Never use a code to suggest a meaning.

- Signs that look alike but differ in a steady way (a bar, a dot above, a loop, a hook turned round) get different codes.
  Note the pairs you find hard to tell apart in `doubts`.
- Dots, commas and strokes can be letters of a cipher. Give them a code like any other sign. Do not call them separators.
- A number with a line over it, or joined digits that always come together, is one sign.
- Words in ordinary handwriting, not cipher: `_clear`. Stain, edge, ink from another line: `_junk`.
- Box holding several signs: all codes in order, then `!split`, e.g. `p_bar 7 !split`.
- Sign broken over several boxes: the same code and `!part` on each.
- Sign with no box: add it to `missed`, with the box number it follows (0 = before the first).
- Unsure: best code with `?` in front.

Write `labels_first.json` in the project folder, and save after each band:

    {"p_b01.png": {"1": "7", "2": "p_bar 7 !split"}, "p_b02.png": {...},
     "missed": {"p_b01.png": [{"after": 14, "label": "3dots"}]},
     "inventory": {"7": "a seven", ...}, "doubts": ["..."]}

When the four bands are done, compare the boxes of each code side by side once, and fix the ones that do not belong.
