# Second control of the rule (30 December 2026)

A fresh agent rewrote the rule from the written description alone (`rule2.py`, not copied from `rule.py`) and replayed the phase 2 measure with `measure_phase2.py --rule`: 222/229 whole groups (0.969), best of 200 shuffles 0.022, once, no retouch. The description says nothing for public numbers above 8100 or for 0000: the agent returned `None` in both cases, before the measure.

Limits: the agent read the criterion, the table of the nine and the start of the held-out pairs before writing the rule, so this check is not blind to the data. It covers the text of the rule and the calculation, not the reading of the images, not how the pairs were made, not the date the criterion was frozen. The table of the nine (166/167) does not depend on the rule, so replaying it does not check it.
