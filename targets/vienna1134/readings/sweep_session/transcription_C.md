# Cod. 1134, fols. 88v-89v: Marian texts (pass C)

Method. Each page was dewarped (crops_C/dewarp.py: column shifts so that lines run level, needed because
of the gutter curl) and cut into line strips at 1.6x (crops_C/mk.py, files p186_lNN.png etc.), with 1.9-2.6x
zooms of hard spots (crops_C/z*.png, zz*.png, r*.png). Line numbers count from the top of the page; y is the
line centre at x≈500 in the 3000-px image.

Diplomatic text is given as a transliteration of the cipher glyphs with the key values (glyphs_B.md plus the
corrections below), keeping the scribe's abbreviations: `~` = macron/tilde (m/n), `9` = con-/com-, `⁹` = -us,
`ʮ` = Tironian et, `p̄` = pre/per/pro (bar through or over p), `(ir)` = the dot-over-u sign for "uir-".
In the reading, `{x}` = a letter (or word) filled in from the crib and not checked in the glyphs (illegible,
crowded or ambiguous). Letters outside braces were seen and fit the crib.

## Glyph notes from this pass (hand 2)

- s: a tall stem with a large flag, like f. **One form only in hand 2**: the same flagged stem stands at word
  end ("vas" x4, "honoris", "celestis", "caritatis", "castitatis", "pietatis", "patris", "matris") and inside
  words ("spinis", "castitatis", "sapientie", "stella"). No Y-like final s was seen in hand 2 (asked after the
  other reader found two s forms in hand 1).
- e and d are both bowls with a tall stroke and are hard to tell apart in hand 2; the crib decides.
  e is also the "a-looking" bowl (the earlier pass read "caritatis" where the glyphs give c-e-l-e-s-t-i-s).
- a is the "z/2" glyph throughout; l is a thinner tall stroke with a small hook; i is the colon ":".
- h at word start is a "b/ɧ"-like glyph ("habens", "hostium", "hominum"), distinct from g (the "8").
- x is a "k/ꝁ"-like glyph ("excisum", "ex", "mediatrix").
- Capitals seen: E (ladder shape, "Ebur"), P (barred, "Porta", "Pietatis"), T ("Tu" x5), R ("Ramus"),
  S (a wide flagged form, "Salue", "Sed", "Sol"), L (flagged, "Laude", "Laus", "Lux"), C ("Cinamomi"), M, N.
- A gap is left before "[A]ue uirgo" (88v l. 32): probably an initial never filled in.

## Page 186: fol. 88v (lines 9-40)

### Source identified

Lines 9-32 are the whole of Adam of St Victor's sequence **"Salve mater salvatoris"** (AH 54, no. 245;
Chevalier RH 17910), all twelve stanzas plus the final double stanza and "Amen", with one change of order:
the second half of the "Palma" stanza ("Laus humani generis, virtutum pre ceteris habens privilegia") is written
before its first half ("Palma prefers singularem, nec in terris habens parem, nec in celi curia").
This replaces the earlier pass's guesses "vas puritatis", "vas electionis", "mater salvatoris(?)" placed after
"vas electum": the glyphs give the sequence text ("vas celestis gratie", "ab eterno vas provisum", "vas insigne,
vas excisum").

Lines 32-39: a rhymed Marian salutation (Aue ... laude digna / Aue pia et benigna / Aue plena gratia / Salue mater
pietatis / ... castitatis / ... stella / ... templum dei ...). Not identified; read in part.

Line 40 (last): the antiphon **"Ramus florens et onustus, rubus ardens non combustus, matrem signat virginem"**
(continued on 89r l. 1: "Que intacta concepisti ...").

### Line by line

l. 9 (y≈1000), second half, after the last charm's `℞.`:
  dipl. `ʃalue ma(t)ʃ̃ ʃalua-` (first glyph read by the earlier pass as `z`; its top flag makes it the capital S form)
  reading: **S{a}lue mat{er} salua-**
l. 10 (y≈1088):
  dipl. `toris. uas electū uas honoris. uas celestis gr̃e. Ab eterno uas p-`  (`ꝺϭυꝍ` = et(er)no, abbreviated)
  reading: -toris. Vas electum, vas honoris, vas celestis gr{ati}e. Ab et{er}no vas p-
l. 11 (y≈1172):
  dipl. `uisū. uas i(n)signe uas excisū. manu sapi~tie. Salue ub(er)i sac̃ parens. Flos`
  reading: -ro{vi}sum, vas insigne, vas excisum manu sapi{en}tie. Salve verbi sac{r}a parens. Flos
l. 12 (y≈1254):
  dipl. `de spinis spina carēs. Flos spineti gl'ia. Nos spinetū nos pc̃ti spina`
  reading: de spinis spina carens, flos spineti gl{or}ia. Nos spinetum, nos p{e}c{ca}ti spina
l. 13 (y≈1344):
  dipl. `sum⁹ cruetati. Sed tu spine nescia. Porta clausa fons hortorū. cella cu-`
  reading: sumus cruentati, sed tu spine nescia. Porta clausa, fons hortorum, cella cu-
  (the n of "cruentati" not seen; "hortorum" h is the b-like glyph)
l. 14 (y≈1433):
  dipl. `stos ūguētorū. cella pigmētaria. Cinamomi calamū. mirrā [...]`
  reading: -stos unguentorum, cella pigmentaria. Cinamomi calamum, mirram, {tus}
l. 15 (y≈1517):
  dipl. `ʮ balsamū. superas fragrātia. Salue dec⁹ u(ir)ginū. mediatrix hoīū. salu-`
  reading: et balsamum superas fragrantia. Salve decus virginum, mediatrix hominum, salu-
l. 16 (y≈1598):
  dipl. `tis puerpera. Mirt⁹ tēpantie. rosa patientie. Nard⁹ odorifera. Tu 9uall-`
  reading: -tis puerpera, mirtus temp{er}antie, rosa patientie, nardus odorifera. Tu convall-
l. 17 (y≈1693):
  dipl. `is humil̄. terra ō arabilis. q̃ fructū parturiit. Flos campi. 9ualliū. s:gulare lili-`
  reading: -is humil{is}, terra n{on} arabilis, que fructum parturiit. Flos campi, convallium singulare lili-
l. 18 (y≈1780):
  dipl. `ū. Xp̄c ex te p(ro)diit. Tu celestis paradis⁹. libanusq̃ ō incis⁹. uaporās dul-`
  reading: -um, Christus ex te prodiit. Tu celestis paradisus, libanusque non incisus, vaporans dul-
l. 19 (y≈1872):
  dipl. `cedinē. Tu candoris ʮ decoris. tu dulcoris ʮ odoris. habēs ple-`
  reading: -cedinem. Tu candoris et decoris, tu dulcoris et odoris habens ple-
l. 20 (y≈1960):
  dipl. `nitudinē. Tu es thron⁹ salomonis. cui null⁹ par i(n) thronis. arte uel materia.`
  reading: -nitudinem. Tu es thronus Salomonis, cui nullus par in thronis arte vel materia.
  ("es thronus" is crowded: {es} {thr}onus)
l. 21 (y≈2047):
  dipl. `Ebur candens castitatis. aurū fuluū caritatis. p̄signāt mist(er)i-`
  reading: Ebur candens castitatis, aurum fulvum caritatis presignant mist{e}ri-
l. 22 (y≈2125):
  dipl. `a. Laus hu(m)ani g(e)n(er)is. uirtutū p̄ ceteris habēs priuilegia. Palma p̄-`
  reading: -a. Laus humani generis, virtutum pre ceteris habens privilegia. Palma pre-
l. 23 (y≈2200):
  dipl. `fers singularē. ñ :(n) t(er)ris habēs parē. ñ :(n) celi curia. Sol luna lucidior ʮ`
  reading: -fers singularem, nec in terris habens parem, nec in celi curia. Sol luna lucidior et
  ("prefers singularem" crowded and partly smudged: {pre}fers {sin}gularem)
l. 24 (y≈2283):
  dipl. `luna siderib⁹. sic maria dignior. creaturis oīb⁹. Lux eclipsim ne-`
  reading: luna sideribus, sic Maria dignior creaturis omnibus. Lux eclipsim ne-
l. 25 (y≈2363):
  dipl. `sciens u(ir)ginis ÷ castitas. ardor indeficiēs. immortalis caritas. Salue`
  reading: -sciens virginis est castitas, ardor indeficiens immortalis caritas. Salve
l. 26 (y≈2442):
  dipl. `mat̃ pietatis. ʮ toti⁹ trinitatis. nobile tricliniū. u(er)bi tm̄ incarnati.`
  reading: mater pietatis et totius trinitatis nobile triclinium, verbi tamen incarnati
l. 27 (y≈2524):
  dipl. `speciale maiestati. p̄parans hospitiū. O maria stella maris. dig-`
  reading: speciale maiestati preparans hospitium. O Maria, stella maris, dig-
l. 28 (y≈2600):
  dipl. `nitate singularis. sup̄ omnes ordinaris. ordines celestiū. In sup(re)mo sita po-`
  reading: -nitate singularis, super omnes ordinaris ordines celestium. In supremo sita po-
l. 29 (y≈2689):
  dipl. `li. nos 9mēda tue p(ro)li. ne t(er)rores siue doli. nos supplātēt hostiū. In`
  reading: -li nos commenda tue proli, ne terrores sive doli nos supplantent hostium. In
l. 30 (y≈2762):
  dipl. `p(ro)cinctu 9stituti. te tuēte sim⁹ tuti. p(er)uicacis ʮ u(er)suti. tue cedat uis`
  reading: procinctu constituti te tuente simus tuti; pervicacis et versuti tue cedat vis
l. 31 (y≈2835):
  dipl. `uirtuti. dolus p(ro)uidētie. Ihū u(er)bū summi patris. serua seruos tue matris.`
  reading: virtuti, dolus providentie. Iesu, verbum summi patris, serva servos tue matris,
l. 32 (y≈2903):
  dipl. `solue reos [ʃ]alua gratis. ʮ nos tue claritatis. 9figura gl'ie. amē.  [gap] ue u(ir)go`
  reading: solve reos, salva gratis, et nos tue claritatis configura glorie. Amen. ‖ {A}ue virgo
  -- end of "Salve mater salvatoris" --
l. 33 (y≈2983):
  dipl. `Laude digna. Aue pia ʮ benigna. Aue plena gr̃a. [S]alue ma-`
  reading: laude digna. Ave pia et benigna. Ave plena gratia. {Salve} ma-
l. 34 (y≈3042):
  dipl. `t(er) pietatis. Flos ʮ od[o]r castitatis. u(ir)go [ʃ]ola fil:a. Reg:na cel: ... `
  reading (tentative): -ter pietatis. Flos et od{o}r castitatis. Virgo sol{a} fili{a}(?). Regina cel{i}(?) ...
l. 35 (y≈3137):
  dipl. `... r:ʃ ʃtella. me[d]:[c]:na ... cella. templū de: ... Oʃtiū(?) tuū q̃ ʃ:gnau:t(?)`
  reading (tentative): {ma}ris stella. Med{i}cina ... cella. Templum dei ... ; rest unread
l. 36 (y≈3209):
  dipl. `ʮ ... germ:nau:t. ... ` (only "germinauit" secure)
l. 37 (y≈3290):
  dipl. `... Ramꝰ(?) ... uirga flor[ida?] ...` ("Ra-" capital clear; the rest crowded) -- not read
l. 38 (y≈3368):
  dipl. `uelut rosa. u(ir)go d:[...] fil:o. Huius tanti ... ` -- read in part
l. 39 (y≈3445):
  dipl. `[...]ꝼɩꝍɥɯ:υz . d:u:ne ... u:a ... ` -- not read
l. 40 (y≈3526):
  dipl. `Ram⁹ florens ʮ onusꝰ. rub⁹ ardēs ō 9bust⁹. matrē signat u(ir)ginē.`
  reading: Ramus florens et onustus, rubus ardens non combustus, matrem signat virginem.
  (the antiphon starts here, at the head of the last line; "Ramus" in l. 37 is a different word or an
  earlier mention, not resolved)

### Page tally (88v l. 9-40)
- Lines 9 (second half) - 32 and 40: read in full against the crib, about 1,650 letters, of which about 110 are
  `{}` fills (crowded words: "prefers singularem", "es thronus", abbreviation expansions not counted).
  Glyph-confirmed: about 93% of these letters.
- Lines 33-39 (about 450 letters): about 40% read (Aue/Salue salutation), source not identified.
- Page total: about 1,720 of 2,100 letters confident (82%).

## Page 187: fol. 89r

Lines found by projection (y at x≈500): 258, 348, 421, 501, 593, 669, 744, 821, 899, 980, 1048, 1143, 1219, 1303,
1372, 1461, 1547, 1610, 1701, 1776, 1851, 1929, 2004, 2102, 2182, 2268, 2362, 2445, 2535, 2633, 2726, 2815, 2904,
2971, 3068, 3137, 3207, 3281, 3357, 3434 (40 lines). The text block ends at x≈2150 on this page.
Strips: crops_C/p187_l01, l03, l06, l09, l12, l18 (1.6x); zooms y2b, y2c, y6, y6b, y27, y27b; overview ov187c.

### Sources identified
- l. 1: end of the antiphon **"Ramus florens ..."** (begun 88v l. 40): "Que intacta concepisti, virgo manens
  peperisti deum atque hominem." (Christmas-octave/Marian antiphon; Denis quotes it.)
- ll. 5-18: **a list of the names of God and Christ** (the "nomina Dei" of protective prayers: Sabaoth, Adonay,
  Messias, Salvator, Emanuel, Omousion, Oriens, Flos, Sol, Primus et novissimus, ... visibilis, invisibilis). Not
  Marian: this is a charm-type prayer. It ends (l. 20) with an instruction carrying `:::` ("iii", three times) and
  "Pater noster(?)", the pattern of the charm sections.
- ll. 21-40: prayers with "medicina dei", "Ecce ...", "... partes adverse(?)" (l. 27, perhaps the St Anthony
  antiphon "Ecce crucem domini, fugite partes adverse"), and "O virgo ... / O mater ..." items at the foot
  (earlier pass). Not identified; surveyed only.

So the Marian block of 88v is followed on 89r, after the end of the antiphon, by a protective prayer with divine
names, not by further Marian chant.

### Line by line (read parts)
l. 1 (y≈262):
  dipl. `Q̃ :tacta 9cepisti. u(ir)go manens peperisti. deū atq̃ hoīe. Pura`
  reading: Que i{n}tacta concepisti, virgo manens peperisti d{e}um atque hominem. Pura ...
l. 2 (y≈350): `[...]uerit(?) [...]auit. Dau[id?] Iacob [...] [...]a gr̃a. Per [...]` -- "Iacob", "gratia" secure; not identified.
l. 3-4: `... celesti(?) gr̃a. E[cc]e ... Ista(?) ...` -- not read.
l. 5 (y≈597): `... gaudiū(?) amē. [gap] E[cc]e ...` -- an item ends with "amen".
l. 6 (y≈672): `[A]leoa(?). Sabaot. Adona[y]. A[...]` -- Sabaoth (s-a-b-a-o-t) secure.
l. 7-8: `... tetra[gramaton] ... ` crowded name list; "ton" read, rest not.
l. 10 (y≈982): `Messias. Saluator. [...]. Emanuel. [...]. ` -- Messias (m-e-s-s-i-a-s), Saluator, Emanuel secure.
l. 11 (y≈1052): `[...]. Omousion. [...]. [...]` -- Omousion (o-m-o-u-s-i-o-n) secure.
l. 12-13: `Sap[ientia?]. [...]. [...]. Sol. Oriens. Flos. A[lpha?] ʮ [o?]. P(r)im⁹ ʮ nou[issimus] ...`
l. 18 (y≈1613): `[...] uisibilis ÷ [...] inuisibilis. [...]` (u-i-s-i-b-i-l-i-s twice) then a gap and a new item.
l. 20 (y≈1779): `... :::. ʔɯꝍʃzϭ(?) ...` -- the "iii." instruction of the charm pattern.
l. 26 (y≈2268): `[...]itas 9[...] ... medicina dei. Fel[i]citas(?) ...` -- "medicina" secure.
l. 27 (y≈2362): `... Ecce lignū(?) ... [fug]a(?) aduers[e] ...` -- tentative.
ll. 28-40: not read in this pass (see transcription_B.md for "peperisti mundo", "O virgo", "O mater").

### Page tally
About 260 letters confident of about 2,400 (11%). The list of names is easy to read word by word once the
names are known, but was not worked through name by name; it is the best next target on this page.

## Page 188: fol. 89v (lines 1-22)

Lines (y at x≈500): 362, 451, 531, 604, 678, 778, 855, 919, 997, 1070, 1143, 1223, 1307, 1381, 1464, 1537, 1609,
1680, 1742, 1805, 1871, 1946, 2025, 2107, 2167, 2251, 2321, ... Strips: crops_C/p188_l01, p188_l03, p188_g1-g3;
overviews ov188a-c.

### Sources identified
- ll. 1-21: a Marian prayer of salutations in "O ..." anaphora ("O Maria mater pia ...", "O ...", "Salve
  mater ... salvatoris(?)") with a "Tu ..." passage, ending in a **"Gaude ..." series of genitives in -tatis**
  ("Gaude mater pietatis. Gaude ... Gaude virgo castitatis. Gaude f[ons?] bonitatis(?)") and a closing petition
  ("Per merita tue pietatis me commendo ... claritatis(?), ut mea ..."). Not identified as a known text in this pass.
- From about l. 23 the charm items with `℞.` return (earlier pass).

### Line by line (read parts)
l. 1 (y≈362): `[...]s:ʃ ʃꝍᴜɩɩ̃(?) . ... mat(er)(?) ...` -- not read.
l. 2 (y≈451): `[...]a mat(er) [...] glo[ri]a(?). O maria mat(er) pia. ma[...] [...] ...`
  reading: ... O Maria, mater pia ... ("O Maria mater pia" secure: O m-a-r-i-a m-a-t-er p-i-a)
l. 4 (y≈604): `... Salue mat(er) u(ir)go(?) saluatoris(?) ...` -- surveyed.
l. 22 (y≈1946): `matris(?) ʮ a[...]. toto corde(?) ... suspira[n]do(?) ...` -- tentative.
l. 23 (y≈2025): `... Gaude mat(er) pietatis. Gaude reg[ina?] ...` -- "Gaude mater pietatis" secure.
l. 24 (y≈2107): `-tatis. Gaude [...]. -tatis. Gaude u(ir)go castitatis. Gaude f[...]`
l. 25 (y≈2175): `[bon]itatis(?). Per [m]erita(?) tue pietatis. me 9mendo [...] claritatis. ut mea [...]`
  ("pietatis", "castitatis", "claritatis" secure; "me commendo" read c-o-m-m-e-n-d-o with con- sign)

Note on line numbering: the earlier pass called the Gaude lines "17-21"; with the line positions above they are
ll. 23-25 (y≈2025-2175), so the Marian block on 89v runs to about l. 26 (y≈2251), a little further than "l. 22".

### Page tally
About 180 letters confident of about 1,700 in the Marian part (11%).

## Summary of pass C
- 88v ll. 9-40: read. 24 full lines (9-32) are Adam of St Victor, "Salve mater salvatoris", complete; l. 40 + 89r
  l. 1 are the antiphon "Ramus florens ... deum atque hominem". 88v ll. 33-39 hold an unidentified Ave/Salve
  salutation, read in part.
- 89r: not Marian after l. 1-2. A list of divine names (charm prayer) fills ll. 5-20; other prayers follow.
- 89v ll. 1-26: Marian "O ... / Gaude ..." prayer, read only in spots.
- hand 2 writes one form of s (the flagged stem) at word end and inside words.
