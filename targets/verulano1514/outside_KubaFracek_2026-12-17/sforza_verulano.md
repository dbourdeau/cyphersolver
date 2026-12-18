# Two letters on the Pope, the Medici and the Swiss

**Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, nos. 26 and 79 · DECODE R5500 and R5553 · EXP37 · 17 December 2026**

Both letters are about talks with the bishop of Veroli, whom the writers call *episcopo Verulano*. The cardinal de' Medici and Giuliano de' Medici have sent a man called Gorio, and the writers think that he has been bribed. In R5500 a fourth party, very probably the Pope, offers to hire twenty thousand men and to give back Parma and Piacenza. In R5553 Gorio wants five hundred men-at-arms and five thousand foot sent to a place hidden behind a code sign.

We had no key and no contemporary decipherment. The cipher was solved from its own text.

## What was known and what is new

- **The method.** We wrote down the 915 signs of R5500 by shape. A program then tried letter values for the 53 commonest signs and kept those that gave the most Italian-like runs of four letters. Its eight best results from 40 starts had the same score, and the first line already read *siamo stati con lo episcopo Verulano*. The rare signs were set by hand from the words.
- **The second letter.** R5553 was then read with the same table. It gave continuous Italian, with a few more rare signs to add. Its right edge and a large hole have taken some of the text.
- **A check without the images.** The letter pairs of other Sforza letters score the two decodes at −2.35 a letter. The best of 200 keys with shuffled values gets −3.42.
- **Earlier work.** On 17 December 2026 CypherSolver listed catalogue 2636 as open. A search of its issues and pull requests for both record numbers and for *Verulano* found no reading. We have not searched printed editions, so we claim no priority over the literature.

Both letters are wholly in cipher. Letters in `[ ]` are supplied; `[n<u]` means that we read *n* where the key gives *u*.

## The key

The key has about 90 signs, most of them syllable-like pairs such as `ab`, `ca`, `op`, `es` and `no`. They look like pieces of Latin words but stand for single letters, and each common letter has several signs. `ca` is usually *c*, but in *cavalcata* and *cardinale* it also has to cover the *a*. A few signs stand for a double letter or a word: *ll*, *ff*, *ss*, *et*, *loro*. After *g*, the writers use signs for *u* where the word needs *n*, as in *siguore* for *signore*. The [full table](../experiments/exp37_sforza_verulano/key.tsv) has every sign.

Six code signs stand for people or places:

| Sign | Printed as | Why |
|---|---|---|
| R with two strokes | `[V. Ex.]` | the person addressed in R5500; the exact title is our guess |
| Q with 2 above | `[papa]` | stands beside "the cardinal and Giuliano" and can give back Parma and Piacenza |
| *dolus* | `[dolus]` | a person or power on the other side; not known |
| m run into q | `[mq]` | the men spoken to in R5553, perhaps the Swiss |
| L, cross, o | `[Lxo]` | where the troops are to go; not known |
| P with *et* above | `[P.]` | seen once; not known |

## R5500

> **Siamo stati con lo episcopo Verulano, el qual se recomanda ad [V. Ex.], et dice cu[m] la c[a]valcta manda[ta …] z anovamente. Anzi pera sono el cardinale de Medice e Iul[i]ano che l'hano mandato ad Gorio, como hmo suo et che de cosse comune con lui. Non li è altro. Che quando vedano che loro non vogliano la unione e intelligentia sua, che se levano senza fare parole con loro, né con [V. Ex.]. […] Non voria restare privo de compag[n<u]ia; ma quando li vedano conclusione, o ataco alcuno.**
>
> **Che per essere Gorio infirmo, se ne poterà ritornare u ad Roma, et lassare esso monsig[n<u]ore ad la impresa; e che'l [papa] per mezo bono ha scripto ad monsig[n<u]ore reverendissimo Sedunense, quello sia l'animo suo et la sig[n<u]oria sua reverendissima la pa praticre per mezo de messere Constantio e messere Petro Falco, li quali però vello intende, mo tra l'atre cosse hano ad offerire ad loro magiore pensione che non li dà [V. Ex.], et che'l pigliarà vinti milia de loro ad suis tipendi, e li restituirà Parma et Placentia, che li dà Geno[a], poi ad [V. Ex.]; e che'l [papa] cog[n<u]osce lo erore de li cardinale e Iuliano.**
>
> **Et considerato tra noi, estimamo che questo Gorio sia corupto dal [dolus]; e anchora he ricerchava como passariano le cosse de [dolus], con che non po oldire nom[i]nare [V. Ex.]**

**Modern Italian.** Siamo stati con il vescovo di Veroli, che si raccomanda a [V. Ecc.] e parla della cavalcata, mandata di nuovo. Sono il cardinale de' Medici e Giuliano che l'hanno mandato a Gorio, come loro uomo, con cose in comune con lui. Altro non c'è. Quando vedranno che quelli non vogliono l'unione e l'intesa con loro, se ne andranno senza parlare né con loro né con [V. Ecc.]. Non vorrebbe restare senza compagnia, ma solo quando li vedrà arrivare a una conclusione o a qualche appiglio. Poiché Gorio è malato, potrà tornare a Roma e lasciare l'impresa a questo monsignore. Il [papa], con un buon mezzo, ha scritto al reverendissimo monsignore di Sion quale sia il suo animo; e sua signoria reverendissima la fa trattare da messer Costanzo e messer Pietro Falco. Tra le altre cose devono offrire loro una pensione maggiore di quella che dà [V. Ecc.]; e che egli prenderà ventimila di loro al suo soldo e restituirà Parma e Piacenza; che gli dà Genova, poi a [V. Ecc.]; e che il [papa] riconosce l'errore del cardinale e di Giuliano. Considerato tutto fra noi, stimiamo che questo Gorio sia corrotto da [dolus]. Chiedeva anche come andrebbero le cose di [dolus], e non può sentir nominare [V. Ecc.].

**Polski.** Byliśmy u biskupa Veroli, który poleca się [Waszej Ekscelencji] i mówi o wyprawie konnej, znowu wysłanej. To kardynał de' Medici i Giuliano wysłali go do Goria, jako swojego człowieka, ze wspólnymi z nim sprawami. Nic więcej w tym nie ma. Gdy zobaczą, że tamci nie chcą z nimi jedności i porozumienia, odejdą bez rozmowy z nimi i z [Waszą Ekscelencją]. Nie chciałby zostać bez towarzystwa, chyba że zobaczy u nich rozstrzygnięcie albo jakiś punkt zaczepienia. Ponieważ Gorio jest chory, będzie mógł wrócić do Rzymu i zostawić sprawę temu monsignorowi. [Papież] dobrą drogą napisał do najczcigodniejszego kardynała Sionu, jaka jest jego wola, a ten prowadzi rokowania przez pana Constantia i pana Piotra Falcka. Mają między innymi zaproponować im większą pensję niż ta, którą daje [Wasza Ekscelencja]. Ma też wziąć dwadzieścia tysięcy z nich na swój żołd i oddać Parmę i Piacenzę; daje mu Genuę, a potem [Waszej Ekscelencji]. [Papież] widzi też błąd kardynała i Giuliana. Po naradzie uważamy, że ten Gorio jest przekupiony przez [dolus]. Wypytywał też, jak ułożyłyby się sprawy [dolus], i nie może słuchać, gdy wymienia się imię [Waszej Ekscelencji].

**English.** We have been with the bishop of Veroli, who commends himself to [Your Excellency] and speaks of the ride, sent out anew. It is the cardinal de' Medici and Giuliano who sent him to Gorio, as their man and with business in common with him. There is nothing else in it. When they see that the others do not want union and understanding with them, they will leave without talking to them or to [Your Excellency]. He would not like to be left without company, except when he sees them reach a conclusion or some opening. As Gorio is ill, he can go back to Rome and leave this monsignor to the enterprise. The [Pope] has written by a good channel to the most reverend lord of Sion what his mind is, and his lordship has it handled by messer Constantio and messer Pietro Falco. Among other things they are to offer them a larger pension than [Your Excellency] gives; and that he will take twenty thousand of them into his pay, and give back Parma and Piacenza; that he gives him Genoa, then to [Your Excellency]; and that the [Pope] knows the error of the cardinal and Giuliano. Having talked it over, we judge that this Gorio has been bribed by [dolus]. He also kept asking how the affairs of [dolus] would go, and cannot bear to hear [Your Excellency] named.

## R5553

> **Essendomi ritrovato con monsig[n<u]ore rev[erendiss]imo Verulano ad longo rasonamento, m[… consul]tera li a havere ad Viglivano in camera […] con el nostro illustrissimo sig[n<u]ore et […] sig[n<u]oria de la comissione have va mes[…] dal [papa], el quale homo più presto ce[… cardina]le di Medici et Mag[n<u]ifico Iuliano, che […] se credeno governare el mondo; et l[a …] la Gesia ad suo modo; et pare molto sia st[ata …] sta al [papa], et ad li dicti cardinale et Iulia[no …] ectione pacta per la sig[n<u]oria vostra del si[gnor …] Prospero per suo capitaneo, senza sua pa[rteci]patione.**
>
> **Movendoli in questo oual che a[…] one che hano al [dolus], et per essere loro de pa[rte …] contraria d'esso sig[n<u]ore Pr[o]spero, non li piac[e …] la gloria sua [P.] circa la comissione sua. Qua […] poi la eo opositione facta ad questi [mq], esso mesere Gorio ha scrip[t]o al [papa], et al c[a]rdinale, et Iuliano assai in bono tenore; ma ha sta[to] la resposta da li [mq] per essersi parlato de le cosse de [Lxo], et p[er] questi [mq] non essere condecese al volere sso.**
>
> **Imo demonstrato che l'animo suo è sia unita con el stato de Milano. Esso mesere Gorio ha scripto di novo ad li soprascripti littere assai acerbe, con recordare che ben saria mandare ad [Lxo] cinquecento homini d'arme et cinque milia fanti. Et per questo ricorda ch'el nostro i[llus]triss[imo] sig[n<u]ore se ne passa cossi a ona ment[e …] nendosi con el [papa] et che quant[o in]tenderà me ne darà aviso, ma preg[o la Signo]ri[a V]ostra ad tenermo secreto.**

**Modern Italian.** Mi sono trovato a lungo ragionamento con il reverendissimo monsignore di Veroli [...] a Vigevano, in camera, con il nostro illustrissimo signore [...] della commissione avuta [...] dal [papa], il quale è piuttosto uomo [...] il cardinale de' Medici e il Magnifico Giuliano, che [...] credono di governare il mondo e la Chiesa a modo loro. Pare che molto [...] al [papa] e ai detti cardinale e Giuliano [...] patto, per la signoria vostra, del signor Prospero come suo capitano, senza la loro partecipazione [...] che hanno verso [dolus]; ed essendo essi della parte contraria al signor Prospero, non piace loro la sua gloria [...]. Dopo l'opposizione fatta a questi [mq], messer Gorio ha scritto in buon tenore al [papa], al cardinale e a Giuliano, ma c'è stata la risposta dei [mq], perché si è parlato delle cose di [Lxo] e questi [mq] non hanno acconsentito al suo volere; hanno anzi mostrato che il loro animo è unito allo Stato di Milano. Messer Gorio ha scritto di nuovo ai soprascritti lettere assai aspre, ricordando che sarebbe bene mandare a [Lxo] cinquecento uomini d'arme e cinquemila fanti. Per questo ricorda che il nostro illustrissimo signore [...] con il [papa]. Quanto intenderà, me ne darà avviso; ma prego la Signoria Vostra di tenermi segreto.

**Polski.** Długo rozmawiałem z najczcigodniejszym biskupem Veroli [...] w Vigevano, w komnacie, z naszym najjaśniejszym panem [...] o zleceniu, które miał [...] od [papieża], a on jest raczej człowiekiem [...] kardynał de' Medici i wielmożny Giuliano, którzy [...] sądzą, że po swojemu rządzą światem i Kościołem. Wydaje się, że bardzo [...] [papieżowi] i wspomnianym kardynałowi i Giulianowi [...] umowa dla Waszej Miłości z panem Prosperem jako jej kapitanem, bez ich udziału [...], które mają do [dolus]. A że są ze stronnictwa przeciwnego panu Prosperowi, nie podoba im się jego chwała [...]. Po sprzeciwie wobec tych [mq] pan Gorio napisał w dobrym tonie do [papieża], kardynała i Giuliana, ale przyszła odpowiedź od [mq], bo mówiono o sprawach [Lxo], a ci [mq] nie zgodzili się na jego wolę. Pokazali raczej, że są zjednoczeni z państwem Mediolanu. Pan Gorio napisał znowu do wymienionych dość ostre listy i przypomniał, że dobrze byłoby wysłać do [Lxo] pięciuset kopijników i pięć tysięcy piechoty. Dlatego przypomina, żeby nasz najjaśniejszy pan [...] z [papieżem]. O czym się dowie, da mi znać, ale proszę Waszą Miłość o zachowanie mojej tajemnicy.

**English.** I have been in long talk with the most reverend lord of Veroli [...] at Vigevano, in the chamber, with our most illustrious lord [...] about the commission he had [...] from the [Pope], who is rather a man [...] the cardinal de' Medici and the Magnificent Giuliano, who [...] think that they govern the world and the Church in their own way. It seems that much [...] to the [Pope] and to the said cardinal and Giuliano [...] agreement, for your lordship, about lord Prospero as your captain, without their share in it [...] that they have towards [dolus]; and as they are of the party against lord Prospero, they do not like his glory [...]. After the opposition made to these [mq], messer Gorio wrote in good terms to the [Pope], the cardinal and Giuliano; but there was the answer of the [mq], because the affairs of [Lxo] were spoken of, and these [mq] did not consent to his will. They showed rather that their mind is united with the State of Milan. Messer Gorio wrote again to the above-named, very bitter letters, with the reminder that it would be well to send five hundred men-at-arms and five thousand foot to [Lxo]. For this he reminds that our most illustrious lord [...] with the [Pope]. Whatever he hears, he will let me know; but I beg your lordship to keep my secret.

## Date and people

- **Date.** Neither letter has a date. The people fit the years of Duke Massimiliano Sforza, who lost Milan in the autumn of 1515. The [Historical Dictionary of Switzerland](https://hls-dhs-dss.ch/it/articles/011742/) lists Ennio Filonardi as papal nuncio there in 1513–1517. Our range is therefore about 1513–1515. It is an inference.
- **Episcopo Verulano** is the bishop of Veroli. We take him for Ennio Filonardi.
- **Monsignore reverendissimo Sedunense** is the cardinal of Sion, Matthäus Schiner.
- **Petro Falco** is very probably Peter Falck of Fribourg. *Constantio* is not identified.
- **Prospero** is probably Prospero Colonna; his surname is not written.
- **Gorio** is a man of the Medici who can go back to Rome. Goro Gheri, a Medici secretary, would fit by name, but nothing in the letters proves it.
- **The writers** do not sign. R5500 has several writers (*siamo stati*), R5553 has one.

## Doubtful places

- **R5500, row 2:** the end of *mandata* is blotted, and an extra sign *z* stands after it. The code sign in this row is light, and *cum* lacks its *m*.
- **R5500, row 3:** *pera sono* is so in the cipher; we take it as "it is". **Row 7:** a sign after the code sign is dark and may be struck out.
- **R5500, rows 13–14:** *la pa praticre* is so in the cipher. We take it as *la fa praticare*, "has it handled".
- **R5500, rows 17–19:** it is not clear who gives what to whom, above all for Genoa. Only the twenty thousand men, the pension and Parma and Piacenza are plain. The value *l* in *li restituirà* is set from the word, and *Genoa* lacks its last letter. **Row 23:** *che* and the *i* of *nominare* are supplied or set from the words.
- **R5553, rows 1–17:** the right edge is torn away. Longer supplements, such as *[cardina]le* and *[rteci]patione*, are ours. *Pr[o]spero* stands on a corrected place.
- **R5553, rows 28–31:** a large hole. The end, *preg[o la Signo]ri[a V]ostra*, is ours.
- **Marks read as nulls:** `O.` at the head of both letters, and `li`, `la`, `Lu`, `Li`, `lu`, which stand at the start of sentences. They may have a meaning that we miss.
- One AI-assisted reader (Anthropic Claude) made the sign lists. There was no blind second transcription.

## Reproduce

```bash
python experiments/exp37_sforza_verulano/run.py --control
```

The [sign lists, key table and edition](../experiments/exp37_sforza_verulano/) give every row. Source: DECODE R5500 and R5553, [DECRYPT project](https://de-crypt.org/decrypt-web/RecordsList). The images are not reproduced here.
