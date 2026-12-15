# Code 15 and two passages spelling out dict

The second hand uses 15 twenty times. The [original key notes](f207-209/KEY-JUSTIFICATION.tsv)
tentatively give l, possibly the initial of Lesdiguières. [Issue 999](https://github.com/dbourdeau/cyphersolver/issues/999)
and [Beck](https://github.com/dbourdeau/cyphersolver/pull/1015) proposed *dit*.
Two passages give a way to test the proposal without supplying the name
or the word to be inserted. The writer sometimes spells out the word in
the same surroundings. Both spellings include c.

| Coded sites, folio.line.sign | Shared surroundings | Spelled-out group |
|---|---|---|
| 208r.2.14, 208r.14.8, 208v.12.20 | le … esdiguie | [208r.20.19–22](f208r/lines.tsv) `a H z q` |
| 207r.18.8, 207v.18.21 | le … 17 desdigu | [208v.4.26–29](f208v/lines.tsv) `9 H z q` |

Compare [the lower part of the right page, view 216](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)
and [the upper left page, view 217](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item).
The first line of evidence is particularly compact. On 208r.20 the writer
uses 15 before Calignon, then writes *me dict que le dict Esdiguières*.
The two spelled-out words there use K and q respectively for t. On
208v.4 the other d sign precedes the same i, c, t sequence. The comparison
leaves 17 opaque, so it works without assuming *sieur*.

## Reproduce the comparison

Run `python dict_code.py` in this directory. Read the sign columns in
both hands with their separate frozen keys. Keep only single letters,
treat 17 as a token matching itself, and suppress all other two-digit
groups. Search within each sign file across line breaks. For every
two-digit group take two preceding signs and eight following signs.
Skip incomplete or unresolved surroundings. At every offset of every
file try the same surroundings separated by zero to eight spelled-out
letters. The program reads no editorial French.

* Of 63 eligible groups, 16 are second-hand 15. Five match, all with
  *dict*. These are five uses of **two** witnesses, all concerning the
  same man. The other eleven give no match. Four further sites lack
  usable surroundings.
* The first hand supplies one more *dict* match at 161r.6.3 and an
  empty match at 161v.2.32 before *bastilon*. An optional epithet
  can disappear when the name recurs. See the first-hand test below.
* Shortening the right side to six signs admits one additional match,
  16 against *re* at 207v.12.5. Extending it to ten removes the empty
  match. All five second-hand *dict* matches persist.

## Applying the reading

Of the twenty second-hand groups, thirteen follow *le*, four *au* and
one *du*. The remaining two are on [207v](f207v/lines.tsv). On line 18
the next sign Q supplies the e of *sa dicte Altesse*. On line 10 the
two groups in `15 G r 15` give *dict au dict*, the first a reporting
verb and the second referring back to Lesdiguières. The verb also has a
spelled-out parallel in *me dict* on 208r.20.

The edition expands the code consistently as *dict*. The abbreviation
alone cannot distinguish *dit* from *dict* in every instance. The
spelling is editorial. The reading assumes one value throughout this
hand. The [literal replay](f209v/replay.py) still gives the original l,
and its `--proposed` option prints [dict]. This change concerns the
twenty glosses, with no new letters credited to the frozen key.

## Testing 15 in the first hand

Does the text after 15 refer back to something already named? Run
`python dit_repeats.py` here. The [script](dit_repeats.py) joins the
first-hand sign tables in folio order, dropping dividers and masking
grouped numbers and unknown signs. For each two-digit code it finds
the longest run of literal letters immediately following it that
appears anywhere before the code. It prints the last earlier occurrence.
Neither French readings nor word breaks enter the search.

| Minimum letters | After 15 | After other groups |
|---|---:|---:|
| 6 | 7/13 | 5/37 |
| 7 | 7/13 | 4/37 |
| 8 | 5/13 | 2/37 |

At seven letters the matches after 15 are as follows. Locations count
dividers in the original sign column.

| Earlier | After 15 at | Repeated letters |
|---|---|---|
| 158r.5.23 | 158r.8.2 | quirieu |
| 158r.9.3 | 158r.12.8 | chasteaudaulphin |
| 160r.6.22 | 160r.13.25 | seruain |
| 160v.17.1 | 160v.20.10 | gouuernet |
| 160v.20.11 | 161r.5.1 | gouuernetet |
| 160v.16.11 | 161r.6.3 | esdiguieres |
| 161r.26.23 | 161v.2.32 | bastilon |

The two Gouvernet rows are related, and the second includes *et*.
These are descriptive counts. Repetition alone also fits an epithet
like *mesme*. The stronger evidence for *dit* is the exact parallel
*le dict Esdiguières* above, together with the following cases.

* On [158r.11](f158r/lines.tsv), *le sieur de Chastel 15 que vous
  trouvés bon* requires a verb. The two keys both give *que* for B.
  Compare `15 B` here with the spelled verb in `a H z K B` (*dict que*)
  on [208r.20](f208r/lines.tsv). Neither *mesme* nor a title like *sieur* can do both jobs.
* The script separately tries skipping a following 17 or literal e.
  This recovers *de Montpensier* after 15 17 on 158r.13. Compare
  [the first occurrence](sieur.md). On [161r.8](f161r/lines.tsv)
  *le 15 17 de* matches the sequence before Lesdiguières on 207r.18.
  The interrupted name stays open.
* On 158r.24 the skip gives only *compa*. The two readings are
  *compaignie* and *compagnie*. Here Q supplies e after 15, as in
  *sa dicte Altesse* on 207v.18. On 161r.9 the other e sign, 8,
  gives *la dite inteligence*.

Use the editorial spelling *dit* in these twelve places, following
the first-hand draft. The code cannot settle the spelling. On
[160v.14](f160v/README.md), *mon 15 de Revol* lacks both an earlier
literal *Revol* and the 17 of the Montpensier example. Keep the
title conjectural. The literal replay is unchanged.
