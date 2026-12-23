# Four more images of R0003391 (134, 142, 152, 157), key v4 unchanged

23 Dec 2026. Images taken by hand by Brice Dudout on the Riksarkivet site; hashes in `captures.sha256`, no image here.
Key: Viktor Kvant's `key_sperling1679_v4.tsv`. Transcription, measure, reading and translation: Claude agents (Opus 5.6), for Brice Dudout.
No person has checked the figures or the reading.

**Added later the same day (`second_batch/`):** the glossed copies of 134 (135R-136R) and 157L (158L) and the end of 142R (143L). 134 and 157L are not first readings. The gloss agrees with 98.0% of the sure words of 134 and confirms seven proposed values. The counts below are left as measured.

## What each leaf is

| leaf | letter | gloss known elsewhere? |
|---|---|---|
| 134L-R | end of the letter of 17 Jan 1679 | very probably the text of the glossed 00136L-R: strings that `glossed_attestations_v4.tsv` lists for those leaves stand here (*Malmö*, *defension*, *reqvireras*, *miöhl*, *post*, *icke alenast med Gudz hielp*), in the order of the line numbers given there. Confirmed in `second_batch/`. |
| 142L | end of the letter of 27 Jan 1679, two short passages | **glossed on the leaf**; not in the v4 list of glossed leaves |
| 142R | first page of a doublet of the letter of 27 Jan 1679; goes on on 143L (`second_batch/`) | none found; 141R not seen |
| 152L | end of the letter of 31 Jan 1679 | yes: its first 63 groups are, group for group, the end of the filed transcription of the glossed 00150R. Not counted as a reading. |
| 152R | first page of a doublet, 3 Feb 1679; goes on on 00153L, the held-out passage of PR #3011 | none found |
| 157L | end of the letter of 12 Feb 1679, with a postscript | **yes, on 00158L** (`second_batch/`); 00157R is the first page of a doublet of this letter, **glossed**, and not in the v4 list |

## Test

Protocol and key hashed before transcription (`FREEZE1.sha256`), transcription before decoding (`FREEZE2.sha256`); local freeze, not stamped outside.
Two readers, the second without the key: 1191 groups, no firm difference; one figure settled on the image (152L line 2, 109).
Bar as in PR #3011: score >= 0.35 and >= best control + 0.20.

| passages | groups | score | best of 200 controls | z |
|---|---|---|---|---|
| as frozen: all | 1191 | 0.5212 | 0.1565 | 19.95 |
| **without the repeated 134 and 152L** | 427 | **0.5108** | 0.1877 | 15.88 |
| the same, with the word list of PR #3011 | 427 | 0.4030 | 0.1775 | 11.99 |

Passed. The protocol leaves repeated letters out, but the repeats were only recognised after the run: the second line was computed then, with the same code and seed.
The word list is that of PR #3011 plus 138 period spellings from the six published readings (`lexicon_added.txt`).

## Words (key v4 unchanged)

| leaf | cipher words | sure | probable | unresolved | with the values of `key_proposals.tsv` |
|---|---|---|---|---|---|
| 134 | 221 | 207 = 93.7% | 5 | 9 | 216 = 97.7% |
| 142R | 30 | 29 = 96.7% | 0 | 1 | 30 |
| 152R | 20 | 19 = 95.0% | 0 | 1 | 20 |
| 157L | 97 | 90 = 92.8% | 1 | 6 | 92 = 94.8% |

The last column is for information: those values were found on these same leaves, or corrected after the measure.
142R and 152R are first pages only, so their figures are not figures for a letter. A word cut by the end of a page is not counted.
`reading_*.tsv` has one word per row with its groups, the key's output and its status. Spelling differences only (`snaart`, `liif`) are noted and counted as sure.

## Reading and translation (cipher only; `/` = clear text between; [ ] = not given by key v4)

**134, 17 January 1679.** när min ut sände ifrå Lübeck sigh infinner / och tro de meste at dhet vil giela Malmö / [låter] iag efter mäieligheten medh al [flit] sättia alt i sådant skick / med gudz kraftige bistånd [tilbörligen] kunne taga emot dhem och giöra en kraftig motvärn / af alt dhet som K.M:t alernådigst befaler låta [utur acht] utan alt behörigen [observeras], hvad som til säkerheten och defensionen reqvireras, fouragen minskas efter handen / materien til at brinna dher medh aftager; iag låter nu under pretext af at giöra någon provision för K.M:t arme utdela 1000 tunnor sädh åt borgarne / ginast skole förvandla til tort brödh. På [slottet] har iag reda til en 3000 lispund af det [slaget] til redz, förutan inemot [300] tunnor miöl som der och äre / om något förefaler, skal brödet intet tryta / annan provision vil iagh efter mäieligheten förvara på [slottet] / intet kunna hindra eler divertera folket ifrå defensionen. Styckerne äre så disponerade at fienden skal [få] nogh at giöra innan han [får] post när under fästningen. Amunitionen har iag så fördelt / icke alenast medh gudz hielp kan vara väl förvarat, utan och altidh vidh handen. In summa, här skal intet fela på almenniskeligh försorg / vilia vi förvänta af gudz hand och intet tänkia på annat [än] huru vi troligen kunne tiena K.M:t så länge vi [lefva] / besegla samma troheet med vårt lif och blodh.

*When my man sent out from Lübeck comes back / and most believe that it concerns Malmö / I am having everything put in such order, as far as possible and with all [diligence] / with God's strong help [duly] be able to meet them and make a strong defence / [neglect] nothing of all that Your Majesty most graciously commands, but duly [observe] everything that security and defence require. The forage is running down / the fuel is running out with it. On the pretext of making some provision for Your Majesty's army I am now having 1000 barrels of grain given out to the burghers / shall at once turn it into dry bread. At the [castle] I have about 3000 lispund of that [kind] ready, besides nearly [300] barrels of flour that are also there / if anything happens, bread shall not run short / other provisions I will keep at the [castle] as far as possible / not be able to hinder or divert the men from the defence. The guns are so placed that the enemy will [have] enough to do before he [gets] a post close under the fortress. I have so divided the ammunition / not only, with God's help, be well kept, but also always at hand. In short, nothing shall be lacking here in human care / we will await from God's hand, and think of nothing but how we may faithfully serve Your Majesty as long as we [live] / seal the same loyalty with our life and blood.*

**142R.** magazinet på [bästa] sättet blifver menagerat, och dher näst fouragen sat i sådan säkerhet at derigenom medh gudz hielp ingen fara skal vara at förmoda / innan 6 vekor skule danske trouperne stå-

*the magazine is managed in the [best] way, and next the forage put in such safety that, with God's help, no danger is to be expected from it / within 6 weeks the Danish troops should stand ...*

**152R, 3 February 1679.** dhese preparatorier giela hit eller och något intenderas emot K.M:t gifver tiden / de tuenne ragementer skole stå i [Lund], siukdomen tag-

*whether these preparations concern this place, or whether something is intended against Your Majesty, time will tell / the two regiments are said to be at [Lund]; the sickness ...*

**157L, 12 February 1679.** utaf dhen danske trompetaren detta kunnat utleta, at fiendens [fulkombligh] dessein är at tentera här på Malmö, så snart vatnet blir reent, och då skal fotfolket medh amunition och artilleriet under faveur af [flottan] debarqveras vidh Limhampn ½ mil härfrå / [367] gå landvägen frå [347] och Landskrona; och om K.M:t kommer os til secours, kunne de således dheste snarare salvera [368] och artilleriet på skepen och [367] taga retraiten åt Landskrona / ruinera staden medh eld / ala brennande materier skole fela dem, ty husen blifva tomma nogh. *P.S.* fiendens dessein är at komma alenast medh 4 à 5000 man til denne [entreprisen].

*got this out of the Danish trumpeter: the enemy's [full] design is to make an attempt here on Malmö as soon as the water is clear [of ice]; then the infantry, with ammunition and the artillery, is to be landed near Limhamn, half a mile from here, under cover of [the fleet] / [367] to go by land from [347] and Landskrona; and if Your Majesty comes to our relief, they could the sooner save [368] and the artillery on the ships, and [367] take the retreat to Landskrona / ruin the town with fire / they will lack all burning matter, for the houses will be empty enough. P.S. the enemy's design is to come with only 4 to 5000 men for this [enterprise].*

## Open

- The three corrections (291, 132, 215) rest on glosses already filed. They are not applied to the key. With 291 = *sl*, *slike* in 5873 is no longer a slip.
- 347, 367 and 368 had no value here; `second_batch/` gives them from the gloss of 158L.
- Slips or doubtful words: 310 for 210 (*låter*), 138 for 130 (*lefva*), an extra 35 before *utur* (it belongs to the word before, *låtas*), no *e* in *entreprisen*, *ån* for *än*, and 300 read as a number.
- Prior art, 23 Dec 2026: the public record list of DECODE and the 298 article pages of Cryptiana have no Sperling letter. DECODE lists unattributed 17th-century Swedish keys (*Chifferklaver låda II*) whose images we did not open.
- Not checked: the clear text was not transcribed.
