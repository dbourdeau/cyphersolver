# The fork in *atendu* and *rabate*

The two occurrences in [view 217](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item)
are on facing pages. The sign has a long tail turning left under the
line and two short arms at the top. In the same line on the left page
the similar sign Z closes at the top in *propos*.

| Position | Signs | Literal with the fork left open |
|---|---|---|
| [208v.18.23](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f217/3300,4650,560,310/max/0/default.jpg) | 4 fork 8 f a r | a…endu |
| [209r.18.5](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f217/5730,3540,1030,340/max/0/default.jpg) | O 4 6 G fork 8 O H Q L | raba…e rien |

The left page gives a reason for withholding a report. The right page
expresses fear that the prince will give up nothing. Both contexts admit
t or tt. We print *atendu* and *rabate*, using the single consonant in
both places. The spelling of [*rabatre* in Nicot](https://fr.wikisource.org/wiki/Page%3AThresor_de_la_langue_francoyse_-_1606_-_1_-_Nicot.djvu/536)
supports this convention. The proposed replay prints [t]. The literal
replay preserves [fork].

## Checking the words independently

Run this from the target directory with the [five OCR files](../mais.md#reproduction)
in the same temporary folder as for the *mais* comparison.

```sh
python - "$folder" <<'PY'
from pathlib import Path
import gzip, json, re, sys
from code_context import BASE, KEYS, streams

rows = [(loc, s) for hand, loc, s in streams() if hand == 1]
for i, (loc, sign) in enumerate(rows):
    if sign == "fork":
        print(loc, "".join(KEYS[1].get(s, "?") for _, s in rows[i-4:i+6]))
root = BASE.parents[1] / "lang"
with gzip.open(root / "lexicons/fr.json.gz", "rt") as f:
    words = json.load(f)
for pattern in ("a.{1,2}endu", "raba.{1,2}e", "mes.ement"):
    print(pattern, [w for w in words if re.fullmatch(pattern, w)])
for name in json.loads((root / "sources.json").read_text())["fr-henri4"]["ia"]:
    text = (Path(sys.argv[1]) / (name + "_djvu.txt")).read_text().lower()
    print(name, re.findall(r"\ba[a-z]{1,2}endu\s+mes[a-z]ement\b", text))
PY
```

The lexicon returns only *atendu* and *attendu* for the first pattern.
The second yields nothing, so the dictionary and syntax matter for
*rabate*. The third yields only *mesmement*. In the OCR of Henri IV’s
correspondence, *attendu mesmement* occurs twice in volume IV and once
in V. All three continue with *que*, whereas Hautefort follows with a
noun phrase. The comparison supports the collocation alone.

Keep *[?mesmement]*. At the line break the proposed replay gives
*me|seement*. The second sign on 19 has the faint diagonal of an 8,
unlike the loop at 19.4 with its dark terminal point. Compare the
[local forms](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f217/1220,4810,580,245/max/0/default.jpg)
and the [other hand’s candidate on 161r.17](../middle-leaves.md).
The word needs a change of e to m at 19.2. The lexicon cannot supply
a missing pen stroke.
