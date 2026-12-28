"""Third concordance rule. Written and hashed before 18 Nov 1756, 17 Oct 1756, 1 June 1755, 22 May 1755 and the
letters of February-April 1755 (NA 1.01.02 inv. 6881) were transcribed; it is used only for letters transcribed after it.

Results that stand, whatever this rule gives:
 rule 1: 2 Oct 1755 33/41 = 0.805 pass; 27 July 1755 125/179 = 0.698 FAIL (threshold 0.75)
 rule 2: 24 July 1755 127/207 = 0.614 FAIL (threshold 0.65)
What was wrong, seen after the fact: the window of 25 words is too narrow, because passages spelled letter by
letter shift the rank of a group away from the place of its word (24 July with 60 words: 159/207, not a result).

Rule 3 = rule 2 with WINDOW = 60. Same thresholds (>= 30 tested, >= 0.65, >= best of 1,000 controls + 0.30).
24 and 27 July 1755 give NO value to the key. They are used once, at the end, as outside letters: the values taken
from the passing letters are set against their clear copies (window 60, controls: values dealt out at random among
the values taken). That check passes if >= 0.65 and >= best control + 0.30.
V1-V3 of rule 2 stay. If a letter fails rule 3, it gives no value either, and there is no fourth rule.
"""
import sys
import concordance as c1
c1.WINDOW = 60
import concordance2 as c2
if __name__ == '__main__':
    c2.run(*sys.argv[1:5])
