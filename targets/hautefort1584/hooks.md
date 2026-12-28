# Two hooks and a possible Ruzé

The first-hand tables use v for two shapes. The v3 key gives i throughout.
I propose **qui** for a low hook with a horizontal lead and **z** for
a long diagonal turning back at its foot. The [inventory](hooks.tsv)
covers every v in the eight first-hand tables. The revised inventory includes the hook at 161v.9
previously transcribed as U. Only the proposed replay applies these readings.

## A name and a dispute

On [158r.17, right](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f164.item)
the steep form ends *seulz*. Eight positions later it appears in
`O r v Q` after `D 5 f 17`, giving *mon [17] Ruze*. The next line
opens with 33 and *parti*. With the earlier proposals for the two
codes I read *[?Monsieur] [?Ruzé] [?est] parti*. The writer reports
a possible summons by the king. Within five lines a boast concerns
a *compaignie* and *les gens des Estastz* (probably *Estats*).

**François Ruzé** is a plausible candidate. A [letter catalogued by
Projet Gordes](https://www.projetgordes.fr/displayLettres%5B1359%5D%5BlettresGordes%5D)
places a lawyer of that name at the Parlement of Dauphiné in Grenoble
in 1574. The [Isère archive inventory, printed p. 11](https://archives.isere.fr/sites/isere-archives-fr/files/inline-files/Serie_B_Tome_2_partie_1.pdf#page=9)
dates the letters for his new fifth presidency to 7 August 1578
and his admission to 23 June 1584. The specific link to the Estates
comes from [*La réception de Cujas au Parlement de Dauphiné*, p. 26](https://univ-droit.fr/docs/recherche/rhfd/revues/part/41660/22-2002p007-032.pdf#page=20).
The Estates’ representative contested the creation of that office
before the royal council. The article’s February ruling and April
admission concern Antoine de Dorne, a separate case.

On that interpretation the *compaignie* could be the court itself.
This remains conjectural. The cipher gives no forename and I have
found no independent record of the journey or summons. Even the
March date of the adjacent letter on 160r cannot simply be assigned
to the [addressed piece](f158-enclosure.md). The archive evidence
supports a candidate without deciding the date or the identity.

## Controls on the reading

The [second hand’s table](f207-209/SIGN-MAP.tsv) already has v for
*qui*. See the four low examples on [208r](f208r/lines.tsv), lines
4, 6, 9 and 12. The [earlier discussion](f161r/README.md) already
suggested *Inquisition* and a possible plural z. Here the same rule
is tried on every occurrence, including the difficult ones.

- Sixteen low hooks precede W, giving *qu’il*. In *si grant peur …
  qu’il [fait] [tout] ce qu’il peut* on 158r.4 the two occurrences
  play different grammatical roles. Compare *long sejour qu’il a
  [fait]* on 160r.8 and *et qu’il fust* on 161r.22.
  The same four signs `Q q v W` occur at 161r.9 (16–19), 161r.22
  (1–4) and across [161v.8–9](f161v/lines.tsv). At 161v.9 the
  level entry and low turn are particularly clear. This gives
  *et qu’il* before *[?leur] soit defendu*.
- Six precede verbs beginning with a, t, c or o. They give *ceux qui
  tiennent*, *qui a la garde*, *rien qui [combatte]*, *ceux qui
  [avoint]*, *qui aura*, and *les raisons qui ont esté remonstrées*.
- The remaining low hook starts 161r.12 inside *l’in|quisition*.
  The word is a useful check because it uses the syllable inside
  a noun. The adjacent *tant est qu’il* has a [parallel on 208r](f161r/README.md#a-spelled-out-counterpart-of-code-33).
- Two steep hooks end *Huguenotz* (161r.11, 161v.5) and two end
  *fauxbourz* (161r.24 and across 161v.1–2). The [regional parallel](fauxbourz.md) has *fauxbours* without g. On
  161r.3 the sign after *veu* is heavy. I see no separate divider before it.
  The [slope comparison](f161r/README.md#the-end-of-veuz) supports *veuz*.
- Two steep forms once taken as dividers end [*promectz* and *extraictz*](f158-enclosure.md#the-endings-of-promectz-and-extraictz).
- The four remaining steep forms are on 158r. The proposed
  *neantmintz* on line 6 becomes *neantmointz* with the Π inserted above the line (29 December 2026). Line 17 gives
  *seulz* and the proposed name. See the [extra hook on line 23](#the-hook-before-the-divider). The plural readings support the
  steep sign’s function more strongly than the exact choice of
  z over s. The name is the only word-internal example in this set.

## The hook before the divider

At the [start of 158r.23](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f164/4800,4770,970,360/max/0/default.jpg)
I previously counted only K between S and the divider. A separate
diagonal descends to the right and curls up, just as it does after K
in [line 6](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f164.item).
Compare the unaccompanied K in *tant* at 21.28. The following divider
on line 23 slopes the other way. Above 4 S K I can make out three
marks consistent with a s t, including a small cross also seen above
the last q on line 22. I see no clear gloss over the extra stroke.

The two lines now give literal *estasti*, proposed *estastz*. The
sequence *estastz* has an extra s compared with *estatz*. Keep
*[?Estats]* as an editorial reading. (Since 29 December 2026 the edition prints *Estastz*, as the signs and the gloss a s t give it.) The hook in *promectz* moves to
23.17. The key and word count are unchanged.

For a check with OpenCV, run `python f158r/ending.py "$d"` from this
directory with the half-size 164.jpg downloaded by hooks.py. Search
the writing area for each rectangular sample by normalized correlation.
After removing the self-match, the two closest peaks for the new sign
are the line 6 hook and the hook ending *promectz* in all three crop
sizes. The line 6 sample returns this sign among its first two hits.
The reverse search from *promectz* misses it in the first three.
These tests reuse the same image and hand-picked centres.

## Reproduction

From the repository root with curl and Pillow available run

~~~sh
d=$(mktemp -d)
python targets/hautefort1584/hooks.py "$d"
python targets/hautefort1584/f161v/replay.py --folio f158r --proposed
~~~

The first command checks all eight literal replays, the editorial
word counts and the two proposed forms. Its text output changes
only the hook values, skipping dividers. Omit the directory to skip
image downloads. In hooks.png the first 34 tiles give the
first-hand signs in page order, labelled by folio, line and sign
position including dividers. The next four tiles show the second-hand examples. The last strip shows the end of 158r.17. Coordinates are
centres in the half-size BnF views. Source gallica.bnf.fr /
Bibliothèque nationale de France, Français 15567 and 15568.

This is a retrospective comparison by minimumnz with OpenAI Codex
GPT-6, using Brice Dudout’s first-hand key after Satoshi Tomokiyo
and the second-hand edition. The readings were visible during the
classification. No blind measurement was rerun.
