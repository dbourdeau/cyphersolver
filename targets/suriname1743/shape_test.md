# Blind shape tests of the two-valued signs (25 Dec 2026)

In this hand some signs carry two key values: y/Y is m or n (1768), r is t or d (inv. 274 scans 214 and 771-773), & is b or s and E is e or c
(1768). A word with such a sign counts only when one value gives a Dutch word. Where both give a word (*met*/*net*, *de*/*te*) the word is a hole.
These tests ask whether the shape of the sign tells the two values apart, judged blind on single-sign crops.

There were two tests. The first failed for both pairs it tested. The second, for y/Y only, was run after the rule was changed openly, with a
plan fixed beforehand, and it passed. 161 words of 1768 are read on its evidence (status `read-shape`; the decisions are in `shape_decisions.tsv`).
The crops are cut from the Nationaal Archief scans and are not included. Nor are the working lists (item keys, maps, sorts, scoring scripts),
which are kept with the working files. All steps were done by AI agents (Claude). No person sorted or scored a crop.

## Test 1: r/v and y/Y, pass mark with a cap on undecided signs (failed)

**Protocol** (written before any crop was made). Pairs: r/v (t or d) and y/Y (m or n). Training signs come from words where only one value gives a
Dutch word. Half of them go, labelled, to a rule-writer; the other half are held back. Test signs are those in the words where both values give a
word: 201 y/Y signs in 1768 and 40 r signs on the inv. 274 pages. Item list sha256 `20a6d449c62a2d1c2763723e7a575938ecdb8904de04bdd0fefb13630f7bfcfc`.
The steps were:
1. Croppers cut every listed sign as a single-sign image, with no word context.
2. A rule-writer sees only the labelled crops and writes a shape rule.
3. A blind sorter gets the rule and all other crops of the pair, shuffled, and gives each a value or "undecided".
4. The held-back signs are scored.

Pass mark, fixed beforehand: at least 90% of decided held-back signs right, at least 85% for each value, and no more than 20% of the held-back
signs undecided.

| pair | held back | decided | right | undecided | result |
|---|---|---|---|---|---|
| r/v (t, d) | 24 | 17 | 17 (t 13/13, d 4/4) | 7 (29%) | fail (undecided cap) |
| y/Y (m, n), run 1 | 40 | 26 | 26 | 14 (35%) | discarded (crops not final) |
| y/Y (m, n), run 2 | 40 | 29 | 29 (n 19/19, m 10/10) | 11 (27.5%) | fail (undecided cap) |

Run 1 of y/Y was discarded before scoring counted. It used crops staged before the second cropper had finished correcting them: 125 of the 241 sort
crops and 18 of the 40 rule crops were not the final crops, and some showed the wrong sign or a cut tail. Run 2 used the final crops, with a new
rule-writer and a new sorter. Under the protocol no test decision of either pair was used, and no word changed.

## Why the rule was changed

Where the sorters decided, both rules were right every time (r/v 17 of 17, y/Y 29 of 29). Both pairs failed only on the cap on undecided signs.
That cap treated abstention as error. Under the counting rule, an undecided sign is simply left a hole and changes no word. The rule was therefore
changed, openly, for a confirmatory test on fresh signs: a sign is used only when it is decided by shape, and an undecided sign stays a hole. The
share of undecided signs is reported but is not a pass criterion.

## Test 2: y/Y, confirmatory (passed)

**Plan** (`run3/PLAN.md`, sha256 `760a9d99bd1075d50e4c4928dba8a3ffe4a8ef4081100410c587fb2f4eaaa83b`, written before any crop was cut):
- Pass mark: at least 95% of decided held-back signs right, at least 90% for each value, and at least 30 decided held-back signs.
- "Decided" means that two new blind sorters agree on the value. They work independently of each other and of all earlier sorters. A disagreement,
  or "undecided" from either, counts as undecided.
- Held-back signs are fresh: none of the signs of test 1 (rule or held-back, runs 1 and 2) is used again. They are 50 m and 50 n, drawn from 1768
  words where only one value gives a Dutch word.
- Test signs are the same 201 signs as before.
- All signs were cropped anew, keeping the whole tail, and held-back and test crops were mixed and shuffled with no word context.
- The sorters get the rule of run 2 unchanged (below).
- A word whose decided value gives no Dutch word stays a hole and is listed as evidence against the test.

Item list sha256 `e3bae1a1ba8f434ea80714e6e8b52cf80ad18cd614011655edb9c518573c363a`.

**Result on the held-back signs** (the scoring script's output):

```
heldback 100 decided 86 undecided 14 accuracy 0.988 {'n': (46, 46), 'm': (39, 40)} PASS
sorter agreement on all crops 285 / 301
test decisions Counter({'m': 99, 'n': 89, 'undecided': 13})
```

Of the 100 held-back signs, 86 were decided and 85 were right (98.8%): n 46 of 46, m 39 of 40. 14 were undecided. Each sorter alone: A 87 right,
1 wrong, 12 undecided; B 89 right, 2 wrong, 9 undecided. The one decided error is an m that both sorters took as n. **Pass.**

Of the 201 test signs, 188 were decided (99 m, 89 n) and 13 stay undecided.

**Applied to the 194 two-valued words of 1768:**

| | words |
|---|---|
| read by sign shape (`read-shape`, counted): every tested y/Y sign of the word decided | 161 |
| the one sorted sign is undecided (hole) | 8 |
| one sign decided, the other undecided (hole): *man* twice, *neemen* three times | 5 |
| joined words whose y/Y sign was never cropped (hole): *kosten+en*, *maar+moet*, *maar+met*, *eevenmaatige+magt*, *alle+maanden* | 5 |
| resting on & (b/s), not testable (hole) | 9 |
| against the test: the decided value gives no word (hole) | 1 |
| against the test: the decided value gives a word the sentence excludes (hole) | 5 |

**Evidence against the test.** Six words go against it, and they are holes:
- 0143L L23 word 1, `Y33Y3`: both signs decided n, giving *neene*, which is no word. *meene* or *neeme* was wanted. This is the case the plan names.
- Five words where the decided value gives a Dutch word that the sentence excludes. The plan did not provide for these; they were found when the
  translation was brought into line with the new readings:
  - 0139L L07 word 4, *net* in "een vyand net syne scheepen" (*met*, with, wanted);
  - 0143R L12 word 6 and 0143R L16 word 4, *neer* in "niet neer als driehondert ... man" (*meer*, no more than);
  - 0144R L01 word 0, *neer* in "selden neer als twee hondert tonnen" (*meer*);
  - 0143L L19 word 0, *soonen* where *soo men* (if one) is wanted, as in the same phrase at L29, which the shapes decide as *soomen*.

  They are not read toward the sense. They are left holes. Counted as the plan's letter allows, they would make 1768 3444 of 3581 (0.962) and the
  five documents 4378 of 4608 (0.950). The count uses the stricter figure: 1768 3439 of 3581 (0.960), all five 4373 of 4608 (0.949).

All six, and the one held-back error, are an m taken as n. The sorters' errors lean one way, and that is how they should be read.

**`shape_decisions.tsv`** lists the 201 test signs: ref, word (0-based in the line, as in `1768_words.tsv`), position of the sign in the word
(1-based, as `decode.py` counts signs; a braced {Y/y} is one sign), the sign and the decision (m, n or undecided). `count.py --check` requires every
`read-shape` word to be the key's output with its y/Y signs fixed as decided. It also requires that every y/Y sign listed for the word is decided (a word with an undecided sign
stays a hole, even where its other sign is decided and excludes one word of the pair), and decisions that exclude a value the word had before. A y/Y sign that was not a test sign (where only one value gives a word) is settled as in `read-merged`.

## Not confirmed or not testable

- **r/v (t/d)**, inv. 274 scans 214 and 771-773. The pages supply 14 d-signs in words where only d gives a word, and all 14 were used in test 1.
  There are no fresh d-signs for a confirmatory test, so the pair stays as it was: its 21 two-valued words stay holes.
- **& (b/s) and E (e/c)**, 1768. Among words where the key and the Dutch leave one value, & gives s 40 times and b once, and E gives c 18 times and
  e once. There are too few examples of one value to learn or test a shape split, so their words stay holes.

The limit on these words, and on the 18 y/Y words without a decided sign and the 6 contrary ones, is the writer's hand: these scans do not separate the values. Only a
clear copy of the text would settle them, and none is known.

## The y/Y rule (run 2, used unchanged in test 2)

Written from 20 m and 20 n crops only, by eye on contact sheets. Find the body (the small u- or v-like head) and its left arm, and follow the tail
down from the right arm to where it ends.
- **m**: the tail is long, about two body heights or more, and sweeps down to the left. It ends well to the left of the left arm, at least about
  one body-width beyond it, and often runs off the crop. Usually it is a thin curve that flattens towards horizontal.
- **n**: the tail is a short, nearly straight stroke, vertical or slanting a little. It ends below the body, at or to the right of the left arm,
  about 1.5 body heights long or less, and never curves back to horizontal.
- **Undecided** when the tail is cut by the crop edge, a mask hole, a blot or a join before its end can be seen; when it ends 0 to about half a
  body-width left of the left arm; or when a mark at the bottom could belong to the tail or to a neighbouring letter.
- The marks above the sign (two dots, one dot, a bar, both, or none) occur on both values and do not separate them.

## The r/v rule (test 1)

Written from 18 t and 7 d crops only, by eye on contact sheets and enlarged copies. The sign is a "7"- or "2"-shaped left element with a long
descender, from which a thin hairline rises to the upper right and ends in a terminal. The rule rests on that terminal:
- **d**: a small eye. The stroke rises, turns back left or down to make a c- or e-shaped loop with a visible hole, and usually leaves to the right.
- **t**: open and moving rightward (a wave, a hump or curl that comes down on the right without turning back, a detached tick), or no terminal.
- **Undecided**: a solid knot, blob, wedge or dot with no visible hole and no clear turn-back.

On its own crops the rule decided 18 of 25, all right. Its limits, as the rule-writer noted: few d crops (7), and the long rightward wave of many t
crops may be a link to the next sign rather than part of this one.
