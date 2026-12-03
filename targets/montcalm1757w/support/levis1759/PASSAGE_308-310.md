# Lévis to Berryer, 10 Nov 1759: the cipher passage the interlinear French does not render

Copy p. 308 line 13 group 4 to p. 310 line 5 group 2 (LAC transcript of ANOM COL F3 15, reel C-10523, frames
0346-0349): 200 figure groups. Status: decoded in part; two readings, neither settled.

## What was found

- On these lines the French written under the figures in the LAC copy is not their content. With the 1757 code W
  index the figures decode to a passage on Vaudreuil: 159 of the 200 groups have a 1757 value, 177 with the additions
  in `key/W_v2_levis1759.tsv`. The French under them is the next part of the letterbook text ("en attendant les
  secours qu'il plaira à Sa Majesté de nous envoyer ... Je compte être bien secondé par M. de Bourlamaque ...").
  The groups just before (308.13 groups 1-3, "-nt avec M. de Vaudreuil") and just after (310.5 from group 3, "je
  ferai certainement tous mes efforts pour soutenir cet hiver ...") are letterbook text.
- The original agrees. In the ANOM viewer, F3 15 image 645 of 653 (Lévis's despatch, original page 373), seen in
  Chrome on 3 Dec 2026 at screen resolution, the clerk's interlinear French above the figure lines of this passage
  reads "de cette malheureuse colonie en / attendant les secours qu'il plaira / à S. M. de nous envoyer / dans les
  1ers jours de may / je compte être bien secondé par ...". So the interlinear French renders the clear despatch,
  not these figures. Whether the ministry deciphered them elsewhere (a separate sheet, another copy) was not
  checked. The figures on the original were not read group by group at that resolution.
- Casgrain, *Lettres du chevalier de Lévis* (1889), pp. 244-245, prints the letterbook text (to Belle-Isle, 1 Nov
  1759, "Semblable lettre à M. Berryer"), which goes straight from "conjointement avec M. de Vaudreuil" to "pour
  soutenir cet hiver". Phrase searches of the OCR of Casgrain I-XII and of NYCD X found none of the decoded phrases
  (3 Dec 2026). That is a search of OCR, not proof that the passage was never printed.

## Decode (results/passage_308-310_decode.txt, lines 308.13-310.5)

Groups in brackets have no value; a degree sign marks a value that is not in the 1757 index (Lévis 1759 additions
or the 1756-58 sibling values). Values are syllables, letters or words, as the code has them.

```
308 13 nt° avec mdevaudreuil je fer y de mon
308 14 mieux en me [668]° se nt di fe
308 15 ra ment a cet [875]° pour ne pas°
308 16 tous m° be r dans cet [268]° jai
309  1 toujours ete tre° bien avec luy e fer
309  2 y tous mon possible° pour que cela° con ti
309  3 nu e [?23]° par la [7?7]° que jo [607]°
309  4 pe je ne puis° mon se i [823]° ne
309  5 ur° me dis [248]° er de vous fer [815]°
309  6 tre° le [860]° ac te re du gouvernement° eurs
309  7 avec qui jai [409]° ces intention° s sont° bon
309  8 ne s [520]° [381]° es t sans ta le
309  9 ns pour la guerre° sans [411]° te pour
309 10 le [99]° ment e t peu de port e
309 11 dans les pri t vous [216]° chemin par
309 12 la comme bi en il est difficile riviere
309 13 bi en [42]° er les [423]° mais il
309 14 ni a deffendre que je ne nous° ce
309 15 au mon de pour le port r a
309 16 a gi° r pour le bien colonie° es
310  1 t jo se [141]° que vous vous [224]°
310  2 s bien repon au roy pour moi riviere
310  3 la [224]° u re de [280]° intention° s e
310  4 t de mon [479]° pour le bien de
310  5 sont° ser° je fer y [522]° [255]° ent
```

## Two readings

Reading 1 was made by the agent that built the package. Reading 2 (`BLIND_READING_2.md`) was made by a second AI agent
from the decode alone, before it saw reading 1. Words in braces or brackets are supplied.

Reading 1:
> ... avec M. de Vaudreuil. Je ferai de mon mieux en me {conformant à ses} sentiments, différemment à cet {égard},
> pour ne pas ... J'ai toujours été très bien avec lui, et ferai tout mon possible pour que cela continue ... Je ne
> puis, Monseigneur, me dis{simul}er de vous faire {connaî}tre le {..} caractère du gouverneur, avec qui j'ai {..} :
> ses intentions sont bonnes, {mais il} est sans talents pour la guerre, sans {ferme}té pour le {comman}dement, et
> peu de portée dans les {..} ... il est difficile ... il n'y a {rien à} défendre que je ne {fasse} au monde pour le
> porter à agir pour le bien de la colonie. J'ose {espérer} que vous vous {..} bien {de moi}; je réponds au roi pour
> moi de {la droiture de} mes intentions et de mon {zèle} pour le bien de {son service}.

Reading 2:
> ... avec M. de Vaudreuil, je ferai de mon mieux en me [conduisant] différemment à cet [égard] pour ne pas tomber
> dans cet [inconvénient]. J'ai toujours été très bien avec lui et ferai tout mon possible pour que cela continue
> [encore] par la [place] que j'occupe. Je ne puis, Monseigneur, me dis[pens]er de vous faire [connaî]tre le
> [car]actère du gouverneur avec qui j'ai [affaire]. Ses intentions sont bonnes, [mais il] est sans talents pour la
> guerre, sans [fermeté] pour le [gouverne]ment, et peu de portée dans l'esprit. Vous [jugerez] [aisément] par là
> combien il est difficile [de] bien [ménag]er les [esprits]; mais il n'y a [rien] que je ne [fasse] au monde pour le
> porter à agir pour le bien [de la] colonie. Et j'ose [espérer] que vous [voudrez] bien répon[dre] au roi pour moi
> [de] la [droit]ure de [mes] intentions et de mon [zèle] pour le bien du [service] ...

**Where they agree, and the groups spell it** (values in the decode, no supplied word): "j'ai toujours été très bien
avec luy et ferai tout mon possible pour que cela conti-nue"; "je ne puis, Monseigneur"; "... ac-te-re du
gouvern..."; "ses intention-s sont bon-nes"; "sans ta-le-ns pour la guerre"; "peu de port-ée"; "combien il est
difficile"; "pour le port-er à a-gi-r pour le bien [de la] colonie"; "j'o-se ... que vous ... bien répon... au roy pour
moi"; "... intention-s et de mon ... pour le bien de". So the core of the passage, Lévis's account of Vaudreuil
(good relations, good intentions, no talent for war, little reach), rests on valued groups in both readings.

**Where they differ, or both guess:** "conformant à ses sentiments" against "conduisant" (the groups give only "se
nt"); "tomber" (to-m-be-r, reading 2) against a gap; "par la place que j'occupe" (reading 2; it needs 737 = "place"
at 309.3.6, which reader B read and reader A read as 757; marked uncertain); "dissimuler" against "dispenser" (only
"me dispenser de vous faire connaître" is idiomatic with "de"; reading 2 is the better one); "caractère" with [860] as
"car" (reading 2; 860 aligns with "r" after "ca" at 316.8.5); "dans l'esprit" (les-pri-t, reading 2); "par là
combien ... bien ménager les esprits" (reading 2, spelled in part by "par la comme bi en" and "bi en [42] er les");
"je réponds" against "voudrez bien répondre" (the groups give "repon" with no "je"; reading 2 needs fewer supplied
words). Every supplied word is a guess, in particular "mais il", "fermeté" (411 is in conflict: "fer" here, "ferme"
in May 1758), "commandement"/"gouvernement", "rien", "fasse", "espérer", "droiture", "zèle", "service".

## Weak points

- Two readings by AI agents, both from the same decode; no person has read the passage.
- 23 of the 200 groups have no value. "riviere" (309.12 and 310.2), "chemin" (309.11) and "deffendre" (309.14) are
  1757 values that make no sense here, so either the values differ in Lévis's use or the readings of those
  stretches are wrong.
- 309.6 "gouvernement eurs": 85 = "gouvernement" has several witnesses (here, p. 312, and the 9 Sep 1758 sibling); both
  readings take "gouverneur", which the groups do not spell.
- 224 has two anchored occurrences elsewhere in the letter that disagree ("droitu" at 308.6.5, in "la droiture de ses
  intentions", and "droit" at 314.16.3, in "il faudroit"), so it is unsettled; both support "droit-" weakly at 310.3.
  216 and 141 align, unanchored, with "juge..." (316.11.4) and "espérer" (307.8.4): weak evidence only.
- The figures were settled from two blind transcriptions of the LAC copy (see NOTES, "Transcription doubts"). The
  original was seen only at screen resolution.
