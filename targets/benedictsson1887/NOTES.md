# Victoria Benedictsson’s newspaper cipher, August 1887

Status: read in part, open avenues. The known geometric key reads 21 of 22 groups in the wedding announcement and most of a second notice on the same photographed page. One notice records a wedding corroborated by biographical sources. The other copies a contemporary report of Josephine Wessely’s death that was disputed in the press.

## Witness and credit

The single photograph `Chiffer_01.jpg` and the modern presentation of Benedictsson’s key are published by the Victoria Benedictsson family site. The upper heading is “Politiken för d. 23 Aug. 87.” The lower heading is “Aug. 87.” A flourish separates the four upper and eight lower lines. The site identifies the manuscript as an example of enciphered newspaper copying. The exact manuscript call number and current custody are unconfirmed. Lund University Library holds the major Benedictsson collection. [Family site](https://www.victoriabenedictsson.se/index.htm) · [Cipher photograph](https://www.victoriabenedictsson.se/VB_chiffer/Chiffer_01.jpg) · [Published key](https://www.victoriabenedictsson.se/VB_chiffer/Nyckel_01_400px.jpg) · [Lund University Library](https://www.ub.lu.se/om-universitetsbiblioteket/utstallningar/fem-kvinnor-i-universitetsbibliotekets-arkiv)

Victoria Benedictsson selected and enciphered the items. The newspaper writers supplied the original prose. Staffan Benedictsson’s family site published the witness and the key. Christina Sjöblad edited the complete Stora boken in 1978–85. Ebba Witt-Brattström’s 2008 selection uses the Sjöblad edition and marks decoded passages in bold. Searches in the 2008 text did not locate either notice. The Swedish Diachronic Corpus distributes Sjöblad’s volume III in plain text as svediakorp-inf03. A search of that file located Peter Nansen but no Brock, Wessely, Vessely, Karlsbad or Burgtheat. Neither notice shared a run of 16 normalized letters with the file. This check cannot exclude an illustration, omitted material or a reading in another edition. The printed volume and Birgitta and Bert Åkesson’s 2014 edition of the annotations calendars remain to be checked against the manuscript. [Corpus and download](https://sprakbanken-clarin.lingfil.uu.se/svediakorp/) · [Search method](edition.py) Andrew Beling’s contribution with AI agents is a sign-by-sign transcription, application of the exhibited key to both blocks, and the comparison with contemporary accounts of Wessely. [2008 editorial note](https://litteraturbanken.se/export/faksimil/lb11196878.pdf#page=805) · [Åkesson edition, ISBN 9789187247897](https://www.studentapan.se/kurslitteratur/victoria-benedictsson-dagbocker-1876-1888-9789187247897)

## Reading and replay

Two Sol high readers independently transcribed the page and its published key on 12 December 2026. The first pass read 89 of 96 groups. The second resolved ANRAABTE, HANS, OM and NÄGTET and identified two further uncertainties. The resulting reading has 21 of 22 groups in the upper notice and 70 of 74 in the lower one. The spelling ANNNEKSKIRKEN retains three visible N signs. We count split words where each part occurs. The clear numeral 27 and both headings are excluded.

The underlying input has 133 upper and 362 lower cipher sign tokens, including photographed nulls. The sign labels describe shapes rather than plaintext values. In [signs.tsv](signs.tsv), a slash represents a visible grouping, a question mark after a label marks an uncertain shape, and an exclamation mark introduces clear numerals. Punctuation is copied where seen. `zig` and `zigzig` are the two blind signs on the key graphic. The B/D roofs, M/S loops, and distinct marks on the crossed signs can be difficult to distinguish. The upper `IDAG` is one grouped word, and `N.` is the read initial. Ferdinand Peter Nicolai Nansen held the Højelse–Lellinge parish in August 1887. [Clergy register](https://slaegtsbibliotek.dk/2025/944264.pdf#page=110)

Run `python3 -I -B replay.py` from the target folder for the unedited reading. [First visual pass](first-pass.tsv) and its [checksums](INITIAL_SHA256SUMS) preserve the initial choices. The table in [key-read.tsv](key-read.tsv) is a local transcription of the public key for this replay. The [DB replay report](replay.json) compares corresponding cipher word groups and reading words, with all five differences classified as unread. [Reading](reading.tsv) · [English translation](translation.md)

## Independent evidence

Peter Nansen married Louise Brock in Lellinge on 23 August 1887. The same biographical entry identifies his father as the priest of Højelse and Lellinge. A 1904 biographical volume also records the marriage and Nansen’s employment at Politiken. Those sources corroborate the people and event. The 23 August issue itself is present in Politiken’s historical run, but the exact notice and page were not reached. [Dansk Biografisk Leksikon](https://biografiskleksikon.lex.dk/Peter_Nansen) · [1904 biographical volume](https://www.ronlev.dk/bibliotek/2724.pdf#page=69) · [Politiken archive access](https://www.cbs.dk/bibliotek/online-ressourcer/politiken) · [Royal Danish Library printing run and index](https://www.kb.dk/find-materiale/samlinger/avissamlingen/lister)

Independent contemporary coverage confirms Wessely, Karlsbad, the Burgtheater, and a suicide rumour. The 16 August *Hamburger Fremdenblatt* names the Berlin Börsen-Courier as the source of the rumour and attributes the death to illness, giving Friday instead of the copied report’s Saturday. The 18 August paper also explicitly disputes the rumour. This provides a contemporary control for the subject and the existence of the disputed story, while the precise source of the Danish text remains open. [Hamburger Fremdenblatt, 16 August 1887, PDF p. 6](https://img.sub.uni-hamburg.de/kitodo/PPN1699277745_18870816/PDF/PPN1699277745_18870816.pdf#page=6) · [18 August 1887, PDF p. 7](https://img.sub.uni-hamburg.de/kitodo/PPN1699277745_18870818/PDF/PPN1699277745_18870818.pdf#page=7) · [University of Vienna](https://geschichte.univie.ac.at/en/node/47235)

## Transcription doubts

The second reader recorded the [cipher signs](blind.tsv) and [alphabet](key-blind.tsv) before opening the first reading. [Comparison](adjudication.tsv). The diplomatic output leaves five groups open. The following suggestions are for the translation only.

- U03.3 - read: N. or F.; checked: image, decode, transcription; The initial looks like N. The interior dot that would make it F is unclear.
- L04.2 - read: FORGÄGE[S?]; checked: image, decode, transcription; The last sign is uncertain in FORGÄGE[S?], probably Danish forgjæves, in vain.
- L04.7 - read: HUSTRU with third sign unclear; checked: image, decode, transcription; The third sign is faded. The other signs and syntax favor HUSTRU, wife.
- L05.4 - read: SKIL{D/S}MISSE; checked: image, decode, transcription; A narrow loop could be D or S in SKIL{D/S}MISSE, divorce.
- L06.10 - read: DRÄBT[E]; checked: image, decode, transcription; The edge clips the last letter of DRÄBT[E].

## Remaining gaps

- U03.3 - blocker: illegible; The initial looks like N. The interior dot that would make it F is unclear.
- L04.2 - blocker: illegible; The last sign is uncertain in FORGÄGE[S?], probably Danish forgjæves, in vain.
- L04.7 - blocker: illegible; The third sign is faded. The other signs and syntax favor HUSTRU, wife.
- L05.4 - blocker: illegible; A narrow loop could be D or S in SKIL{D/S}MISSE, divorce.
- L06.10 - blocker: illegible; The edge clips the last letter of DRÄBT[E].
- Newspaper sources - blocker: workable; The upper heading gives the date but the original issue page has not been matched. The lower report does not name its newspaper. The August 1887 issues of the [Berlin title](https://zefys.staatsbibliothek-berlin.de/list/title/zdb/27665847/) were absent from the public calendar consulted.

## Escalation

- [x] siblings: Both notices on the available photograph were transcribed. Custody and adjacent manuscript leaves are unconfirmed.
- [x] clear-pages: Checked both headings and family commentary. The preceding or following manuscript pages are unavailable in the cited exhibit.
- [x] known-keys: Applied the author's alphabet as published by the family.
- [x] print: Compared the 2008 selection, the corpus version of volume III, contemporary Hamburg coverage and biographical accounts. No exact Danish printing located.
- [n/a] key-rebuild: The photographed alphabet gives the values. The outstanding problems concern indistinct handwriting and the cut edge of the photograph.
- [x] retry: A second sign inventory and enlarged views yielded four upgrades and two downgrades. All five remaining doubts count as holes.
