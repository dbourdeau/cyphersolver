# Protocol, round 2 (25 December 2026), written before the program decodes any of these letters
FLO: published key of targets/pacheco1926 (its own held-out test failed there, 9 of 13 words). Tested on the five letters to "B. Flowers": 12.1219.1, 13.1236.2, 13.1273.2, 13.1284.2, 13.1288.1. The two handwritten signatures are left out of the measure.
CAR: number table built by build_carlos.py from the period glosses of 11.1102.1, 11.1052.1 and 11.1056.2 only (train_carlos.tsv). Tested on 11.1098.2, 11.1032.2, 11.1040.2, 11.1047.1 and 16.1551.2.
Not blind in full: the main agent had seen the copies and the glosses, had recognised ACTITUD at the head of 13.1273.2, and had read names of 16.1551.2 by eye with the training values, before this file. The keys take nothing from the tested letters.
11.1052.2 is left out: its two glossed runs fit "Clave E" (servin1923), handled elsewhere.
Rule, controls, states and truncation as in round 1: above all 200 controls AND >= 0.80 clean words; "read" at >= 0.95; under 30 signs not measurable. CAR short letters are also pooled (11.1032.2, 11.1040.2, 11.1047.1).
