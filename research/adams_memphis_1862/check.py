"""Align the Rosenbach's printed signs with two proposed readings."""
from collections import defaultdict

ink = "RJTNAPLVAONJXNTZYA"
first_words = "ISLANDTEN"
known = dict(zip(ink[:len(first_words)], first_words))
prediction = "".join(known.get(sign, "?") for sign in ink[len(first_words):])
assert prediction == "?AS?AL??N"
print("Second half predicted from ISLAND TEN:", prediction[:3], prediction[3:])

for verb in ("HAS", "WAS"):
    words = f"ISLAND TEN {verb} FALLEN"
    letters = words.replace(" ", "")
    assert len(letters) == len(ink) == 18
    readings = defaultdict(set)
    spellings = defaultdict(set)
    for sign, letter in zip(ink, letters):
        readings[sign].add(letter)
        spellings[letter].add(sign)

    assert all(len(values) == 1 for values in readings.values())
    collisions = {letter: sorted(signs) for letter, signs in spellings.items()
                  if len(signs) > 1}
    assert collisions == {"E": ["V", "Y"], "L": ["T", "Z"]}
    assert ink.count("O") == 1 and ink.index("O") == 9
    print(f"{words}: all repeated signs agree; O at position 10 gives {verb[0]}")
    for letter, signs in sorted(collisions.items()):
        print(f"  {letter} corresponds to {' and '.join(signs)}")
