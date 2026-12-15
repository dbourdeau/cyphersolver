# Three Manteuffel papers of August 1716 read with key v1 unchanged

Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, 10026 Geheimes Kabinett, Loc. 00695/03 (digital copy
`https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/NNNN.jpg`). Letters of Ernst
Christoph von Manteuffel from Berlin, written in clear French with runs of figures in the cipher of this target
(`../key/key_v1.tsv`: Dr. Feldman's 1925 slip plus the second alphabet completed in this target). L and R are the left and
right pages of a file.

| Paper | Source | Groups | Readers agreed | Unread | Strict cover | 1,000 shuffled keys, max |
|---|---|---|---|---|---|---|
| Manteuffel to Flemming, Berlin, 8 Aug 1716 | ff. 200r-206v, files [0249](https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/0249.jpg)R to [0256](https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/0256.jpg)L (whole letter) | 986 (985 in the settled file, 18 of them struck or inked out) | 912 | 26 | **0.914** (694/759) | 0.667 |
| "Extrait de la lettre à 449. datée à Berlin le 8. d'Août 1716", sent to Flemming with the letter above | ff. 208r-209v, files [0257](https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/0257.jpg)R to [0259](https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/0259.jpg)L (whole) | 588 | 559 | 9 | **0.924** (460/498) | 0.690 |
| Manteuffel to Flemming, Berlin, 20 Aug 1716, "Duplicat", first part | ff. 252r-255r, files [0318](https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/0318.jpg)R to [0321](https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/0321.jpg)R (ff. 255v-258 not read) | 812 | 799 | 6 | **0.900** (557/619) | 0.675 |

All three clear the pass mark set before decoding (strict word cover of at least 0.85 and above every one of 1,000
shuffled keys). The third is the closest to the mark (0.900).

**How it was done.** Before any of these papers was transcribed (the order of stamp and transcription rests on local
file times: the two transcriptions were written between 10:04 and 10:40 GMT), a protocol fixed the key (v1 unchanged), the frozen
round-1 scripts, the pass mark and the rule for choosing papers (untried French papers of Loc. 00695/03 in archive order
from file 0249; long papers cut at a page fixed in advance). Its manifest was hashed and the hash alone was stamped by an
RFC 3161 time-stamping authority (DigiCert, 9 Dec 2026 09:52:26 GMT; `freeze/`, check with
`openssl ts -reply -in freeze/manifest.digicert.tsr -text`). One reader (an AI agent of ours, Claude Opus 5.5)
transcribed each paper; a second AI reader of ours, which never saw the key, any decode or the first transcription,
transcribed it again from the archive's images (`transcription/raw/`, `_A` and `_B`). The comparison and every
settlement are recorded (`transcription/settlement/`): where the two best readings differed, the first reader looked at an
enlarged crop of that group without decoding it and took a reading only if the image decided it; otherwise the group
stays `{a|b}` and is unread. Each settled file was hashed before it was decoded. The first reader knows key v1 (it is
published here); papers were decoded one at a time, so the transcriptions of the second and third papers were made after
the first paper had been decoded. While fixing the papers from their headings, the first reader saw about 18 groups of a paper
in the frozen batch that was not reached (file 0363R) and three lines of figures of an excluded German paper (file
0375R); nothing was decoded before the freeze. These are applications of a known key, not held-out
tests of a break.

**Check without the settlements.** Scored with the same frozen scripts, the second reader's transcription alone (made
without the key) also passes: 0.898, 0.908 and 0.906 (shuffled maxima 0.668, 0.697, 0.676).

`python3 -I verify.py [path/to/fr_words.json]` (from this folder) checks the settled files' hashes, rebuilds every
decryption with the frozen round-1 scripts and reruns the three scores: all as recorded (run twice, 9 Dec 2026).

No image, crop or derivative is included. Credit: Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden.

**Who read them before us.** No decipherment of the figures is written on these pages, and no earlier reading of these
papers was found (the target's prior-art searches). In the 8 August letter 12 cipher groups are inked out and a name or title is written over ten of them ("Ilgen", "Ilg." twice, "Pocey" (first letter partly hidden), "mant.", "V.E." twice, "Il", "le Czar", and a word read as "Loss" (written "Loß" or "Loſs"; letters uncertain)); two legible groups struck through with a line (198 799, run 13) carry "Il", and "Ilgen" is also written over the legible runs that decode "mon voisin" (run 1) and "le voisin" (run 17). In the extract "le Roy de Prusse" stands over one inked-out group. The writer and date of these glosses are not known; the inked-out figures are illegible, so the glosses give no code values (198 is Ilgen on the 1925 slip, which fits the "Il" over 198). Dr. Feldman (Kraków, 1925) recovered the main alphabet. A sheet of trial decipherments in a German hand,
filed between ff. 285 and 286 (files 0361-0362), works on German passages with the codes of the 1925 slip; it touches
none of the runs read here and its writer is not identified.

**What rests on one reader.** The clear French around the cipher was read once, by the first reader; it is summarised
below and is approximate. The cipher groups were read twice. Values outside the key (96, 101, 102, 130, the name codes)
and all three-digit groups of 500-1110 (nulls in every place read, inferred) are holes in the scores. Eight of them
stand inside a word ("Lubli[900]n", "favo[630]rite", "seck[1000]endorff", "di[1110]re"), where only a null fits; the
others stand next to a name code. The target's NOTES list 543, 713, 719 and 722 among unresolved name codes; 713 and 722
occur here ("par [713] [196] [822]", "[196] [722] fît le pas") and are read as nulls, which differs from that list.

**Unread groups** (left as `{a|b}` in the settled files; run and group numbers as in the files):
- 8 Aug: r1 g7 {63|65}; r3 g7 {53|5.3}; r7 g1 {57|53}, g21 {66|86}; r9 g27 {63|66}; r10 g46 {28|23}; r18 g3 {83|58};
  r19 g7 {63|65}; r23 g28 {98|90}; r25 g2 {11|4}, g27 {30|38}, g30 {30|38}; r30 g15 {13|63}, g19 {12|13}; r33 g2 {2|3};
  r41 g2 {198|196}; r42 g7 {64|67}, g29 {107|102}, g41 {16|76}, g90 {81|61}; r43 g11 {67|61}; r48 g3 {137|437};
  r49 g7 {67|61}; r53 g1 {30|38}, g3 {85|25}, g21 {63|83}. Blotted or struck (18 tokens, left out): r4 (four groups
  struck through with a line), r6, r13 (two), r26, r35-r38, r45, r50-r52, r54 g11, r55.
- Extract to 449: r1 g2 {7|4}; r5 g2 {53|57}; r6 g5 {89|69}, g32 {24|124}, g59 {76|78}; r10 g8 {67|61}; r16 g41 {8|?}
  (at the gutter); r17 g2 {80|30}, g6 {64|67}; blotted r9.
- 20 Aug: r7 g6, r18 g26, r21 g2 {109|107} (the last figure is an open loop; it may be 104); r13 g23 {20|10}
  (overwritten); r14 g31 {7832|78.32}; r18 g19 {67|61}.
Many groups of the 8 August letter and the extract are crossed by long later pen strokes with small numbered markers
("2/", "3/" ... "16/") that also cross clear words; they look like marks for making extracts, not cancellations, so the
groups under them were read and marked doubtful where the stroke hides a figure.

**Cold check.** A second AI agent of ours (Claude Opus 5.5), which built none of this, fixed a sample by rule before
opening these files (every run numbered 1 mod 4, the first and last run, and five groups around every group where the
settled file differs from either transcription or is doubtful: 1,010 groups in all), read it from the archive's images,
and had a third AI reader read it blind. Against the settled files: 8 Aug, 487 groups, the checker 413 exact plus 48
compatible with a `{a|b}`, the third reader 411 plus 50; extract, 215 and 253 groups, 188 and 227 exact; 20 Aug, 308
groups, 297 and 294 exact. The scored files were not changed (the protocol allows no re-settling after decoding); these
groups are better read as doubtful or otherwise:
- 8 Aug r41 g6: the settled 20 gives "quc"; the image, the second reader, the checker and the third reader have 30
  ("que").
- 20 Aug r19 g5: the settled 66 gives "daos"; the figure is 60 on the image (a small o with no ascender), as the second
  reader, the checker and the third reader have it ("dans").
- Not decided by the image, though the settled file has one value: 8 Aug r7 g33 (31 or 71; three readers 71), r25 g48
  (25, or 65/85 under the stroke), r42 g57 (30 or 70), r42 g77 (100, 110 or 120, blotted); extract r4 g17 (17, 14 or
  19, under the stroke), r5 g16 (38 or 30), r16 g2 (68 or 66). In the three extract groups the settled value gives a
  misspelling ("lbdessus", "lgs nôtres", "cprps") and the other reading the expected word; in the four 8 Aug groups the
  settled value fits the sense. 8 Aug r7 g33 and r41 g6 were kept from the first transcription against a different
  single value of the second reader without a line in `transcription/settlement/`, which lists only the groups that were
  changed.
Scored with the same frozen scripts, the two key-blind readings of the sample stay well above the shuffled keys: whole
runs only, 0.927
and 0.953 (8 Aug), 0.895 and 0.882 (extract), 0.883 and 0.854 (20 Aug), shuffled maxima at most 0.760; with the sampled
groups put into the settled files, 0.899/0.915, 0.906/0.911, 0.905/0.894, shuffled maxima at most 0.695.

**Group 11.** Key v1 gives 11 = a. In these three papers 11 occurs 24 times and in every one of them it adds a letter
the sense does not need ("polonoais", "à l[a]ublin", "paarrapport", "comamerce", "seconader", "eanquestion", "et
aaux", "voir périr [a] la Silésie"); it behaves as a null. This was seen after decoding and is not tested; key v1 is
kept unchanged here, and the surplus a is left in the decryptions.

## 8 August 1716: Manteuffel to Flemming, Berlin (ff. 200r-206v)

Heading "A Berlin ce 8. d'Août 1716", numbered "31" and "1."; at the foot of f. 200r a note in another hand, "à
Gniewaszow le 28. d'août 1716" (as read once; perhaps where it was received).

### Text (cipher passages in bold, decryption split into words and lightly normalised; unedited text in `decryption/`; [ ] = not given by the key)

> [Clear passages summarised from a single reading; names as read once] Having received Flemming's letter of 27 July by estafette, Manteuffel at once made it a subject of
> conversation with **[733] mon v[o]isin** ("Ilgen" written above). He began by telling him that although he had made it
> plain **qu'il ne conseilleroit pas [101] [504] [196 = le Roi de Prusse]** to reflect on the projects which a perhaps
> indiscreet zeal **pour [l']intérêt de [196]** had made him raise again, he believed the moment had come.
> The conjunctures were such that **[734] [196] en profitât**, *aut nunc aut nunquam*; as a good Pomeranian he would have
> no rest until it was done. [Blot, "Ilgen" above] replied, blushing, that Manteuffel knew the map of this court better
> than he, and asked whether such things were practicable now, given the difficulties he had raised. Manteuffel answered
> that he knew them by heart, the main ones being:
> 1.) Que **[l]a négociation étoi[t] trop avancée à Lublin, que la paix seroit faite presqu'aussitôt que [196] pourroit
> faire entrer un corps de troupes e[n] [158 = Pologne], et qu'ainsi le prétexte de vouloir pacifier les troubles
> cesseroit**;
> 2.) Qu'il faudroit être **seur du [279 = le Czar]**;
> 3.) de quelques **grands du ro[y]aume** — for that is what he said in their last conversation.
> [Blot, "Il" above] interrupted: **nous craignons de nous attirer une guerre avec les Polonois**. Manteuffel rose coldly,
> saying it was beyond his strength to give courage to one who had none, but that he had shown the way **aux plus
> grands avantages auxquels un [196] sauroit aspirer**; he had done the duty of a good servant; **a [513] [196]** neglects
> it, that is his affair: "ich habe meine Seele gerettet". **Mais le voisin m'arrêta** ("Ilgen" above).
> Manteuffel told him **que [l]a négociation à Lublin me paroissoit rembr[o]uillée à cause de l'opiniâtreté des
> chefs des [154 = les confédérés]**, told him **l'avanture de [513] [150]**, at which **[198 = Ilgen]** was greatly surprised,
> and **que [734] [162] même désespéroit de la pai[x]**. When he showed him **les premières lignes du plan de [135]**,
> and told him **que je croyois le général Renne actuellement en marche pour nous aider à mettre [154] à la raison**,
> he jumped from his chair, repeating "ce seroit le Diable".
> He questioned him at length on the affair of [blot, "Pocey" above; probably the "Mr. Pocei" whom, as the
> extract to 449 says in clear, some confederates wanted to sabre]; Manteuffel let him see **que [770] [150]
> avoit été depuis longtemps pour [131 = le Roi] malgré les apparences pour le contraire**. Asked **si nous avions fait
> ouverture à [162] et au [279] [510] de la grande affaire**, he said no, but that it sufficed **que des Polonois mêmes
> trouvoient la continuatio[n] de l[a] guerre nécessaire**, **et que [288 = les Russiens] se mettoient en état de se
> joindre à nous**, and that their appetite would come in eating, **et qu'une petite guerre avec les Polonois ne leur
> feroit certainement pas tant de peur qu'au [196], dès qu'il y auroit du profit à faire**.
> Another turn he took with the same man [blot, "Ilg." above]: he had always said the idea of the whole affair
> came from [blot, "mant." above], and Ilgen had wanted to know the opinion of [blot, "V.E." above]; so he told him that
> [blot, "V.E." above] had answered **que [788] elle ne demanderoit pas mieux que de rendre service au [196]**, but that she
> judged, from his reports of his conversations **avec [788] [198?] que [195]** would be too afraid to undertake such a
> work, **et que, si jamais [131] pens[o]it à des projets de cette n[a]ture, il feroit mieux de s'entendre là-dessus
> avec des gens plus résolus**. **Et pour luy confirmer que je dis[o]is vrai**, he read him an article of Flemming's
> letter of 23 July: **je loue votre [z]èle pour [732] [196]; [198] même** has had this affair at heart and only sought a
> good occasion; *sed fata aliter disposuerant*.
> Finally [blot, "Il" above] asked him not to think the affair broken off, and asked whether **[196] [732]**
> could have it raised with **the [279] [633]**; Manteuffel agreed, provided he named **ny [137 or 437] ny notre c[o]eur**.
> Ilgen said his intention was only to have [blot, "le Czar" above] sounded *proprio motu* on the troubles in Poland.
> He has written on this in haste, in the enclosed terms, to [blot, "Loss" (letters uncertain) above], hoping Flemming will approve, *rebus sic stantibus*; the
> [blot] principal **sera de faire [e]n[t]rer un corps prussien en [158]**; the rest will follow. **J'ai mandé aussi à
> Secken[100]or[blot]** to come here at once. [Blot, "Ilg:" above] told him that Morstein had urged the C.
> Metternich to bring the King of Prussia into Polish affairs on the confederates' side; Manteuffel had answered that if
> the confederates went too far and thought, for instance, **à se défaire du [131] [732]**, the King of Prussia would
> certainly not leave "us" without help; and Ilgen was wrong **s'il croyoit que je sollicitois du secours**, for he had
> set the matter going solely for the service of the King of Prussia.

Notes (inferred, not image-checked beyond the settlement):
- 158, 196, 198 and 154 are the 1925 slip's codes; 279 (the Czar), 131 (King Augustus) and 288 (the Russians) as
  identified upstream. 101, 135, 137/437, 150, 162, 195 and 733 are unidentified. "Ilgen" written over run 1 and the
  decryption "le voisin" in run 17 suggest that "mon voisin" is a cover name for Ilgen; this rests on the glosses, whose
  writer is unknown, and fits code 198 (Ilgen on the slip) for the same interlocutor in run 22.
- "Secken[100]or…" is probably Seckendorff, whose name is in the 20 August letter (run 11, "seck[1000]endorff"); a
  guess from the spelling. Renne is in cipher ("le général Renne").
- Clerk's slips kept as decoded: "rembr[o]uillée", "Lublin" written "Lubli[900]n" with a null. The surplus a in
  "polonoais", "affairae", "nécessairae", "à l[a]ublin" comes from group 11; see "Group 11" above.

### English summary

Manteuffel reports a long conversation with Ilgen, the Prussian minister (called "my neighbour" in the cipher; the
identification rests on the glosses and on code 198), about a Prussian intervention in Poland: Ilgen objected that peace was close at
Lublin, that the Czar's agreement was needed and that Prussia feared a war with the Poles. Manteuffel told him the
negotiation was stalled by the confederate chiefs, that General Renne was marching to help Saxony, that the Poles
themselves wanted the war to go on and the Russians were ready to join; he read Ilgen a passage of Flemming's letter
praising his zeal. Ilgen asked him not to regard the affair as broken off and proposed having the Czar sounded
"of his own motion". Manteuffel has written accordingly to (probably) Loss, and has summoned (probably) Seckendorff.

## "Extrait de la lettre à 449. datée à Berlin le 8. d'Août 1716" (ff. 208r-209v)

Docket at the foot of f. 208r: "à la lettre de Mr. le Baron de Manteufel le 8e d'août 1716". The extract is of
Manteuffel's letter to the person coded 449; the heading gives only the code. 449 is not identified: the letter asks him
to work on the Czar ("Si vous pouviez faire en sorte que [le Czar] fît savoir au [Roi de Prusse] ..."), and Loss's letter
of 18 Aug 1716 (in `../loss-aug1716/`) reports a proposal that "[449]" had lately made to the Czar.

> [Clear, f. 208r, summarised from a single reading; names as read once] Affairs in Poland, which were on the point of settlement, seem more confused than ever;
> some confederates found the plenipotentiaries' answer fairer than they had dared hope, others did not and went so far
> as to want to sabre Mr. Pocei, who took refuge in the Saxon army; the division of Gniazdowski mocks the armistice; there
> are Swedish officers among the confederates, among them a colonel Steenflicht. As the Czar has engaged to use force
> against whichever party refuses peace on the preliminaries agreed at Danzig, it should now be represented that it is
> time to make the declaration felt, the more so as the confederates try to sow discord among the northern allies by
> insinuating to the Prussian court that it could obtain great advantages from them, which that court so far calls a
> chimera.
> Si vous pouviez faire en sorte que **[?] [735] [279] fît savoir au [196] [734] que les troubles** en Pologne allant plus
> loin qu'on n'avoit cru, S.M. Czar. seroit bien aise que S.M. Prussienne (inserted between the lines), après
> **s'être entendu là-dessus avec nous autres, voulût envoyer un corps de troupes dans la haute [158] pour donner**
> d'autant plus de **poids au congrès de [L]ublin**, je crois que vous rendriez grand service au Roi n.m. Mais il faudra
> le faire en sorte qu'on ne nous soupçonna pas d'être déjà **d'intelligence là-dessus avec la cour de Prusse** et de
> cacher quelque autre dessein là-dessous. Il faudroit pour cet effet 1.) faire valoir notre désir sincère pour la paix
> [...]. 2.) Vous pourriez insinuer que, comme **[?] les troupes [288] et les nôtres** auroient assez à faire de
> l'autre côté **de la [V]istule pour mettre [154] à la raison et pour veiller en même tems sur les** Turcs et Tartares,
> que les confédérés voudroient mêler dans leur jeu, il seroit utile à la tranquillité du royaume et même à la cause
> commune que **[196] a [722]** fît le pas susdit, pour **mettre le hola en deçà de ladite rivière** avant que le feu
> devînt plus grand. 3.) En prenant ces mesures, le Czar empêcheroit [blot; "le Roy de Prusse" above] de faire peut-être
> quelque pas contraire au bien commun; car bien que ce prince soit jusqu'icy dans des sentiments fort équitables,
> **[154] pourr[o]ient luy faire envisager de si grands avantages** qu'il pourroit y donner les mains au préjudice de la
> ligue, ce qui ne seroit pas à craindre si nous (c'est à dire **[733] [279] et [131]**) prenions nous-mêmes des mesures
> **avec luy**, veu surtout qu'il dépendra toujours de nous de **nous retirer de lu[i] et de mettre des bornes à** ses
> desseins, en cas qu'il voulût aller plus loin qu'il ne nous conviendroit. 4.) The confederates' main aim is
> to make a diversion for the King of Sweden and turn the Czar from the Scania project; nothing is more natural than to
> upset their plans **par [713] [196] [822]**, qui d'ailleurs sera sans doute bien aise de **faire subsister** durant
> quelque tems **un corps de troupes aux dépens des Polonois**. 5.) Vous pourriez aussi donner à connoître que nous ne
> **o[s]eri[o]ns en faire la proposition au [730] [196] [1000]** de peur de déplaire au Czar, et que celui-là même a trop
> d'égard pour **[813] [279] pour [102] prêter l'oreille sans l'approbation de [279]**. [...] si ces insinuations venoient
> à être communiquées à **la cour de [194]**, elle ne s'imagine que nous nous défions véritablement d'elle. Manteuffel
> communicates all this to the Field Marshal (Flemming).

Notes: 194 is unidentified (by context a court, perhaps Berlin; a guess). "[102] prêter" is probably "lui prêter"
(102 outside the key). Clerk's slips, checked on the image: "corrps" (78 written twice), "daos" (66 for 60), "nublin"
(63 for 53). "aaraison" and "aauec" come from group 11 (see "Group 11" above). "la haute [158]" is kept as written; the
English "Great Poland" below is an interpretation.

### English summary

Manteuffel asks 449 to get the Czar to tell the King of Prussia that, as the Polish troubles were spreading, he would
welcome a Prussian corps in "la haute Pologne" (probably Great Poland, adjoining Brandenburg; after agreement with Saxony) to add weight to the Lublin congress, while hiding
any prior understanding with Berlin. Arguments to use: Russian and Saxon troops are busy beyond the Vistula with the
confederates, Turks and Tatars; acting together would stop the confederates tempting Prussia against the league, and
Saxony could always withdraw; a Prussian corps quartered at Polish expense would upset the confederates' plan to divert
the Czar from Scania; Saxony dared not propose it itself for fear of offending the Czar.

## 20 August 1716: Manteuffel to Flemming, Berlin, "Duplicat", first part (ff. 252r-255r)

Heading "Duplicat. à Berlin ce 20. d'Août 1716" (the first copy is ff. 236-242, files 0295-0302, not read here). It
answers four letters of Flemming of 3, 4, 5 and 10 August.

> [Clear passages summarised from a single reading.] 1. [On Flemming's letter of 3 August] After finding **[195] si molle par rapport aux avantages qu'elle pourroit se
> faire en [158]**, je n'en ai presque plus fait mention, à moins que **[198]** n'ait commencé lui-même d'en parler. On
> what Flemming writes of **[424]**, que j'ai cru notre **favo[630]rite** depuis les bontez que **[712] [131] et son
> ministère** luy ont témoigné: Je suis persuadé que **[196] auroit envoyé il y a 4 semaines un [?]orps dans le Werder**
> pour peu qu'on l'y eût poussé, parce que dans ce tems-là **sa crainte des [154]** n'étoit pas à beaucoup près si grande
> qu'elle est devenue depuis; but he will not stop working at it. Flemming will have seen from his letters to Mr. le C.
> de Wackerbart that the Swedes among the confederates were known here; it has been one of his strongest arguments to
> prove qu'il faut considérer **[714] [168] en [158] comme si [215] même étoit à la tête**. "Mon intention, en vous
> envoyant un nouveau chiffre, n'a pas été que nous en servissions ordinairement; mais dans des cas tout particuliers."
> 2. Flemming's reasoning of the 4th is excellent; but let him remember Mr. Goes's quip "gy pypt vergeefs als het beest
> niet pissen wil", and the saying of a friend: you can force an ass into the water but not make it drink. Toute mon
> espérance consiste maintenant dans **[508] [279]** et dans **le manège que j'ai projeté de faire quand Seck[1000]endorff**,
> que j'attends de jour en jour, sera arrivé. Il **[137]** se flatte surtout par rapport au dernier, and has prepared a
> long memoir entitled **"Gedancken eines redli[c]hen Brandenburgers über den gegenwärti[g]en [Z]ustand in [158]"**, qui
> servira **d'instruction à Seck[1000]endo[r]f** and which he may even give the King of Prussia to read; too long to put
> in cipher, its marginalia are enclosed.
> [Personal matters.] He has not received the general order covering Flemming's commissions, unless it is the
> one authorising him to enter **dans le projet de [198] touchant une convention particulière avec [215]**, of which
> there is hardly any question since that prince rejected it with hauteur. **[198]** hopes to revive it **par [365]**, and
> begged him **d'envoyer quelqu'un à lu[i]** to sound him and tell him that, if he had a proposal or wished the project
> to succeed with the King, it would be the only way **de se remettre dans les bonnes grâces du [196]**. Manteuffel had
> himself begged three or four times, saying that not only was he **hors de tout commerce avec [365]** but that he was
> told [365] no longer trusted him, thinking him **trop [c]onfidant avec [198] et [200] [500]**; finally he consented,
> **pour obliger [198]**, on condition of a memorandum **de ce que je devois faire di[1110]re à [365]**. Ilgen has not yet
> written it; either way, **Kirchman ira trouver [365]** as soon as Manteuffel knows **où il est**.
> 3. Having judged, like Flemming, that **[195]** must be told **du contenu de la lettre de [135] au baron Martel**
> (decryption "al[660]a[586]l[761]ettrude[135]aubaron[757]martel"), he spoke to **[198]** in the prescribed tone; Ilgen
> said nothing could be more feasible with this court, but that he was much mistaken or **[177] aimeroit mieux voir
> périr la Silésie que d'en confier la garde au [196]**. **J'avois déjà persuadé le comte Golloukin à seconder quelques-unes
> de mes insinuations à faire à [195]**; the letter of Prince Dolgoruki has decided him entirely, and he hardly doubts
> **que nous n'en obtenions au moins les lettres en question à [131] et aux [154]**. Finally, a friend warned him
> **que [198] a insinué au [196]** that it was false **que Renne se jo[ignît] ...** (the run continues on f. 255v, not read).

Notes (inferred):
- 177 is the Emperor (upstream, from context). 195 occurs where a court is meant ("informer [195]", "insinuations à
  faire à [195]"); a period gloss in another letter of the volume reads it as Berlin (not part of this package). 137,
  215, 365, 424, 508 and 712 are unidentified; 365 is a person whom Kirchman is to visit, 215 "ce Prince" who rejected
  Ilgen's convention.
- "le comte Golloukin" is probably Count Alexander Golovkin, the Czar's envoy in Berlin (a guess from the spelling and
  the setting). He is not named in clear in this letter, but "C. Gollowkin" is written in clear on the facing page
  (file 0318L, f. 251v, the end of the preceding paper), which fits. "Seckendorff" and "Kirchman" are spelled in the
  cipher; their identification is from the spelling only.
- The German title shows that the cipher was used for German words too (z written 130 is outside the key).
- Clerk's slips: "simolle", "enuoxer". The surplus a in "paarrapport", "comamerce", "seconader", "eanquestion",
  "etaau" comes from group 11 (see "Group 11" above). "daos les bonnes grâces" (run 19) is a transcription question,
  not a slip: see "Cold check" above.

### English summary

Manteuffel reports that the Prussian court has shown so little will that he barely raises the Polish project unless
Ilgen does; the King of Prussia would have sent a corps into the Werder a month ago, before his fear of the confederates
grew. He now pins his hopes on the Czar and on a manoeuvre for Seckendorff's arrival, for whom someone has written a
memoir, "Thoughts of an honest Brandenburger on the present state of Poland". Ilgen wants to revive his project of a
separate convention through [365], and Manteuffel has agreed, reluctantly, to send Kirchman. On Flemming's third letter,
Ilgen thinks the Emperor would rather lose Silesia than entrust it to Prussia; Count Golovkin (probably) has been won to
support Manteuffel's representations.

Text and tables CC BY 4.0, code MIT, as the repository. Andrew Beling (ajbeling), with AI agents.
