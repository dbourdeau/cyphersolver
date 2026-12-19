# R5500 and R5553 (ASMi, Carteggio Visconteo-Sforzesco, cart. 1598, nos. 26 and 79): reading and translation

Contributed by Jakub Frąckiewicz (KubaFracek), issue #2583 (17 Dec 2026); his files, unchanged, are in
`outside_KubaFracek_2026-12-17/` (MIT licence). The text below is his, as posted; nothing in the Italian or the English
was changed here.

- **Key:** `key.tsv` (a copy of his `outside_KubaFracek_2026-12-17/key.tsv`, 94 labels), recovered from the ciphertext
  alone; one key for both letters.
- **Transcriptions:** `r5500_signs.txt` (23 rows) and `r5553_signs.txt` (32 rows), copies of his sign lists (one
  AI-assisted reader, no blind second transcription). **Decryptions** (unedited key output, nulls left out):
  `r5500_decryption.txt` and `r5553_decryption.txt`, written by `decode.py`; they equal his decode on every row, and his
  edition departs from them only at marked places.
- **Conventions:** bold is cipher, the rest is clear on the leaf. `[ ]` marks letters supplied; `[n<u]` means *n* is read
  where the cipher has *u* (the writers' habit after *g*, NOTES.md); `[…]` is text lost (torn edge, hole). Code signs are
  tags: `[V. Ex.]`, `[papa]` (probable values), `[dolus]`, `[mq]`, `[Lxo]`, `[P.]` (not known). u and v are one sign.
- **Count** (17 Dec 2026, NOTES.md): R5500 229 cipher words (207 plain, 8 code tags, 12 with supplied or corrected
  letters, 5 of them the gn habit, 2 holes); R5553 262 cipher words (211 plain, 11 code tags, 25 supplemented, 7 of them
  gn, 15 holes).

**Bold** is cipher, the rest is clear on the leaf. `[ ]` marks letters we supply; `[a<o]` means we read *a* where the cipher has *o*.

**Summary.** Talks with the bishop of Veroli, about 1513–1515. The cardinal de’ Medici and Giuliano have sent a man called Gorio, whom the writers think bribed. A fourth party, very probably the Pope, offers to hire twenty thousand men and to give back Parma and Piacenza. In R5553 Gorio asks for five hundred men-at-arms and five thousand foot.

## R5500

> **Siamo stati con lo episcopo Verulano, el qual se recomanda ad [V. Ex.], et dice cu[m] la c[a]valcta manda[ta …] z anovamente. Anzi pera sono el cardinale de Medice e Iul[i]ano che l'hano mandato ad Gorio, como hmo suo et che de cosse comune con lui. Non li è altro. Che quando vedano che loro non vogliano la unione e intelligentia sua, che se levano senza fare parole con loro, né con [V. Ex.]. […] Non voria restare privo de compag[n<u]ia; ma quando li vedano conclusione, o ataco alcuno.**
>
> **Che per essere Gorio infirmo, se ne poterà ritornare u ad Roma, et lassare esso monsig[n<u]ore ad la impresa; e che'l [papa] per mezo bono ha scripto ad monsig[n<u]ore reverendissimo Sedunense, quello sia l'animo suo et la sig[n<u]oria sua reverendissima la pa praticre per mezo de messere Constantio e messere Petro Falco, li quali però vello intende, mo tra l'atre cosse hano ad offerire ad loro magiore pensione che non li dà [V. Ex.], et che'l pigliarà vinti milia de loro ad suis tipendi, e li restituirà Parma et Placentia, che li dà Geno[a], poi ad [V. Ex.]; e che'l [papa] cog[n<u]osce lo erore de li cardinale e Iuliano.**
>
> **Et considerato tra noi, estimamo che questo Gorio sia corupto dal [dolus]; e anchora he ricerchava como passariano le cosse de [dolus], con che non po oldire nom[i]nare [V. Ex.]**

**English.** We have been with the bishop of Veroli, who commends himself to [Your Excellency] and speaks of the ride, sent out anew. It is the cardinal de' Medici and Giuliano who sent him to Gorio, as their man and with business in common with him. There is nothing else in it. When they see that the others do not want union and understanding with them, they will leave without talking to them or to [Your Excellency]. He would not like to be left without company, except when he sees them reach a conclusion or some opening. As Gorio is ill, he can go back to Rome and leave this monsignor to the enterprise. The [Pope] has written by a good channel to the most reverend lord of Sion what his mind is, and his lordship has it handled by messer Constantio and messer Pietro Falco. Among other things they are to offer them a larger pension than [Your Excellency] gives; and that he will take twenty thousand of them into his pay, and give back Parma and Piacenza; that he gives him Genoa, then to [Your Excellency]; and that the [Pope] knows the error of the cardinal and Giuliano. Having talked it over, we judge that this Gorio has been bribed by [dolus]. He also kept asking how the affairs of [dolus] would go, and cannot bear to hear [Your Excellency] named.

## R5553

> **Essendomi ritrovato con monsig[n<u]ore rev[erendiss]imo Verulano ad longo rasonamento, m[… consul]tera li a havere ad Viglivano in camera […] con el nostro illustrissimo sig[n<u]ore et […] sig[n<u]oria de la comissione have va mes[…] dal [papa], el quale homo più presto ce[… cardina]le di Medici et Mag[n<u]ifico Iuliano, che […] se credeno governare el mondo; et l[a …] la Gesia ad suo modo; et pare molto sia st[ata …] sta al [papa], et ad li dicti cardinale et Iulia[no …] ectione pacta per la sig[n<u]oria vostra del si[gnor …] Prospero per suo capitaneo, senza sua pa[rteci]patione.**
>
> **Movendoli in questo oual che a[…] one che hano al [dolus], et per essere loro de pa[rte …] contraria d'esso sig[n<u]ore Pr[o]spero, non li piac[e …] la gloria sua [P.] circa la comissione sua. Qua […] poi la eo opositione facta ad questi [mq], esso mesere Gorio ha scrip[t]o al [papa], et al c[a]rdinale, et Iuliano assai in bono tenore; ma ha sta[to] la resposta da li [mq] per essersi parlato de le cosse de [Lxo], et p[er] questi [mq] non essere condecese al volere sso.**
>
> **Imo demonstrato che l'animo suo è sia unita con el stato de Milano. Esso mesere Gorio ha scripto di novo ad li soprascripti littere assai acerbe, con recordare che ben saria mandare ad [Lxo] cinquecento homini d'arme et cinque milia fanti. Et per questo ricorda ch'el nostro i[llus]triss[imo] sig[n<u]ore se ne passa cossi a ona ment[e …] nendosi con el [papa] et che quant[o in]tenderà me ne darà aviso, ma preg[o la Signo]ri[a V]ostra ad tenermo secreto.**

**English.** I have been in long talk with the most reverend lord of Veroli [...] at Vigevano, in the chamber, with our most illustrious lord [...] about the commission he had [...] from the [Pope], who is rather a man [...] the cardinal de' Medici and the Magnificent Giuliano, who [...] think that they govern the world and the Church in their own way. It seems that much [...] to the [Pope] and to the said cardinal and Giuliano [...] agreement, for your lordship, about lord Prospero as your captain, without their share in it [...] that they have towards [dolus]; and as they are of the party against lord Prospero, they do not like his glory [...]. After the opposition made to these [mq], messer Gorio wrote in good terms to the [Pope], the cardinal and Giuliano; but there was the answer of the [mq], because the affairs of [Lxo] were spoken of, and these [mq] did not consent to his will. They showed rather that their mind is united with the State of Milan. Messer Gorio wrote again to the above-named, very bitter letters, with the reminder that it would be well to send five hundred men-at-arms and five thousand foot to [Lxo]. For this he reminds that our most illustrious lord [...] with the [Pope]. Whatever he hears, he will let me know; but I beg your lordship to keep my secret.

## Remaining doubts

- **R5500, row 2:** the end of *mandata* is blotted, and an extra sign *z* stands after it. The code sign in this row is light, and *cum* lacks its *m*.
- **R5500, row 3:** *pera sono* is so in the cipher; we take it as "it is". **Row 7:** a sign after the code sign is dark and may be struck out.
- **R5500, rows 13–14:** *la pa praticre* is so in the cipher. We take it as *la fa praticare*, "has it handled".
- **R5500, rows 17–19:** it is not clear who gives what to whom, above all for Genoa. Only the twenty thousand men, the pension and Parma and Piacenza are plain. The value *l* in *li restituirà* is set from the word, and *Genoa* lacks its last letter. **Row 23:** *che* and the *i* of *nominare* are supplied or set from the words.
- **R5553, rows 1–17:** the right edge is torn away. Longer supplements, such as *[cardina]le* and *[rteci]patione*, are ours. *Pr[o]spero* stands on a corrected place.
- **R5553, rows 28–31:** a large hole. The end, *preg[o la Signo]ri[a V]ostra*, is ours.
- **Marks read as nulls:** `O.` at the head of both letters, and `li`, `la`, `Lu`, `Li`, `lu`, which stand at the start of sentences. They may have a meaning that we miss.
- One AI-assisted reader (Anthropic Claude) made the sign lists. There was no blind second transcription.

## Date and people (the contributor's inferences)

- **Date.** Neither letter has a date. The people fit the years of Duke Massimiliano Sforza, who lost Milan in the autumn of 1515. The [Historical Dictionary of Switzerland](https://hls-dhs-dss.ch/it/articles/011742/) lists Ennio Filonardi as papal nuncio there in 1513–1517. Our range is therefore about 1513–1515. It is an inference.
- **Episcopo Verulano** is the bishop of Veroli. We take him for Ennio Filonardi.
- **Monsignore reverendissimo Sedunense** is the cardinal of Sion, Matthäus Schiner.
- **Petro Falco** is very probably Peter Falck of Fribourg. *Constantio* is not identified.
- **Prospero** is probably Prospero Colonna; his surname is not written.
- **Gorio** is a man of the Medici who can go back to Rome. Goro Gheri, a Medici secretary, would fit by name, but nothing in the letters proves it.
- **The writers** do not sign. R5500 has several writers (*siamo stati*), R5553 has one.
