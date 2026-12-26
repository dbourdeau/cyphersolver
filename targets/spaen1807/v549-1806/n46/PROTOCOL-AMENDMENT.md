# Amendment to PROTOCOL.md, written after the runs of align.py and before any run of align2.py

What happened to the frozen test 2:
1. `align.py` (frozen) passed test 1 and stopped on a division by zero in test 2 before printing a figure (`result-frozen-run.txt`).
2. `align-fix1.py` (one line: skip a group whose posterior is zero) printed: test 2 passed, 45 of 59 predictions, 100 letters against a control maximum of 81 (`result-tests-run.txt`).
3. `align-fix2.py` (a numeric floor, meant only to let the extension run) printed: test 2 not passed, 8 sure codes (`result-fix2-run.txt`). Its extension run was stopped.
Cause: each consumed letter multiplied the path probability by a letter probability, so paths reading fewer letters dominated by hundreds of orders of magnitude and the true states fell below machine precision. **Neither figure of test 2 is reliable.**

`align2.py`: each segment is scored as a likelihood ratio against the letter background, so that unread text is explained by the background. Same parameters otherwise. It stops if a probability underflows.
Test 2 keeps its split and bar, but is now post hoc. Test 3, new: 545R held out (never scored before; it was part of earlier training), trained on the other pages with a free start, same window, controls and bar.
One run of align2.py. Test 1 is unchanged and does not use the aligner.
