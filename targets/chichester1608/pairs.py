"""Rebuild the cipher table from the four interlinear runs printed in the calendar (texts/calendar_no634.txt).
Usage: python targets/chichester1608/pairs.py   (prints the table and writes nothing)."""
import collections
runs = [("The partie named", "50 24 16 42 6 46 51 26 17 36 6 34 17 14"),
        ("to have had the Lord", "51 40 36 7 52 26 25 8 15 50 25 18 32 38 46 15"),
        ("Chancellors mony was", "12 24 9 36 12 19 33 32 40 47 48 34 38 37 60 56 8 49"),
        ("his weife", "14 28 48 56 18 29 20 19")]
pairs = []
for text, nums in runs:
    letters = [c for c in text.upper() if c.isalpha()]
    numbers = nums.split()
    assert len(letters) == len(numbers), text
    pairs += list(zip(numbers, letters))
table = collections.defaultdict(collections.Counter)
for n, l in pairs:
    table[int(n)][l] += 1
conflicts = [n for n in table if len(table[n]) > 1]
print(len(pairs), 'pairs;', len(table), 'distinct numbers;', 'conflicting numbers:', sorted(conflicts))
print('positions that fit one table (most frequent letter per number):', sum(max(c.values()) for c in table.values()))
for n in sorted(table):
    print(n, dict(table[n]))
