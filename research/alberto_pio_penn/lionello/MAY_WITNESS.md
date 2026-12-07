# A separate Italian clear of Leonello Pio’s letter of 25 May 1516

Penn Ms. Coll. 637, digital pp. 257–258, carries a continuous Italian clear that corresponds to the published cipher reading on pp. 239–241. Every locus below has identifiable words on both sides, apart from the final *parlare*, followed by the next paragraph. The spellings come from the clear. They do not resolve the exact shapes of disputed symbols on the cipher pages.

The integrated word table has SHA-256 d754de6cbf9f3d54f3007d6f5eb88280ed36bf18df3b649fda4cb43d9be9ddf2. In that table U identifies one unresolved editorial word unit, which can represent multiple words or part of a word. The manuscript has **inducendome** beside the integrated p239.05 w7, editorial *inducendomi*. The earlier strict cipher output *induecendomi* stands as a record of the observed signs. The initial and final letters in the clear are especially legible.

| Integrated source, word | Previously printed | Reading supplied by the period clear | Witness cue |
|---|---|---|---|
| 239.15 w5 | U *inucho* | *in che* | p. 257, *comprenda in che reputatione* |
| 239.16 w6 | U *etruigero* | *et ligiero* | p. 257, *instabile et ligiero, poi piu presto* |
| 239.24 w10, 239.25 w2 | U *mil*, U *mondi*, with integrated w1 *le* between | *mil-* and *mondi* | p. 257, *per mille mondi*; physical cipher line divides *mil-le* |
| 240.15 w10 | U *corcaro* | *cercaro* | p. 258, *et modi chiarissimo, cercaro per via de amici* |
| 240.20 w9 | U *noueoruli* | *nocerli* | p. 258, *potrebe nocerli etc. me dolerebe* |
| 240.21 w5 | U *mpa* | *mia* | p. 258, *per causa mia V.S. hauesse a patire* |
| 240.23 ww6–7 | U *?annro*, U *triurutio* | *-xandro*, *Triultio* | p. 258, *El Conte Alexandro / Triultio ha dicto al S.* The previous cipher unit already supplied *ale*. Modern surname Trivulzio. |
| 240.24 ww2–3 | U *?ro*, U *?ro* | *suo*, *fratello* | p. 258, *Jo: fran:co suo fratello el Re di Franza*; both words are clear, but abbreviations in the cipher cannot be expanded from shape alone. |
| 240.27 w2 | U *trda??i* | *francesi* | p. 258, *de la leuita de francesi*. |
| 241.15 w4 | U *fiimarmelr* | *fermarmeli* | p. 258, *Cum pensiere potendo, fermarmeli, et condurli la mia famiglia*. |
| 241.16 ww2–3 | U *?amia*, U *corco* | *famiglia*, *cerco* | p. 258, *la mia famiglia, cerco una casa ad afficto*. The earlier editorial *aqua* refers to the house, *casa*. |
| 241.18 w1 | U *piupcro* | *pigliare* | p. 258, *me potriano pigliare una nocte*. |
| 241.20 ww8–9 | U *stanuta*, U *?pauoa* | *S.ta*, *Paula* | p. 258, *bone sono in S.ta paula*. Expansion *Santa*. |
| 241.21 w2 | U *pmcrdaro* | *parlare* | p. 258, *de le sue vache no ne scio parlare*. |

These rows locate 19 of the 51 U units, plus the separate spelling correction on a C unit. A second pass checked the other 32 units against the same two manuscript pages. The count measures correspondence to a second text and does not change the historical cipher table’s grades.

Penn provides images of [digital page 257](https://digitalrepository.library.upenn.edu/iiif/assets/67d93803-99a2-4192-9a58-e1a0f31f5be7/canvas) and [digital page 258](https://digitalrepository.library.upenn.edu/iiif/assets/d2f2571c-b6d0-453e-b551-bad33d1ba9c3/canvas).

The [one-row-per-unit table](MAY_WITNESS.tsv) is keyed to the integrated line and word numbers. Run `python3 verify_may_witness.py` from this folder to check the former U grade and uniqueness for all 19 rows against the 51 entries. The [second comparison](MAY_REMAINING.tsv) covers the other 32 positions. Of the 51, 43 have corresponding manuscript words or word parts, five have uncertain alignments, and three lack a separate counterpart. An unmatched group cannot on that evidence be called a null. Run `python3 verify_remaining.py` from this folder to verify the positions and totals.
