# Two crescent forms and three crossed stems

The [opening on 160r](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f166.item)
refers in clear to the other *chiffre*. Across lines 1–2 of
[161r](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item),
*par l’autre chi|[C2]re* gives a second reference. I read the
large crescent C2 as f and the small crescent c as l. This extends
the [earlier f proposal](f161v/README.md) and the [second hand’s l
value](f207-209/SIGN-MAP.tsv) to all seven first-hand occurrences.
The original first-hand key gives c for c and leaves C2 open.

## What distinguishes them

The four small signs are plain curves open to the right. The larger
forms have a second inward turn or mark near the head. On 161r.16
this is little more than a fleck, so size and context matter there.
Compare *il leur escrit* at 160v.6 with *de leur parti* on
[208r.10](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item).
The two hands give the same short stroke at the beginning of *leur*,
then use different e and r signs.

| Folio, line and sign | With the v3 key except at the gap | Reading |
| --- | --- | --- |
| 158r.15.12 | c_air | clair |
| 158r.18.8 | i_ | il |
| 158v.6.18 | _e | le |
| 160v.6.10 | _eur | leur |
| 161r.2.1 | chi_re | chifre |
| 161r.16.14 | forti_ications | fortifications |
| 161v.9.16 | de_endu | defendu |

Using the project French word list, one letter must fill all four
small gaps. *Chair* also fits the first frame alone, but only l
fits all four. For the three large signs I tested a common sequence
of one or two letters. The first admits *chifre*, *chiffre* and
*chimere*. The last admits *defendu*, *deffendu*, *dependu* and
*descendu*. The middle admits only *fortifications*, so only f
works in all three. This result depends on the boundaries already
chosen and on the lexicon's coverage. I use single f in the cipher
reading. The clear text shows that the writer also used double f.
The test cannot distinguish an invariant letter from a sign for
both spellings.

## Three changes to the literal transcription

The right-hand page of [view 167](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item)
has a short bar crossing the descending stroke in three places
previously labelled q. Under the unchanged key, barred Q gives e
and plain q gives t. Compare the adjacent pair in *-ctement* at
4.8–9 or *et* at 5.12–13.

| Position | Previous | Revised |
| --- | --- | --- |
| 2.19 | dernitre | derniere |
| 4.21 | qutrele | querele |
| 6.2 | lt [15] Esdiguieres | le [15] Esdiguieres |

The other letter has *la q|uerele* across [208v.10–11](f208v/decryption.tsv)
in its account of the same two men. The [earlier passes](f161/read2.txt)
and blind results remain as filed. For f2 at 2.22 see the [later comparison](fois.md). Code 15 remains provisional.

## Reproduce

Run from the repository root with curl and Pillow available.

~~~sh
d=$(mktemp -d)
python targets/hautefort1584/crescents.py "$d"
python targets/hautefort1584/hooks.py
~~~

The first program lists the lexical matches and checks the two
parallel passages. Omit the directory to skip downloads. In
crescents.png the first four details show the plain form, then
the second-hand comparison and all three C2 signs. The strips
show 160v.6, 208r.10 and the clear words on 160r. In bars.png
each row gives all q and Q signs from one line, in order, for the
first six lines of 161r. Labels count dividers. The second program
checks all eight literal replays and word counts. Only the proposed
replay expands the two crescents.

Retrospective comparison by minimumnz with OpenAI Codex GPT-6 using
Brice Dudout’s first-hand key after Satoshi Tomokiyo and the project’s
second-hand edition. Image source gallica.bnf.fr / Bibliothèque
nationale de France, Français 15567 and 15568.
