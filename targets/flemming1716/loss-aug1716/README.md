# Three Loss letters of August 1716 read with key v1 unchanged

Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, 10026 Geheimes Kabinett, Loc. 00695/03 and 00695/04. Chancery
copies, made for Flemming, of letters of von Loss, Saxon envoy at Copenhagen ("Mr. le B[aron] de Loss" in the headings
of these copies), written in clear
French with runs of figures in the cipher of this target (`../key/key_v1.tsv`: Dr. Feldman's 1925 slip plus the second
alphabet completed in this target).

| Letter | Source | Groups | Readers agreed | Unread | Strict cover | 1,000 shuffled keys, max |
|---|---|---|---|---|---|---|
| Loss to Flemming, Copenhagen, 11 Aug 1716 | Loc. 00695/03 ff. 247r-v, files [0311](https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/0311.jpg) R and [0312](https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/0312.jpg) L | 445 (444 in the settled file) | 422 | 3 | **0.941** (400/425) | 0.660 |
| Loss, Copenhagen, 18 Aug 1716, cipher page | Loc. 00695/03 f. 314v, file [0399](https://www.archiv.sachsen.de/digitalisate/9a79de97-e419-496c-94a0-bb5acb6b61f3/fullsize/0399.jpg) L (heading on 0398 R) | 250 (249 in the settled file) | 237 | 6 | **0.923** (179/194) | 0.676 |
| [Loss] to Flemming, 25 Aug 1716 (second letter of that date; writer inferred) | Loc. 00695/04 ff. 60v-61r, file [0078](https://www.archiv.sachsen.de/digitalisate/3901282c-346e-4da2-a061-077483dbfe1f/fullsize/0078.jpg) (heading on 0077 R) | 119 | 109 | 1 | **0.974** (110/113) | 0.709 |

**How it was done.** The protocol and pass mark were written and hashed before any of these letters was decoded
(9 Dec 2026; the order rests on local file times only; a FreeTSA request failed with a server error, so there is no
timestamp): key v1 unchanged, the frozen round-1 scripts, strict word cover of at least 0.85 and above every one of
1,000 shuffled keys (seed 1716). One reader (an AI agent of ours, Claude Opus 5.5) transcribed each letter; a second AI
reader of ours, which never saw the key, any decode or the first transcription, transcribed it again
(`transcription/raw/`). Disagreements were settled on enlarged crops of the image before decoding; groups that could
not be settled stay `{a|b}` and are unread. All three letters pass. Before the protocol was written, the first reader
had decoded about twenty groups of the 11 August letter while planning crops; nothing else was decoded first. These are
applications of a known key, not held-out tests of a break.

Group counts are those of the reader comparison; the settled files hold one token fewer in the 11 August letter
(`{2728|27 28}` is one unsettled token) and in the 18 August letter (a struck-through group is left out).

**Independent check.** Two further transcriptions of every group were made later the same day by two other AI agents
of ours (Claude Opus 5.5), neither of which saw the key, any decode or the transcriptions above. Of the groups read
in the settled files they agree with 437 and 441 of 441 (11 August), 241 and 241 of 243 (18 August) and 113 and 112
of 118 (25 August); scored with the same frozen scripts, each of these transcriptions also passes (0.93 to 0.95,
every null maximum below 0.71). The settled files are unchanged.

`python3 -I verify.py [path/to/fr_words.json]` (from this folder) checks the settled files' hashes, rebuilds every
decryption with the frozen round-1 scripts and reruns the three scores: all as recorded (run twice, 9 Dec 2026).

No image, crop or derivative is included. Credit: Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden.

**Who read them before us.** No contemporary decipherment is on these pages, and no earlier reading of these letters
was found (the target's prior-art searches). Dr. Feldman (Kraków, 1925) recovered the main alphabet. The 25 August
letter was located and dated in this project's earlier survey of the volume.

**What rests on one reader.** The clear French around the cipher was read once, by the first reader, and is
approximate; the cipher groups were read twice. Values outside the key (96, 101, 103, 128, 129, 130 and name codes
283, 284, 287, 449) are inferred from context in the notes, not used in the scores.

**Unread groups** (left as `{a|b}` in the settled files): 11 August, run 4 group 14 (ink blot), run 5 group 22
{12|13}, run 7 group 145 {2728|27 28}; 18 August, run 1 groups 1 and 10, run 5 group 1, run 7 group 14, run 12 groups
13 and 53 (most under the pen stroke described below); 25 August, run 4 group 12 {67|63}.

## 11 August 1716: Loss to Flemming, Copenhagen (Loc. 00695/03, ff. 247r-v; Dresden files 0311R-0312L)

### Text

Clear passages are given as read once on the image by our first reader (an AI agent) (normalised lightly; a single reading, not
double-checked: treat the clear wording as approximate); cipher passages are the
decryption split into words and lightly normalised (the unedited text is in `decryption/`). Square brackets: anything the key does not give (codes, holes,
unsettled groups, letters supplied). Name codes: 279 = the Czar (identified upstream from the May 1716 parallels);
287 unidentified (a guess from context: Prince Dolgorukii, the Czar's ambassador in Poland, who is named in clear in the
first paragraph; no key or gloss gives it).

> [Clear] J'ai reçu avec beaucoup de respect les ordres de V.E. du 24 de juillet. L'ambassadeur Dolgoruki a mandé au
> Czar que le Sr. Spinola était parti pour se rendre auprès de S.M. Czar. et s'en est remis au rapport que celui-ci
> ferait de bouche à S.M. de quelle manière l'affaire de Cavanac a été terminée. Jusques ici je n'ai point témoigné
> être informé de la sentence qu'on a prononcée dans cette affaire; mais je ne manquerai pas de préparer les esprits à
> cet égard, en attendant l'arrivée de Spinola, car
> **[cipher 1]** je crains ba[u]coup que la sentence susdite, toute juste qu'elle est, ne soit pas
> [clear] assez vigoureuse
> **[cipher 2]** dans les yeu[x] du [279 Czar].
> [Clear] Il dépendra beaucoup **[cipher 3]** [1000, null] [a] du rapport de Spinola.
> [Clear] Je suis déjà informé sous main qu'il y a des gens
> **[cipher 4]** asse[z] mali[c]ieu[s]es, quoique
> [clear] point encore informées de la teneur de la sentence,
> **[cipher 5]** [qui] insinuent au [279 Czar] que Spinol[a] s'est laissé corrompre,
> [clear] et j'ai peur que celui-ci
> **[cipher 6]** s'[o]apercevant de ces insinuations ne fasse un fau[x] et désavantageux rapport pour se laver de ce
> soupçon du [279 Czar], et que
> **[cipher 7]** [279 Czar], prévenu comme il est dans cette affaire contre Cavenac [decrypted "cauenac"; the clear text has Cavanac], ne voulant pas avoir le démenti
> et ne c[o]nsul[t]ant que son caprice, ne donne de nouveaux ordres au [287] pour confirmer le p.s. [de] son
> instruction, quoique je sache qu'il envisage
> [clear] d'ailleurs la continuation des troubles en Pologne comme fort préjudiciable à ses propres intérêts. Je
> supplie V.E. d'être persuadée que je serai alerte à ce sujet, et que je ne manquerai pas d'observer les intérêts de
> S.M. à cet égard avec tout le zèle et toute la diligence possibles. Les Anglais ne veulent absolument pas consentir,
> dit-on, que les fortifications de Wismar soient rasées, avant que les Russiens soient sortis du pays de Mecklenburg.
> J'ai l'honneur d'être [...]

Notes on the cipher text (inferred, not image-checked beyond the settlement):
- 128 stands for x in "yeux" and 96 for x in "faux"; 130 for z in "assez"; 97-100 give y ("yeux" begins with 97-100's
  letter). None of these is in key v1; they are holes in the score.
- Clerk's slips kept as decoded: "s'oapercevant" (an extra 120 = o), "cnsuloant" for "consultant" (letters out of order).
- The unsettled group {2728 | 27 28} before "son instruction": read as two groups it gives "de" ("le p.s. de son
  instruction"); left unread in the score.
- The unsettled {12|13} in "Spinola" gives a either way; it is still counted as a hole.

### English summary

Loss reports that the Russian ambassador Dolgorukii has told the Czar that Spinola is on his way to give the Czar an
oral account of how the Cavanac affair was settled. Loss fears that the sentence passed, just as it is, will not be
severe enough in the Czar's eyes, and that much will depend on Spinola's report: some ill-disposed people, not yet
informed of the sentence, are insinuating to the Czar that Spinola let himself be bribed, so Spinola may give a false and
unfavourable report to clear himself; and the Czar, prejudiced against Cavanac and unwilling to be contradicted, may
send new orders to [287] confirming his instructions. Loss knows, however, that the Czar regards the continuation of the
troubles in Poland as harmful to his own interests. He adds that the English will not agree to the razing of the Wismar
fortifications until the Russians have left Mecklenburg.

## 18 August 1716: Loss, Copenhagen, cipher page (Loc. 00695/03, f. 314v; Dresden file 0399L)

The heading "Copie de la lettre de Mr. le Baron de Loss datée à Coppenhague le 18 d'Août 1716" is on f. 314r (file
0398R); the cipher page is its verso. A long pen stroke of unknown purpose (perhaps a cancellation) runs from the
caret before "outre" to the foot of the page and hides figures of several groups; those groups stay unread.

### Text (cipher passages in bold, decryption split into words and lightly normalised, unedited text in `decryption/`; [ ] = not given by the key)

> [Clear, 0399L, single reading by our first reader (an AI agent)] Je conviens que les insinuations faites à la cour [danoise?]
> touchant les prétendues conférences du ministre prussien en Hollande avec le B. de Görtz sont aussi peu fondées que
> plusieurs autres qu'on a faites ci-devant à la même cour sur notre compte; cependant je dois dire à V.E. que, outre le
> **[?] soubço[n]** que la cour susdite a **conçu** à cet égard, **à part** dont je crois qu'il sera fort facile de la
> **désa[a]buser**, je remarque un grand **[m]écontentement à** chez les ministres du Czar **co[1000, null]ntre [196 le
> Roi de Prusse]** et [284] m'a témoigné, il n'y a pas longtemps, en confidence, que **la conduite [d]u [196] à le[a]
> égard** du Czar faisait assez juger qu'il y avait **peu d[a]e fond à faire sur l'amitié de [196]**.
> Je crois aussi que sans ce **mécontentement [279 le Czar]** aurait été peut-être plus aisément à persuader de donner
> les mains à la proposition que [449] lui a faite en dernier lieu. Toutefois j'espère que cette insinuation que [449] a
> faite à cet égard à **[u] C[z]ar** ne fera rien de t[o]rt **au[x] intérêts du [131 le Roi, Augustus]**, et je me flatte
> que le Czar s'en pressera d'autant plus de nous aider à mettre les confédérés à la raison, **de crainte [q]ue d'autres
> ne s'en mêlent et pour qu'en [o]us lu[101] a[x]ions à lu[129] seul l'obligation de** l'apaisement de ces troubles.

Name codes: 196 = le Roi de Prusse (Feldman's slip); 279 = the Czar and 131 = King Augustus (identified upstream,
from the May 1716 parallels and context); 284 and 449 stand in clear French and are unidentified (284 is listed upstream
as a minister with an abbreviated referent). The four-digit 1000 inside "contre" is a null, as elsewhere in this key.

Inferred from the decryption, not used in the score:
- 103 = z (in "Czar"), 96 = x ("aux"), as in other letters; the unsettled {56|6} gives m in "mécontentement" if 56,
  {110|100} gives d in "du" if 110, {77|73} gives q in "que" if 73, {67|62} gives o if 67.
- Clerk's slips: "désaabuser", "peu dae fond", "à leagard".
- The last clause ("pour qu'en nous lu[101] a[x]ions à lu[129] seul l'obligation") is not fully understood: probably
  "pour que nous lui laissions à lui seul l'obligation de l'apaisement", with 101 and 129 outside the key.

### English summary

Loss agrees that the insinuations made at court about supposed conferences between a Prussian minister in Holland and
Baron Görtz are as groundless as earlier ones, and thinks it easy to undo the suspicion they caused. But he notes great
discontent among the Czar's ministers against the King of Prussia: one of them [284] told him in confidence that the
King's conduct towards the Czar showed how little his friendship could be relied on. Without this discontent the Czar
might have been more easily persuaded to accept the proposal [449] made to him; Loss hopes the insinuation will not
harm King Augustus's interests, and that the Czar will hurry all the more to help bring the confederates to reason,
for fear that others would interfere and so that the credit for pacifying Poland would be his alone.

## 25 August 1716: [Loss] to Flemming, second letter of that date (Loc. 00695/04, ff. 60v-61r; Dresden file 0078)

The heading on f. 60r (file 0077R) reads "Copie de la lettre à S.E. Mgr. le C. de Flemming en datte du 25 d'août
1716", with the docket "à la lettre de Mant. du 5 7bre 1716". The writer is not named on these pages; Loss is inferred
from the content (a minister at the Czar's court in Copenhagen who reports Shafirov's confidences and writes to
Manteuffel by the same post).

### Text (cipher in bold, decryption split into words and lightly normalised, unedited text in `decryption/`; [ ] = not given by the key)

Clear passages are summarised from a single reading by our first reader (an AI agent) and are approximate.

> [Clear, f. 60r] Loss has received Flemming's orders of 5 and 18 August; he will do all he can to restore good
> understanding between the courts of the Czar and of Prussia, the more easily since Baron Kniphausen comes to
> insinuate at the court that ...; the court [of the Czar] is now convinced of the uprightness of our intentions and
> that it is the Swedes who make the confederates act; yet they are ashamed to admit that Matveev and Dashkov have
> stirred up the confederates against the King, although Shafirov has admitted to me in confidence that it might well
> be that during his absence
> **[283] qui étoit une bête eu[96] donné des ordres à** Dascow de flatter les confédérés, et que celui-ci, par [fort affect...? word
> uncertain] au Roi, eût ajouté quelque chose du sien aux ordres. Quand j'ai fait des représentations à cet égard sur
> le tort que leurs insinuations ..., on me répond en haussant les épaules. Cependant j'espère que Dascow ne sera plus
> en Pologne, Schafirof m'ayant assuré par diverses fois que le Czar lui avait envoyé des ordres réitérés de s'en
> retourner à Moscou. Le ministre du Czar approuve que l'ambassadeur Dolgoruky ait envoyé ordre au général Renne
> d'entrer en Pologne pour mener par là les confédérés à la paix. Il me semble
> **pourtant que [287] a ceaucoup [d]isque** [read 76 = r instead of the settled 26: "a beaucoup risqué"]
> **par rapport à s[o]n [101] même** en faisant cette démarche avant la rupture entre l'Empereur et la Porte, quand
> je me rappelle **les dispos[i]tio[n]s où étoient les esqrits à la cour du [279 Czar] à cet éga[r]d** avant ladite
> rupture. Pour à cette heure les Russiens paraissent tout disposés de nous assister de leurs troupes contre les
> confédérés, quoiqu'ils espèrent que la déroute des Turcs rendra les premiers plus traitables ...

Notes (inferred, not in the score):
- 279 = the Czar (identified upstream); 283, 287 and 101 are outside the key. In context 283 is someone absent at the
  time who gave orders to Dashkov (the Russian resident in Warsaw), and 287 someone who sent the general into Poland:
  the clear text names the ambassador Dolgorukii for that act, so 287 = Dolgorukii is a guess from context (no key or gloss gives it; his name is written in clear on the same
  pages). The same 287
  receives the Czar's orders in Loss's letter of 11 Aug (the 11 August reading above).
- 96 here stands where t ("eût") or x ("eux") is wanted.
- Clerk's slips: "ceaucoup" (19 for b, one place off), "esqrits" (72 q for p, one place off), "actegadd".
- **A doubtful group:** run 2 group 22 was settled on the image as 26 (d, the blind reader's reading) before
  decoding; the decryption makes sense with the first reader's 76 (r: "a beaucoup risqué"). The two later readers
  split again (one 26, one 76): this hand's r-shaped 2 at the start of a group and its 7 are close here, and the image
  does not decide. The settled file and the score keep 26.
- The unread {67|63} gives n in "dispositions" if 63.

### English summary

Loss reports that the Russian court now accepts that King Augustus means well and that the Swedes are behind the
Polish confederates, though the Russians will not admit that their own agents Matveev and Dashkov stirred the
confederates up; Shafirov conceded privately that, during someone's absence, [283] (called "une bête") may have
ordered Dashkov to flatter the confederates. Dashkov is to be recalled to Moscow; the Russian minister approves
Dolgorukii's order to General Renne to enter Poland to force the confederates to make peace. Loss thinks [287] took a
great risk in doing this before the break between the Emperor and the Turks, given the mood at the Czar's court then;
now the Russians seem ready to help with troops against the confederates.

Text and tables CC BY 4.0, code MIT, as the repository. Andrew Beling (ajbeling), with AI agents.
