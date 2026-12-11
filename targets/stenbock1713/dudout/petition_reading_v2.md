# Stenbock's petition to Charles XII ([1 May] 1714): reading v2 with an independent reading by Fable (3 Dec 2026)

Source: Erlund's copy of the seized draft, Riksarkivet SE/RA/760004/42, R0000422 images 305-309, pp. 698-707. No image here.
Version 2 of `petition_groups.tsv` (the C04 reading of 27 Oct 2026 is the previous commit of that file; `petition_reading_sv.md`
and `petition_translation.md` are still the C04 state).

**Class: decoded, not read.** 720 of 1,192 groups are sure (60.4%). Sure + probable: 1,087 of 1,192 (91.2%), 943 of 1,014
outside the held-out p. 705 (93.0%). Both stay under 95%, and almost all the gain over C04 (sure 59.9%, sure + probable 81.7%)
is probable, not sure. Counts: `petition_counts.py` -> `petition_counts.txt`.

## What was added, and how it is marked

We integrated the proposals of an **independent reading by Fable (Anthropic API), not checked by a person** (run of 11 Nov 2026;
Fable's key table and number re-readings are filed in `evidence/fable_lot5/`). Fable had received our C04 reading, so where it
repeats our reading it is not independent: nothing was promoted to sure. Every value or reading that rests on Fable alone is
{probable} and its row in `petition_groups.tsv` says "independent reading by Fable (Anthropic API), not checked by a person".
A proposal that contradicts a sure value or Erlund's period gloss was set aside (below). No new measurement was made.

1. **ba-wu grid in 99-182.** Groups 99-182 form a consonant x vowel grid (b c d f g h, ia ie io iu, k l m n p, qua que qui quo
   qu, r s t w). The observed cells agree with our earlier table (47 of 55 exactly; shuffled grids: max 5 in 10,000). The 24
   cells never observed (101 bi, 102 bo, 117 fo, 158 qua ...) are predicted probable values with no effect on the reading.
   Grid values that change the reading: 108 cu (particulier), 128 hu (hudflängande, hustru), 141 lo and 106 ci (Jalousien),
   148 na (hwarutinnan), 152 nu (ännu), 161 quo (in statu quo), 134 ke (tackes); 132 iu, 154 pe, 164 re correct our table.
2. **Ordered bands** 183-c.315 (syllables) and the one-part dictionary from 319: 220 an, 221 are, 237 des, 247 er, 266 ig,
   275 ligen, 280 nad (not "öfwer"), 290 samt, 297 ste, 300 tet, 311 ösk; 320 akt, 323 aldeles, 329 aldrig, 330 alier,
   336 allierade, 345 andra, 357 armée, 557 frukt, 580 gierna, 588 han (not "hafwer"), 608 hug, 715 mild, 724 mod, 805 räd,
   982 taga.
3. **Number re-readings** (Fable's list of numbers taken to be miscopied: 0/6, 4/9, 2/4, 3/8): 14 applied, 25 already read
   that way in C04 as copying slips, 2 set aside (table below). None is checked on the image yet.
4. **93 = t** throughout (also confirmed blind on the held-out p. 705 on 11 Nov): "i sinnet", "feldtet", "ett", "för stolt",
   "fäderneslandet", "kort". These words stay probable.
5. Isolated "66" = Danmark (3rd occurrence, 703.6); "99" at 700.13 = a misread letter code, [Pommern] restored (Erlund
   "Kommeren").

72 reading rows change in all (91 rows of `petition_groups.tsv` including p. 705). Two sure groups of C04 become probable:
588 "hafwer" (701.5, 704.6), because Erlund glosses "hand" twice and the dictionary order gives haft 586 < han 588 < hand 589.

## Set aside, and why

- **699.8** `59 108 47 47 75 149` "twungne": against Erlund's gloss "främingen"; the grid itself gives 108 = cu, and reading
  108 as wu needs a slip that is not a simple confusion (Fable itself calls it a conjecture). Stays unresolved.
- **703.15** `928` "slut-et" (and `39 73`, 73 read as 93): against Erlund's gloss "slagit"; 928 occurs only here, the only
  support is the sense ("i början eller slutet"); Fable calls it a conjecture. C04 kept ({slagit} ‹e·e›).
- **707.3** `180 47 281` "inner-ligen" (with `275`): reads 180 as "in", against the sure value 180 = wi (confirmed blind on
  p. 705); Erlund glosses "förmerlig". C04 kept (unresolved).
- Applied despite a difference with Erlund, because independent support exists: 702.18 "fördelaktigare" (Erlund "Lustig";
  320 = akt from the Malmström crib "föraktliga"); 706.4 "rä-t-t" (Malmström quotes "rätt i något mål"; 54 = t by a 4/9
  confusion); 588 = han (above).

## Number re-readings proposed by Fable, and what was done

| line | number read -> proposed | value | v2 reading [status] | outcome |
|---|---|---|---|---|
| 702.3 | 130 → 136 | ko | kokat [S] | already read so in C04 (copying slip noted): unchanged |
| 702.18 | 130 → 136 | ko | wilkohr [S] | already read so in C04 (copying slip noted): unchanged |
| 704.8 | 130 → 136 | ko | kort {alier(ar)} sig [P] | applied |
| 698.2 | 134 → 139 | le | fiscalen [S] | already read so in C04 (copying slip noted): unchanged |
| 702.14 | 134 → 139 | le | Capitule- [S] | already read so in C04 (copying slip noted): unchanged |
| 701.4 | 113 → 118 | fu | {ful}l- [P] | already read so in C04 (copying slip noted): unchanged |
| 701.4 | 179 → 79 | l | {ful}l- [P] | already read so in C04 (copying slip noted): unchanged |
| 699.6 | 125 → 128 | hu | {hu}d- [P] | applied |
| 699.2 | 129 → 149 | ne | -{ne}ligt [P] | applied |
| 700.5 | 140 → 146 | mo | -i-{mo}-si-tet [P] | applied |
| 703.13 | 121 → 141 | lo | gloire [P] | already read so in C04 (copying slip noted): unchanged |
| 704.14 | 144 → 124 | ha | {ha}fwa [P] | applied |
| 707.6 | 161 → 167 | ru | hust{ru} [P] | applied |
| 702.4 | 165 → 163 | ra | ra-se- [P] | already read so in C04 (copying slip noted): unchanged |
| 703.9 | 169 → 109 | da | {dato} [P] | already read so in C04 (copying slip noted): unchanged |
| 700.8 | 106 → 100 | be | betaga [S] | already read so in C04 (copying slip noted): unchanged |
| 699.8 | 108 → 182 | wu | ‹t·108·n·n·g·ne› [U] | set aside |
| 698.6 | 30 → 36 | ch | O-christliga [P] | already read so in C04 (copying slip noted): unchanged |
| 700.6 | 30 → 36 | ch | Ch- [S] | already read so in C04 (copying slip noted): unchanged |
| 706.3 | 30 → 36/37 | ch/ck | undanflykt [S] | already read so in C04 (copying slip noted): unchanged |
| 706.12 | 87 → 37 | ck | {b}rä{ck}lig [P] | applied |
| 700.13 | 93 → 43 | i | i [S] | already read so in C04 (copying slip noted): unchanged |
| 706.4 | 54 → 59 | t | -{t}t [P] | applied |
| 706.7 | 54 → 53 | s | lyckas [S] | already read so in C04 (copying slip noted): unchanged |
| 704.17 | 62 → 42 | h | {h}är [P] | applied |
| 701.7 | 47 → 49 | p | {p}rest{erat} [P] | applied |
| 701.7 | 261 → 251 | erat | {p}rest{erat} [P] | applied |
| 701.9 | 52 → 72 | d | -{d}ad [P] | applied |
| 698.3 | 40 → 46 | m | Commissa- [S] | already read so in C04 (copying slip noted): unchanged |
| 703.15 | 40 → 46 | m | Commiss- [P] | already read so in C04 (copying slip noted): unchanged |
| 703.15 | 115 → 145 | mi | Commiss- [P] | already read so in C04 (copying slip noted): unchanged |
| 703.15 | 73 → 93 | t | ‹e·e› [U] | set aside |
| 698.5 | 201 → 261 | het | trolöshet [S] | already read so in C04 (copying slip noted): unchanged |
| 703.13 | 19 → 49 | p | öpna we- [S] | already read so in C04 (copying slip noted): unchanged |
| 702.8 | 7 6 → 76 | h | händer [P] | already read so in C04 (copying slip noted): unchanged |
| 699.1 | 263 → 163 | ra | giöra [S] | already read so in C04 (copying slip noted): unchanged |
| 706.14 | 66 → 60 | u | {u}psåt- [P] | applied |
| 700.2 | 48 → 45 | l | -llit [P] | already read so in C04 (copying slip noted): unchanged |
| 702.18 | 59 → 57 | st | utstå [P] | already read so in C04 (copying slip noted): unchanged |
| 700.13 | 99 → letter code? | Pommern | [Pommern] är [MIX:R,P] | applied |
| 702.6, 703.6, 703.17 | 66 (isolated) → letter code? | Danmark | Danmark [P] | already read so in C04 (copying slip noted): unchanged |

## Text, line by line (sure / {probable} / [restored] / ‹unresolved›)

Inner braces mark the weakest part of a word; the counts use the status of the whole row. New probable readings rest on the
independent reading by Fable (Anthropic API), not checked by a person.

    698.1 : Major Silfwersparre
    698.2 : krigs fiscalen Mela-
    698.3 : -nder Commissa-
    698.4 : -r Helding
    698.5 : trolöshet erhör-
    698.6 : -de {O-christliga} förfara-n-
    698.7 : -de af ‹sk·s·r› ti-
    699.1 : -enst giöra
    699.2 : {hug-} -{ne}ligt berä{t}t
    699.3 : {äro} fåfänge folket
    699.4 : {skil}ling til u-
    699.5 : -ppehälle danske ‹x›
    699.6 : {hu}d- {-flängande} hunger fän-
    699.7 : -gsel ohörda twång
    699.8 : och tortuer ‹t·108·n·n·g·ne›
    699.9 : {taga} tienst iag sielf
    699.10 : Spion bewakad
    699.11 : samtal
    699.12 : {öfwer} min ‹wa›
    700.1 : tro och {gifwen} ey hå-
    700.2 : {-llit} iag giöra
    700.3 : frukt- {-an} {mehr} {persohn}
    700.4 : tyranniske {an-}
    700.5 : -i-{mo}-si-tet min {usla}
    700.6 : fångenskap {-et} af Ch-
    700.7 : -agrin willia mörda {wär-}
    700.8 : {-ian} mig lifwet betaga
    700.9 : swenska nation
    700.10 : obeskriflig
    700.11 : skamlösa segerwisor
    700.12 : förledet åhr och nylig
    700.13 : i Finland och [Pommern] är händt Gud st-
    700.14 : -äcke {föraktlig-} hög-
    701.0 : {mod}
    701.1 : i Holstein troup-
    701.2 : {i sinnet}
    701.3 : falskhet
    701.4 : {ful}l- -giordt
    701.5 : hwad {han} promitterat til [wår] lö-
    701.6 : [-sen] och folkets conserv-
    701.7 : {p}rest{erat} ut march
    701.8 : danske ingen wändning
    701.9 : folk warit {räd}- -{d}ad Swerige
    701.10 : {honom}
    701.11 : {compagnie} af {f(ä)derneslandet}
    702.1 : sielf {aldeles} förgäten Gud
    702.2 : min oskuld
    702.3 : Baron Görtz kokat Holsteinska in-
    702.4 : Tönningen i grund {ra-se-}
    702.5 : -{radt} konung af
    702.6 : {Danmark}
    702.7 : Tönningen ‹889›rad {bli} {under}
    702.8 : neutrale {händer} Holstein til hertog
    702.9 : Carl Friderichs
    702.10 : och Schleswig {allenast} lemnad
    702.11 : afgiörande iag
    702.12 : i Tönningen u-
    702.13 : -ndsättias iag
    702.14 : för Baron Görtz fådt Capitule-
    702.15 : -ra om fästningens hade
    702.16 : in statu
    702.17 : {quo} behållen och för -{del}-
    702.18 : -{aktigare} wilkohr {utstå}
    703.1 : ‹119› iag
    703.2 : det Holsteinska fara
    703.3 : bemödde sig Stettin
    703.4 : händerne at {spel}a
    703.5 : ifrån senaten har iag bref och befalning
    703.6 : under {hand} at sondera om {Danmark}
    703.7 : giöra fred
    703.8 : tigga fred nesli(g)- ‹i·t› {hofwet}
    703.9 : {för stolt} til {dato}
    703.10 : {aldrig} ifrån derav {alier(ade)} träda {förlåtan-}
    703.11 : -{des} derav tal -rika {armée}
    703.12 : iag prostituera
    703.13 : {gloire} mun ey öpna we-
    703.14 : -lat iag {börian} eller
    703.15 : {slagit} ‹e·e› {Commiss-} haft
    703.16 : ‹we·f·wa·n› Stettin {hand}
    703.17 : ‹la·ku› och konung af {Danmark}
    704.1 : mit nögd {allierade}
    704.2 : mig
    704.3 : Frans{ösk}a minister mig ‹mig›
    704.4 : all upriktig wänskap temoigneras
    704.5 : mig {et} marquis de Torc-
    704.6 : -ys bref {hwar-} -uti- {-nnan} {han} {för-}
    704.7 : {-wisar} at konung af Frankrike
    704.8 : kort {alier(ar)} sig
    704.9 : ‹584·220·932› ‹r·ä·h›
    704.10 : iag om parti- -i-cu-li-{ere} {fred}
    704.11 : tiger stilla
    704.12 : Frankrike {in-} [tohl aldrig]
    704.13 : ey at Swerige under kufwas
    704.14 : {fiender} {i sinnet} {ha}fwa Gud
    704.15 : Engelske Hollandske
    704.16 : och {andra} wähl sin {-nade}
    704.17 : {h}är för spör‹ko›r är {den} E-
    704.18 : -ngelske och danske ‹ä·a› swän-
    705.1 : -ske sin {danske} på Swerige {är}
    705.2 : [far] ‹158› hafwes och {gi-}
    705.3 : {-or} {så} ‹231› ‹t·h·r·r·83› {hofwet}
    705.4 : wid {handen} skadelig man at
    705.5 : ‹r·76·ä› {men} danske {blod} {i} {sina} {åd-}
    705.6 : {-ror} {än} {engelskt} iag
    705.7 : at de danske {dessein} at gå p‹22›
    705.8 : derav ‹258›{hafwandes} ‹y›
    705.9 : ‹f› {til} Wismar och {Stettin} {så} {fra(mt)}
    705.10 : ‹t de› ‹e·f› {bli} ‹t·vu·n› ‹21·ne› at {gå de}
    705.11 : [de]{fensift} Holstein at {betäckia}
    705.12 : ‹c·s·222› {penningar} {ey} {undsätt}[ias]
    705.13 : ‹r› {så} {de} {på} ‹337› [lida] nöd
    705.14 : [und]sätt[ie]s
    705.15 : {förtrolig} {Gud} och berättat danske
    705.16 : nya Chicaner wid wår
    705.17 : ut- -lösning iag at {mi-}
    705.18 : -{tt} fångenskap {bli}
    706.1 : långwarigt
    706.2 : mig ey undsättia iag at min
    706.3 : undanflykt torde Eders {rä-}
    706.4 : -{t}t något måhl skada iag {gierna}
    706.5 : iag ser mit i fån-
    706.6 : -genskap min wälfär-
    706.7 : -ds och lyckas
    706.8 : min lik- -kista
    706.9 : mig {mild}- -e-{ligen} tä-
    706.10 : -{c}kes Eders nådiga befalning
    706.11 : ‹a·r› med drif{wit} iag
    706.12 : skröplig {b}rä{ck}lig {man}
    706.13 : mig undandragit
    706.14 : {u}psåt- -t ‹h› lå{ta} {rinna}
    706.15 : min sista blods droppa tienst
    706.16 : mig i elendet kastat
    706.17 : mig {ett} dödelig ‹i·s·sk·o›
    706.18 : ‹t·i·ä·en› {feldtet} ‹960›sa
    706.19 : -t {samt} Ia- {-lo-u-ci-e-n} {haf-}
    707.1 : {(haf)de lycka} defensift agera-n-
    707.2 : -de {inrådt} al{er}hö-
    707.3 : -g{ste} Gud {ännu} och ‹wi·n·ner› ‹275› klag-
    707.4 : mina fiende-
    707.5 : -r få sin {hugnad} {öfwer}
    707.6 : ‹183› mig fattige hust{ru} och
    707.7 : ‹384›soälenes bed-
    707.8 : -röfwelse

## Still open

- A blind check on the image of the re-read numbers above (the decisive test of the grid; 70/76 and 80/86).
- 86 unresolved groups (27 on p. 705): 889, 960, 584, 932, 183, 119, 703.16, 704.9, 707.7 ...
- The Danish copy (Rigsarkivet, "Handlingar rörande Fredrik IV:s historia") and Malmström's full quotations for 701.5-6, 702.7,
  704.9, 706.17-19.
