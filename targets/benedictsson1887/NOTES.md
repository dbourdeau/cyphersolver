# Victoria Benedictsson’s newspaper cipher, August 1887

Status: read in part, 91 of 96 cipher word groups (15 Dec 2026). The known geometric key reads 21 of 22 groups in the wedding announcement and 70 of 74 in a second notice on the same photographed page. The five other groups hold a doubtful or unread sign and count as holes; a printed Danish parallel suggests the four words of the lower notice, which the reading shows in brackets. One notice records a wedding corroborated by biographical sources. The other copies a contemporary report of Josephine Wessely’s death that was disputed in the press.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Witness and credit

The single photograph `Chiffer_01.jpg` and the modern presentation of Benedictsson’s key are published by the Victoria Benedictsson family site. The upper heading is “Politiken för d. 23 Aug. 87.” The lower heading is “Aug. 87.” A flourish separates the four upper and eight lower lines. The site identifies the manuscript as an example of enciphered newspaper copying. The exact manuscript call number and current custody are unconfirmed. Lund University Library holds the major Benedictsson collection. [Family site](https://www.victoriabenedictsson.se/index.htm) · [Cipher photograph](https://www.victoriabenedictsson.se/VB_chiffer/Chiffer_01.jpg) · [Published key](https://www.victoriabenedictsson.se/VB_chiffer/Nyckel_01_400px.jpg) · [Lund University Library](https://www.ub.lu.se/om-universitetsbiblioteket/utstallningar/fem-kvinnor-i-universitetsbibliotekets-arkiv)

Victoria Benedictsson selected and enciphered the items. The newspaper writers supplied the original prose. Staffan Benedictsson’s family site published the witness and the key. Christina Sjöblad edited the complete Stora boken in 1978–85. Ebba Witt-Brattström’s 2008 selection uses the Sjöblad edition and marks decoded passages in bold. Searches in the 2008 text did not locate either notice. The Swedish Diachronic Corpus distributes Sjöblad’s volume III in plain text as svediakorp-inf03. A search of that file located Peter Nansen but no Brock, Wessely, Vessely, Karlsbad or Burgtheat. Neither notice shared a run of 16 normalized letters with the file. This check cannot exclude an illustration, omitted material or a reading in another edition. The printed volume and Birgitta and Bert Åkesson’s 2014 edition of the annotations calendars remain to be checked against the manuscript. [Corpus and download](https://sprakbanken-clarin.lingfil.uu.se/svediakorp/) · [Search method](edition.py) Andrew Beling’s contribution with AI agents is a sign-by-sign transcription, application of the exhibited key to both blocks, and the comparison with contemporary accounts of Wessely. [2008 editorial note](https://litteraturbanken.se/export/faksimil/lb11196878.pdf#page=805) · [Åkesson edition, ISBN 9789187247897](https://www.studentapan.se/kurslitteratur/victoria-benedictsson-dagbocker-1876-1888-9789187247897)

## Reading and replay

Two Sol high readers independently transcribed the page and its published key on 12 December 2026. The first pass read 89 of 96 groups. The second resolved ANRAABTE, HANS, OM and NÄGTET and identified two further uncertainties. The resulting reading has 21 of 22 groups in the upper notice and 70 of 74 in the lower one. The spelling ANNNEKSKIRKEN retains three visible N signs. We count split words where each part occurs. The clear numeral 27 and both headings are excluded.

The underlying input has 133 upper and 360 lower cipher sign tokens (362 before the correction of L04.2), including photographed nulls. The sign labels describe shapes rather than plaintext values. In [signs.tsv](signs.tsv), a slash represents a visible grouping, a question mark after a label marks an uncertain shape, and an exclamation mark introduces clear numerals. Punctuation is copied where seen. `zig` and `zigzig` are the two blind signs on the key graphic. The B/D roofs, M/S loops, and distinct marks on the crossed signs can be difficult to distinguish. The upper `IDAG` is one grouped word, and `N.` is the read initial. Ferdinand Peter Nicolai Nansen held the Højelse–Lellinge parish in August 1887. [Clergy register](https://slaegtsbibliotek.dk/2025/944264.pdf#page=110)

Run `python3 -I -B replay.py` from the target folder for the unedited reading. [First visual pass](first-pass.tsv) and its [checksums](INITIAL_SHA256SUMS) preserve the initial choices. The table in [key-read.tsv](key-read.tsv) is a local transcription of the public key for this replay. The [DB replay report](replay.json) compares corresponding cipher word groups and reading words, with 91 groups exact, four marked with brackets and one unread. [Reading](reading.tsv) · [English translation](translation.md)

## Independent evidence

Peter Nansen married Louise Brock in Lellinge on 23 August 1887. The same biographical entry identifies his father as the priest of Højelse and Lellinge. A 1904 biographical volume also records the marriage and Nansen’s employment at Politiken. Those sources corroborate the people and event. The 23 August issue itself is present in Politiken’s historical run, but the exact notice and page were not reached. [Dansk Biografisk Leksikon](https://biografiskleksikon.lex.dk/Peter_Nansen) · [1904 biographical volume](https://www.ronlev.dk/bibliotek/2724.pdf#page=69) · [Politiken archive access](https://www.cbs.dk/bibliotek/online-ressourcer/politiken) · [Royal Danish Library printing run and index](https://www.kb.dk/find-materiale/samlinger/avissamlingen/lister)

Independent contemporary coverage confirms Wessely, Karlsbad, the Burgtheater, and a suicide rumour. The 16 August *Hamburger Fremdenblatt* names the Berlin Börsen-Courier as the source of the rumour and attributes the death to illness, giving Friday instead of the copied report’s Saturday. The 18 August paper also explicitly disputes the rumour. This provides a contemporary control for the subject and the existence of the disputed story, while the precise source of the Danish text remains open. [Hamburger Fremdenblatt, 16 August 1887, PDF p. 6](https://img.sub.uni-hamburg.de/kitodo/PPN1699277745_18870816/PDF/PPN1699277745_18870816.pdf#page=6) · [18 August 1887, PDF p. 7](https://img.sub.uni-hamburg.de/kitodo/PPN1699277745_18870818/PDF/PPN1699277745_18870818.pdf#page=7) · [University of Vienna](https://geschichte.univie.ac.at/en/node/47235)

## Print parallel for the lower notice (15 December 2026)

A search of the Royal Danish Library's Mediestream newspapers for Wessely and Karlsbad in 1887 returned one hit: *Fredericia Dagblad*, 22 August 1887, page 2, under "Udlandet". [Page](https://www2.statsbiblioteket.dk/mediestream/avis/record/doms_aviser_page%3Auuid%3Ac93c96f5-f1bc-474d-9616-314d57924965/query/Wessely%20Karlsbad%20py%3A1887) Read on screen from the page image, it runs (Fraktur, line breaks removed):

> En bekjendt wiensk Skuespillerinde Josephine Wessely har taget sig af Dage i Karlsbad forrige Lørdag. Hun stod i Forhold til en af sine Kammerater ved Hofburgtheatret, og følte sig højst ulykkelig over, at denne, der var gift, ikke kunde ægte hende. Forgjæves anraabte de begge hans Hustru om at samtykke i en Skilsmisse. Hun afslog det. Frøken Wessely ansøgte da om sin Afsked fra Burgtheatret, men denne blev hende nægtet. Saa dræbte hun sig nu lige inden den ny Sæsons Begyndelse. Hun var 27 Aar gammel, meget smuk og talentfuld.

It is the same item as the cipher copy. It is not word for word Benedictsson's source: the print has "En bekjendt wiensk Skuespillerinde" where the cipher has DEN BEKENDTE VIENSKE SKUESPILLERINDE, and the cipher lacks the clause on the colleague being married and the sentence "Hun afslog det". Which paper she copied, and whether she or that paper shortened the item, is not known. The print has Forgjæves, Hustru, Skilsmisse and dræbte where the cipher copy has its four doubtful words. It is a parallel print and probably not her copy, not a plain text beside the cipher, so the sign doubts remain: the reading brackets those letters and the four words still count as holes (README Conventions).

The same day's image check also corrected the transcription of the word after BURGTHEATERET (L04.2). The earlier token string had ten signs (`jdot lambda 8 5 N? 2? 8? H foot H`) and gave FORÄ???ENE. The photograph shows eight: `jdot lambda 8 curve 5 ? H bnarrow`, which the second blind reader had also seen. The key gives FORGÄ?ES; the sixth sign (curve or crossed V) is not settled by the 800-pixel photograph.

For the upper notice, *Skive Avis* of 22 August 1887 ("To Vielser") announces the marriage for the following day in different words and names no pastor. No *Politiken* page was seen: a Mediestream search limited to `familyId:politiken` on 23 August 1887 returned nothing. The pastor's initial stays open.

## Transcription doubts

The second reader recorded the [cipher signs](blind.tsv) and [alphabet](key-blind.tsv) before opening the first reading. [Comparison](adjudication.tsv). On 15 December the write-up session enlarged the family-site photograph.

- U03.3 (pastor's initial) - read: not read, N. or F.; checked: image, decode, transcription; the second reader saw an N-like foot with an F-like upright; the 800-pixel photograph does not decide.
- L04.2 (sixth sign of FORGÄ?ES) - read: Forgä[v]es; checked: image, decode, transcription; eight signs on the photograph; the printed parallel has Forgjæves.
- L04.7 (third and fourth signs) - read: Hu[st]ru; checked: image, decode, transcription; signs faded at this resolution; the printed parallel has Hustru.
- L05.4 (narrow loop) - read: Skil[s]misse; checked: image, decode, transcription; D or S by shape; the printed parallel has Skilsmisse.
- L06.10 (last sign at the cut edge) - read: dräbt[e]; checked: image, decode, transcription; the edge clips the sign; the printed parallel has dræbte.

## Remaining gaps

- U03.3 - blocker: illegible; the pastor's initial, N. or F., is not decided by the photograph, and no print naming the pastor was found.
- L04.2 - blocker: illegible; the sixth sign of FORGÄ?ES is not decided by the photograph; the parallel print has Forgjæves.
- L04.7 - blocker: illegible; two faded signs in HU??RU; the parallel print has Hustru.
- L05.4 - blocker: illegible; D or S in SKIL?MISSE; the parallel print has Skilsmisse.
- L06.10 - blocker: illegible; the edge clips the last sign of DRÄBT?; the parallel print has dræbte.

The newspaper pages Benedictsson copied from (Politiken for the upper notice, unnamed for the lower) are not identified. That is a collation question.

## Escalation

- [x] siblings: Both notices on the available photograph were transcribed. Custody and adjacent manuscript leaves are unconfirmed.
- [x] clear-pages: Checked both headings and family commentary. The preceding or following manuscript pages are unavailable in the cited exhibit.
- [x] known-keys: Applied the author's alphabet as published by the family.
- [x] print: 2008 selection, corpus volume III, Hamburg press, biographical accounts; Mediestream search of 15 December found the lower item in Fredericia Dagblad and a different announcement of the wedding in Skive Avis.
- [n/a] key-rebuild: The photographed alphabet gives the values. The outstanding problems are indistinct handwriting and the cut edge of the photograph.
- [x] retry: A second sign inventory, then on 15 December a retranscription of L04.2 and a check of the doubtful words against the printed parallel.
