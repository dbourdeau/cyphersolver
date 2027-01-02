# Copy by shape
The seven images rows_*.png show 21 written rows (row 1 to row 21) of one page. Each row is given as three overlapping strips, left, middle, right, with x positions along the top; copy every sign ONCE. The start and end of neighbouring rows may show at the top or bottom edge: ignore them.
The signs look like handwritten digits and letters. examples.png shows one or two examples of some shapes with the label to use. The digits 2, 3, 7, 8 are not in the examples: use them when a sign has that plain shape.
- Use the label of the example that the SHAPE matches. Watch these pairs: 5 (has a separate flag at the top right) and s (no flag); g (the tail runs into a wide flourish to the left) and 9 (simple tail); b (tall stem with a cross stroke and a loop at the foot) and h; d (round body joined to a tall stem) and b; i (has its own dot) and v (no dot).
- A shape that matches none of them: give it a label of your own, X1, X2, ..., the same label each time the same shape comes back, and describe it at the end of the file (for instance a tall plain stroke, a slanted oval, a small closed loop with a stem). Do not force it into an example.
- Separate signs by a space; put a slash / where there is a wide gap. Write . for a full stop, - for a long dash.
- A doubtful sign: the first choice followed by ? and, if there is one, the second choice in brackets, as 5?(s). A sign that is blotted, struck or overwritten: put the best shape with ! after it, or ! alone.
- Small writing above or under the line: in { } at its place.
Output: one line per row, `row 1: h 7 f ...`, then the descriptions of your own labels. Judge every sign by itself. Do not try to read the text, and do not change a sign because another word looks alike.
