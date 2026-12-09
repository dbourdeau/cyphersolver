# Reading, Count of Oñate to Cardinal Albornoz, Naples, 20 October 1648 (catalogue 4138, OSUNA,CT.8,D.5, old item 80, PARES 3939460 frames 270-275)

**Version 2, post hoc (9 Dec 2026, evening).** This second reading replaces the first one (`reading_v1_sonnet.md`, kept). It was made after the pre-registered measurement, by a second model instance (Claude Opus 5.5, text only: transcriptions, key, glosses, lexicon; no image), with signs outside the key tested one by one (`signs_outside_key_posthoc.tsv`, `decryption_v2_posthoc.txt`). **Every new sign value below is post hoc and carries no measurement value.** The pre-registered measurement (K2 + K2b unchanged, lex 0.457, not validated at the bar) is untouched and is the only measured result.

Notation: plain = sure (every sign valued in K2/K2b or by an established new value, word in the Spanish lexicon); {x} = probable (value proposed, one clue or contradicted by an occurrence); [x] = restored (excluded from the count); ‹signs› = unresolved. One line per manuscript line (L02-L54 of `transcription.txt`; L01 and L55-L57 are clear text). The segmentation is the reader's.

Counts (`scripts/count_reading.py` on `scripts/reading_src.txt`, lexicon of the measurement): sure 231, probable 43, restored 1 (excluded), unresolved 105, total 379 units. **read_share (sure) 0.609**; sure + probable 0.723. State: **read in part**, still far from the 95% bar.

How to compare with version 1 (0.591 on 472 units): the two readings do not segment alike (version 2 merges runs of unreadable signs into fewer units, and no longer counts fragments such as "monte", "sar"). **At equal segmentation, with K2 + K2b alone, the same text scores 0.573 (217 sure); with the new values 0.609 (231 sure), i.e. +14 sure words.** Share of the 799 cipher groups falling inside a sure lexicon word: 0.501 to 0.531.

Sure new values: 144 = mucho (gloss on frame 281, already listed as attested by the contributor of 4139; 4 of 4 occurrences), 24 = u (4 of 4: "uno de los" three times, "una"; series 20-24, 23 = o; contextual judgment, the lexicon alone also accepts other values), mil = mente (gloss on frame 261; "levemente", outside the lexicon so not counted). Transcription corrections carried by A1 or A2 (be to te = me, 7 to 3, 33 to 35, 17 to 13, 133 to 133 with cross) are applied where one of the two transcriptions already carries them. Probable only: 13 = e (8 agreements, 2 disagreements, the main one "siguiente" at L48), 8 = y or x (homophone, 7 coherent and 9 incoherent occurrences for y), 133 with cross = ha, 19 = m, 10 = b, 11 = c, 40 = na, g = p, fon = Príncipe, fi = chi, fa = cha. Abandoned: fo = cho, 20 = a, 133 without cross = ha.

Honest limit: 105 of 379 units remain unresolved (signs 96, 183, 138, 3_, fo, pal and many single occurrences, no gloss reaches them). Several correct words are outside the lexicon and counted unresolved (levemente, tuvieron, perdonava, promoción, Montesarchio...). One reviewer plus one model pass, no image consulted for version 2; images of 1,000 px.

    L02 ‹pal› mucho cólera me {hace} que {trae}
    L03 el ‹96› del ‹ve ne 133› el estado en que ‹fo› consideró
    L04 que {promoción} pues solo
    L05 me {hace} a ‹8› ‹3_› capelos vaco
    L06 uno de los ‹183 es› no {hace} que a ‹8›
    L07 de servir a los ‹3_› que las ‹8› {corona}
    L08 ‹l on› ‹ve ve n› ‹8› la vacan y a de
    L09 ‹163 s› a mucho esperar que tan ayrosa
    L10 siendo tan pocos los ‹?› es
    L11 que mal ‹tos› ‹n› su ‹sa m d s› se por muchos
    L12 ‹105 s› que haga el ‹96› del ‹ve ne› partida
    L13 facil ‹138› salga la {promoción}
    L14 de ‹gle› sin ‹tin s› las demas ‹pal›
    L15 a ‹nr› que [Su Santidad] no ‹in c la ne› a la {compra}
    L16 de ‹ne fe ra› ‹po d› ‹ne› a ‹136› me ‹mel› de y restar
    L17 {me} el ‹ci ne ro› por que se le paga
    L18 ‹re n› ‹p› acia la venta del ‹t no go›
    L19 ‹133› el ‹183› he ‹135› ‹pa› {decreto} ‹a y go ca n do›
    L20 ‹tm› el tercio de ‹n s› ‹ca le s›
    L21 que ‹cu m y go o› por agosto porque
    L22 {menor} ‹199› no vastava ‹133› la ‹ne ce›
    L23 | el {Príncipe} de ‹mo n te sa r chi fi›
    L24 tomando ‹ña› medios en {una} estufa ‹157›
    L25 ‹ña no› a los ‹mul s› decía que andaven
    L26 vuscando uno de los ‹co m y go ce s›
    L27 en la con ‹20› uno del {mercado} le {vieron}
    L28 a la {puerta} de ello {y} sin saver
    L29 que {fuese} ‹c no a do› del {Príncipe} le {fueron}
    L30 a {echar} mano el ‹xu› yendo acia la
    L31 estufa dio voces que ‹l a ma se n›
    L32 al {Príncipe} de {Montesarchio} el ‹183› ‹sa go o›
    L33 con la espada en la mano {y} entre el respeto
    L34 que le {tuvieron} ‹8 o s› ‹c no a do s›
    L35 que cargaron que ‹do go› ‹b re› el ‹n de go n›
    L36 que ‹n te› ‹pal› ‹fo› mande tomar
    L37 de esto información ‹8 t no s› ‹m ci en do›
    L38 lo el {Príncipe} se levanto de los {remedios}
    L39 {y} vino a pedirme ‹ult› en que se escuso
    L40 de su de la ‹c to re o ne en do› me le mas levemente
    L41 {y} mostrando sentimiento de haver
    L42 me ‹da vo› este disgusto {y} mucho ‹re n ci mi en to›
    L43 {y} sumisión al castigo que ‹80› ‹66› que {diese}
    L44 dar lejos ‹t re› ‹a d 8 mi ti r› esta
    L45 reverencia {y} por ello le {dixe} {perdonava}
    L46 el {exceso} amonestando le que
    L47 en lo venedero {fuese} {templado} ‹pa›
    L48 ‹ton› vino el dia ‹si gu e en te› ‹14 ra ti ta ca no›
    L49 ‹fo› lo a pedirme perdón se ‹167› {exceso}
    L50 que ‹hi y o› con ‹t no un t b re› ‹hee›
    L51 de la ‹go 8 fo› se le ‹do n ce di› pero advertiendo
    L52 le la necesidad que ‹tien› de que los ‹96 s›
    L53 se {moderen} ‹138› el {pueblo} este en el {respecto}
    L54 {y} ‹o ve r en ci a› que o ‹8› se ha ‹re du ci so›
