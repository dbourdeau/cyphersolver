# Three cross-checks on the ingredient alphabet

Paris, BnF Arabe 2764. Comparison by minimumnz with OpenAI Codex GPT-6,
13 December 2026. This extends the [incense](incense.md) and
[resin](resins.md) trials to four lists on three more views. It covers
85 sign positions. Some have faint letters above or below. The words
below are readings of the historical text, with gaps and doubts marked.

[Positions and proposed values](parallels.tsv) · [Replay](parallels.py)

## A word split between lines

At [view 33](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f33/2560,2160,1650,1160/1500,/0/default.jpg)
the last two signs of K2 and the first three of K3 form one group.
At [view 44](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f44/800,2650,1610,445/1500,/0/default.jpg)
the same group falls entirely on one line. Both read naturally as خنزير
after different nouns. There is a second boundary in the opposite
direction. L1 ends after the first letter of أسود, which appears intact on
[view 22](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f22/805,1300,1660,640/1500,/0/default.jpg).

Reading | Right-to-left sign labels | Positions
---|---|---
شعر (hair) | brush scoop pin | K2.1–3, K2.8–10, P1.9–11
خنزير (pig) | bolt flag wedge curl pin | K2.11–12 + K3.1–3, L1.4–8
اسود (black) | plus comb pair three | L1.15 + L2.1–3, P1.14–17
لبان (frankincense) | arch box plus flag | K1.16–19, K3.5–8

These are exact matches of the manual labels. The drawings differ in
detail. Compare the thin angular ya at K3.2 with the darker L1.7.
The signs for *hair* also explain why the last word of E4 in the
[previous trial](resins.tsv) is worth retaining as *asad* (lion).
K2.4–6 gives the same plus, comb and 3-like sign after *hair*.
This does not settle the preceding word of E4.

## Proposed readings of the sign runs

- **K1** [قشر؟] بيض نعام ومقل ولبان — “[Shell of?] ostrich eggs,
  bdellium and frankincense.” The three-sign *muql* at 12–14 repeats
  the opening of I1.2–4 without the colour adjective. The reading of
  6 as dad depends on the proposed word for eggs.
- **K2–3** شعر أسد وشعر خنزير ولبان دكر — “Lion hair, pig hair and
  male frankincense.” The final three groups match H1.14–16. K2.11
  is the proposed kha, K2.12 the nun, followed by zay, ya and ra on K3.
- **L1–2** شحم خنزير ودم عبد أسود — “Pig fat and blood of a Black
  enslaved man.” This disturbing passage is a reading of the list.
  It provides no evidence that the act occurred. The word for blood
  at 10–11 is enciphered. Compare the same word written openly in P.
- **P1–2** بزهر كتان وشعر [قط؟] أسود ودم […] ودم عصفور —
  “With flax flowers and hair of a black [cat?], blood of […]
  and blood of a sparrow.” The conjunction after P1.8 and the two
  occurrences of *wa-dam* are plain Arabic and are supplied here from
  the image. The mechanical شام at P2.1–3 is unresolved. Reading the
  isolated tall sign at P2.6 as fa gives the bird name. The ta of *kattān*
  and emphatic ta of *qiṭṭ* each rest on a single occurrence here.

## Where the key still fails

The shared trial gives **نشر** at K1.1–3. Taking the first sign as qaf
gives **قشر**, a better fit before *ostrich eggs*. Similarly P1.12–13
gives نط before *black*, or قط if 12 is qaf. Those are the only two
changes to *flag* in this trial. Its other six occurrences retain nun.
I cannot separate these letters reliably by the shape of the top hook
or the length of the cross stroke. Neither reading should be used as
independent proof of such a rule.

The other two changes both concern *bolt*. Reading it as ha (ح) in
شحم but kha (خ) in خنزير makes L1 internally coherent and agrees with
K2–3. The cases stand only two positions apart on L1. The new general
values also need review, particularly *brush* for shin versus *comb*
for sin and *scoop* for ayn versus the ghayn proposed at G1.13.
The common column incorporates suggested values from this comparison.
Only the prior column uses the earlier global tables alone.

## Reproduce

Run `python -B parallels.py` here. It compares the labels before checking
selected readings, reports the competing assignments and rebuilds the
saved TSV in memory. The check verifies the transcription's internal
relationships. It cannot validate letter assignments chosen in context.
Indices count signs only. A slash in the input marks intervening prose.

For a numbered sheet, run these commands with Pillow installed. Inspect
the originals alongside it for faint Arabic letters. Image credit
Bibliothèque nationale de France, Gallica.

```sh
d=$(mktemp -d)
base=https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829
curl -fLsS "$base/f33/2560,2160,1650,1160/1500,/0/default.jpg" -o "$d/K.jpg"
curl -fLsS "$base/f44/800,2650,1610,445/1500,/0/default.jpg" -o "$d/L.jpg"
curl -fLsS "$base/f22/805,1300,1660,640/1500,/0/default.jpg" -o "$d/P.jpg"
python -B parallels.py "$d"
echo "$d/parallels.png"
```
