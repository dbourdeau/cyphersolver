# Two phrases also written in clear Arabic

Paris, BnF Arabe 2764. Image checks by minimumnz with OpenAI Codex GPT-6,
13 December 2026. [Earlier readings of views 22, 33 and 44](parallels.md)
· [New sign table](witnesses.tsv) · [Replay](witnesses.py)

The earlier trial needed two changes from nun to qaf in the group of
signs labelled *flag*. Both resulting phrases occur in ordinary Arabic
elsewhere in this manuscript. These parallels support the word choices.
They do not resolve how to recognize the letter in isolation.

Earlier run | Common key | With initial qaf | Plain parallel
---|---|---|---
K1.1–10 | نشر بيض نعام | قشر بيض نعام | T, after كندر, “ostrich eggshell”
P1.12–17 | نط اسود | قط اسود | V, after ودم, “black cat”

These are different entries in one copy. The text around the shared
words differs. I located the parallels after proposing both readings.
The comparison uses word forms, ignoring dots on final ha and hamza
on alif. The manuscript does not identify either line as a gloss on
the other.

## T and V

On [view 12, left page at the foot](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f12/698,2670,1720,796/1500,/0/default.jpg)
look at the left end of the penultimate full line for **وقشر بيض نعام**.
On the last line, after the plain word دم, nine signs give the trial
**دجاجه سودا**, “a black hen”. Here is the reasoning.

- The shared key gives د؟ا؟ه سودا. Positions 2 and 4 are similar
  left-facing angles. Both need jim for *dajāja*. The second is thicker.
- The last four signs are *comb pair three plus*. Compare *plus comb
  pair three* in the masculine **اسود** on views 22 and 44. The same
  three signs give s-w-d. The plus for alif moves from the start to the end.
- On [view 95, right page](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f95/2550,510,1630,780/1500,/0/default.jpg)
  the words **دم دجاجه ودم قط اسود** run across a line break. The hen
  is unqualified here. The adjective *black* modifies the cat. This
  supplies a separate example of the noun after the same plain cue.
  The angle assignment remains local until checked outside T.

## Two unfinished runs on view 67

- [A1.12–17](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f67/2520,1290,1550,640/1500,/0/default.jpg).
  The first trial gave ك؟؟ر؟؟. Applying the later values gives ك؟مريم.
  The tall stem with a loop resembles the proposed fa in P2.6. Taking
  it as fa gives **كف مريم**, “Mary’s hand”. [Ibn al-Bayṭār's entry](https://ablibrary.net/book_content/b/10695/99?lang=ar)
  records regional differences in what plant this name denotes. No
  botanical species is assigned here.
- [B2.19 and B3.1–7](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f67/2520,2250,1550,650/1500,/0/default.jpg).
  The ordinary Arabic **وحافر** immediately precedes the lone sign
  at the left edge. Continuing at the right of the next line gives
  ح؟ارا؟؟ب. Reading the loop as mim, the toothed staff as shin and
  the star as ha gives **حمار اشهب**, “a grey donkey”, hence “and the
  hoof of a grey donkey”. Compare the loop with *drop* and the star
  with *fork*. This is the weakest proposal. Three shape assignments
  depend on the noun and adjective fitting together. In particular,
  the stroke called *staff* elsewhere has not consistently read shin.

## Why the view 69 alphabet is only a partial check

In [the table on the facing page of view 69](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f69/690,2680,1650,410/1500,/0/default.jpg),
start at the plus after the pale قلم آخر and count right to left.
One possible division places 22 signs on that line and six more before
the next heading. Under ordinary Arabic alphabetical order the first,
second and eighth signs agree well with alif, ba and dal. But the fifth
at x ≈ 1035 is an undulating figure, unlike the two angles proposed for
jim in T. Position 21 at x ≈ 140 and position 25 on the next line at
x ≈ 1320 also fail to give a clear visual rule for the qaf and nun of
the lists. These positions depend on treating the joined peaks as single
signs. There is no basis here for importing all 28 values by position.

## Reproduce

Run `python -B witnesses.py` here. It checks the repeated signs against
the earlier transcriptions and regenerates the TSV in memory. The
plain Arabic readings and the comparison with view 69 require visual
review. The extra assignments apply only to the displayed runs. For the
numbered view 67 positions see [the original sheet instructions](incense.md).
To make the new comparison sheet locally with Pillow, run the following.
Credit Bibliothèque nationale de France, Gallica.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f12/698,2670,1720,796/1500,/0/default.jpg" -o "$d/T.jpg"
curl -fLsS "$base/f95/2550,510,1630,780/1500,/0/default.jpg" -o "$d/V.jpg"
python -B witnesses.py "$d"
echo "$d/witnesses.png"
```
