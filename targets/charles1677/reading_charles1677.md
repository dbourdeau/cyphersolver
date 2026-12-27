# charles1677 — reading

Full power of Charles XI for Bengt Oxenstierna and Johan Paulin Olivecrantz ("Olive Krantz" in the document), Nääs, 6 May 1677
(Riksarkivet SE/RA/25.3/4/II/7/B, item b). Latin. Nine cipher passages (444 groups, 169 distinct; 442 and 168 without P8a) set inside the clear text.

**Where the plaintext comes from.** A loose sheet kept with the full power (image 0004, left; the date *6 Maij 1677* on it is in pencil, in a later hand),
gives the Latin of every cipher passage, with the clear words of the full power underlined between them
(*vel*, *et Ejus*, *cum*, *tranquillitate*, *praesertim*, *reducenda*). It is the draft the cipher was made from,
or a contemporary decipherment. The key (key.tsv) was rebuilt from that sheet; it was not found in the archive.

Marks (from scripts/reading.py over the group-by-group alignment): plain = every group of the word has a value seen
at least twice; {probable} = a group of the word occurs only once; [restored] = letters the cipher skips, taken from the
sheet; ‹unresolved› = a group whose value conflicts with the rest of the key (writer's slip or open alignment).
Words read with our key alone: 44 sure of 93 (284 of 699 letters); 39 probable; 4 restored; 6 unresolved.
(The *et* of P7 has since proved to be a clear ampersand; see NOTES.)
The text itself is not in doubt where the contemporary sheet gives it. Recount of 27 Dec 2026: 89 of 93 words read;
the holes are [Sclavonicae], {penitus}, P8a and the slip in ‹Superioris› of Silesia. {Superioris} and {Inferioris} of
Lusatia, outside the sheet and each with one group seen only once, count as read because texts of 1676 and 1679 print the
same clause (period_parallel.md). Before: 88 of 94 (maintainer, round 28).

## Deviations of the cipher from the sheet (text the sheet does not give)
- P1, v4.L01: the cipher has **ac** (code 43, also *ac Superioris*) where the sheet writes *et*: *Serenissimum ac Potentissimum*.
- P1, v4.L13–14: the cipher has **ac Superioris et Inferioris Lusatiae, Dominum Marchiae Sclavonicae** where the sheet
  writes only *Schlavoniae*. This is the Emperor's official style; read with the key built on v4.L01–L12, aligned on the
  printed form of Leopold I's title.
- P7: the cipher has **penitus** (279 pe, 210 ni, 316 tu, 329 s) between *Nostra* and *consentanea*; the sheet omits it.
- P8a: **185.445** between clear *reducenda* and clear *et* is not on the sheet; 185 is aligned as *west* in P6
  (single occurrence), 445 occurs once. ‹unresolved›.
- v4.L08: 179 (= in, 5 times) stands where *pe* of *Superioris* is wanted: writer's slip for 279 (pe).
- v4.L10: the sheet writes *Wirtembarga Esitackae* (sic); the cipher follows its letters (110 e, 301 si, 309 te, 66 c, 187 ka, 76 e).

## The cipher passages, as read (Latin)
Clear text of the full power around each passage in italics.

*… Nos quoque adhuc licet eadem tamen praeter institutum et studium Nostrum belli tumultu implicitissimus, ejusdem scilicet belli incendio inter Nos et*
**P1** Serenissimum ac {Potentissimum} Principem {Dominum} {Leopoldum} {Electi} Romanorum Imperatorem semper Augustum Germaniae {Hungariae} {Bohemiae} {Dalmatiae} {Croatiae} et {Sclavoniae} Regem {Archiducem} Austriae Ducem {Burgundiae} {Brabantiae} {Styriae} [Carinthiae] et Carniolae Marchionem Moraviae Ducem Lucenburgiae ac ‹Superioris› et {Inferioris} Silesiae {Wirtembergae} ‹et› {Teckae} Principem {Sueviae} Comitem {Hapsburgi} {Tyrolis} {Kyburgi} et Goritiae {Landtgravium} Alsatiae {Marchionem} {Sacri} {Romani} ‹Imperii› {Burgoviae} ac {Superioris} et {Inferioris} Lusatiae Dominum Marchiae [Sclavonicae] portus Naonis et Salinarum totum Imperium
*Caeterosque eorum Confoederatos se diffundente, eandem tamen animi propensionem tranquillitati vel*
**P2** cum Imperatore {solum} *vel* **P3** {simul} {cum} {Imperatore} *et Ejus* **P4** {Confoederatis}
*reducendae addictam constanter foveamus.* … *Eisque plenam facultatem ac potestatem conferimus, sive simul sive in unius absentia ipsorum alteri in supranominato Negotio cum*
**P5** {altememorati} Imperatoris
*et Ejus Confoederatorum plena itidem potestate munitis Ministris conjunctim vel seorsim congrediendi, atque de honesta et secura tranquillitate*
**P6** {Legibus} {pacis} {Westphalicae} *praesertim* **P7** qua partem *&* jura Nostra {penitus} ‹consentanea› *reducenda* **P8a** ‹185.445› *et* **P8** {reducta} ‹specialique› {foedere} [firmanda] [stabiliendaque]
*agendi tractandi et concludendi, eaque omnia perficiendi, quae ad exortorum dissidiorum plenam compositionem et dictae Pacis atque amicitiae pristinae sinceram et omnimodam redintegrationem eandemque in futurum roborandam conducere videantur. …
Dabantur in Castris Nostris ad Nääs die 6 Mensis Maii Anno Millesimo Sexcentesimo Septuagesimo Septimo. Carolus.*

**What the cipher hides.** Not a separate peace as such: the clear text of the same power lets the envoys conclude "vel cum
Omnibus conjunctim vel cum Singulis seorsim" (with all together or with each one separately). The cipher covers every mention of
the Emperor, with his title, and the bases of the peace (Westphalia, Sweden's share and rights, a special treaty).

## Translation of the ciphered clauses (English)
"… since the fire of that war has spread between Us and **the Most Serene and Most Powerful Prince, Lord Leopold, elected
Roman Emperor, ever August, King of Germany, Hungary, Bohemia, Dalmatia, Croatia and Slavonia, Archduke of Austria …
Lord of the Slavonian March, of Port Naon and of Salins, and the whole Empire**, and their other confederates, We nevertheless
keep the same mind devoted to restoring tranquillity **either with the Emperor alone** or **together with the Emperor** and His
**confederates**." The envoys are empowered to meet "with **the said Emperor's** and His confederates' ministers … and to treat
of an honourable and secure tranquillity **by the laws of the Peace of Westphalia**, especially **as far as it fully agrees with
our share and rights**, to be restored, and **once restored, to be confirmed and established by a special treaty**".
