# AGAD Archiwum Kameralne cipher survey

## III.239f, fols. 36–37, scans 30–31

**Disposition — independently deciphered in this sweep. Zero unsolved additions.** This is one continuous cipher passage on two successive numbered leaves. Its plaintext is German. The message discusses a brigade, a cordon and the occupation of Poland, as well as protest, a proposed Reichstag and recess, and the disposition of provinces. The language resolves throughout both leaves. Individual ciphertext readings and manuscript spellings remain uncertain.

The official archive dates the unit to 1768–1773 and describes letters and reports to Kazimierz Karaś, including reports from de Lesseur Laserovic. These two leaves carry neither a date nor a signature. De Lesseur to Karaś is a filing-based attribution. The immediately preceding open letter on scans 28–29 is in German, begins “Monseigneur,” and ends with a separate valediction and signature. It is insufficient to assign its date to the cipher. Scan 32 opens a separately headed 1769 table of de Lesseur’s letters and reports, followed by another open German letter on scan 33. Fol. 36 carries 21 lines of unglossed ciphertext. Fol. 37 carries three more in the same hand and system, followed by a terminal flourish. Scans 28–33 were inspected from originals. [Official unit](https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/17714075), [AGAD inventory](https://agad.gov.pl/inwentarze/AKamer8.xml), [fol. 36 / scan 30](https://photos.szukajwarchiwach.gov.pl/20f87b973f945a58d53aa9d008dc5b2e28d189d840a371abb97ec485442c923b_max), [fol. 37 / scan 31](https://photos.szukajwarchiwach.gov.pl/eb7473cbf674f4dca128a875d2e91666b3ec16b024e9dc68443563cab9becf95_max).

Łukasz Rzepiński's 24 November 2026 article identifies fol. 36 by exact shelfmark and reports that two leaves in the unit still await a reading. Another article associates the cipher with reports from the Dniester borderlands, points to Lesseur's 11 March 1769 request for a cipher and identifies the royal French nomenclator III.150, fols. 100–101, as a possible comparison. The latter has numbered entries in the hundreds and its divided vocabulary differs from this text. The 1783 Dziekoński/Sartorius alphabet described in the first article uses even numbers and treats odd numbers as nulls. Here 21, 23, 27, 31 and 33 yield essential letters in numerous intelligible words. [Dziekoński article](https://zrodlacyfrowe.pl/artykuly/szyfr-1783-krol-jest-zadowolony), [Lesseur article](https://zrodlacyfrowe.pl/artykuly/wrozbita-upiory-dzuma-szpiedzy-nad-dniestrem).

### Decipherment

Read each page from top left, one horizontal line at a time, proceeding to fol. 37 after the last line of fol. 36. Within a handwritten cluster, split the digits into consecutive pairs from the left. Spaces generally separate words. Copy punctuation and the open `L.` through verbatim. At line breaks, a terminal `=` marks a divided word. One clipped or irregular `[3]` at the foot of fol. 36 remains unexpanded in the transcription. It ends the likely word `general`.

The anchor guesses were `162618` = `die` and `2218221834` = `gegen`. Applying their shared assignments to `33141421312627213422` and `3426142423` led to `occupirung` and `nicht`. Independent longer recoveries across both sides gave the recovered values below. Values omitted from the table have no confirmed representative in this working transcript. `13 = ß` is tentative and confined to the unclear first line. `28 = k` is supported by `vorrücken` and the probable `Erklährung` run, whose first digit shape at the key position still merits collation.

```text
10 a   11 z   12 b   13 ß?  14 c   16 d   17 w
18 e   19 v   20 f   21 u   22 g   23 t   24 h
25 s   26 i   27 r   28 k   30 l   31 p   32 m
33 o   34 n
```

The table and transcription allow a direct reproduction with any tool that substitutes two-digit groups. For example, the following JavaScript shows the parsing rule for a single cluster.

```js
const key = {
  10:'a', 11:'z', 12:'b', 13:'ß', 14:'c', 16:'d', 17:'w',
  18:'e', 19:'v', 20:'f', 21:'u', 22:'g', 23:'t', 24:'h',
  25:'s', 26:'i', 27:'r', 28:'k', 30:'l', 31:'p', 32:'m',
  33:'o', 34:'n'
}
'33141421312627213422'.replace(/\d\d/g, pair => key[pair] ?? '?')
// occupirung
```

### Working numeric transcription

The blank line separates the physical leaves. Ambiguous digits and hand corrections are retained as read where possible. This working transcription includes visible line division. The displayed spaces occasionally represent a practical division reconstructed from the image.

```text
193334 161832181013251827302614241834, 1433
273125 26252318263418 12272622101618, 1433
32103416262723 162618 171826231827 103025
162618 122625241827262218 33141421312627213422
161825 24332716333425 19332727211428183425333030
162618 271026253334 262523, 1610 161825 L. 1618143010=
271023263334 213416 312733231825232627213422,
2218221834 162618 33141421312627213422 31332430183425
3426142423 22182010183023 213416 321014 1621271424
32182427182718 331414213126272134221834 162618
341023263334 1121 1826341832 27182614242523102218
213416 203327321830301834 2718141825 11172634221834
17263030, 321034 25102223 16102511 18263418 253330=
142418 312733231825231023263334 1121 24102723,
321034 241018232318 18272523 162618 3127101823183425=
2633341825 161827 31212625251034141834 20332716182734
253330301834. 171027213212 252618 162618 312733192634231126=
1834, 331414213126271823 3426142423 2533 253330183434=
26231827 3127332318252326271834 253330301834 1718221834
161825 20302125251825 3133162433271418 253330 161827.
221834182710[3] 1726232318 18263418 1827283010182427213422

1121 2218121834 191824253127333314241834 2410121834
213416 1825 2514241826341823 321034 172118342514241823
253330142418
```

### Literal substitution

These are mechanical results from the working digits. Interpretive repairs follow. A number of apparent variants likely reflect digit reading or errors in the original cipher copy, so the literal substitution remains useful for independent checking.

```text
von demeaßserlichen, co
rps isteine brigade, co
mandirt die weiter als
die bisherige occupirung
des hordons vorruckensoll
die raison ist, da des L. decla=
ration und protestirung,
gegen die occupirung pohlens
nicht gefaelt und mac durch
mehrere occupirungen die
nation zu einem reichstage
und formellen reces zwingen
will, man sagt dasz eine sol=
che protestation zu hart,
man haette erst die praetens=
iones der puissancen fordern
sollen. warumb sie die provintzi=
en, occupiret nicht so solenn=
iter protestiren sollen wegen
des flusses podhorce sol der.
genera[3] witte eine erklaehrung

zu geben vehsproochen haben
und es scheinet man wuenschet
solche
```

The opening appears to read “Von dem [äusserlichen?] Corps ist eine Brigade [commandirt], die weiter als die bisherige Occupirung des [Cordons] vorrücken soll.” The strongest uninterrupted middle reading is “gegen die Occupirung Pohlens nicht gefaelt und [man] durch mehrere Occupirungen die Nation zu einem Reichstage und formellen Reces zwingen will.” The following lines question whether a protest is too harsh and refer to the demands of the powers, the already occupied provinces and a protest concerning the “Flusses Podhorce.” The last three lines carry the continuous conclusion “zu geben [versprochen] haben und es scheinet man wuenschet solche.” The first bracketed repair on the final leaf has visible irregular digits yielding literal `vehsproochen`. The final `solche` is complete and followed by the flourish. These bracketed repairs are editorial and need a second digit-by-digit reading before a diplomatic edition.

### Screening nearby cases

The public OCR search returned 32 matches for `szyfr` and 12 for `zaszyfrowany`. Both results pages for the first term and the single page for the latter were read. OCR identifies leads and sometimes confuses numeric marks or shorthand with cipher.

- III.278, fols. 96–99, 14 January 1783, Dziekoński to [Sartorius]. The 2026 article prints the full continuous reading, leaving only two codewords unidentified. Excluded.
- III.151, fols. 111–113, 20 January 1784, Sartorius. The period interlinear plaintext and modern reading cover two cipher runs. Excluded.
- III.150, fols. 100–101, is a French cipher key. III.86-R0302, royal direction of 31 July 1787, orders a cipher for Lewis Littlepage's Paris mission. These are key and administrative evidence.
- III.239f-S0048 is the request for a key, S0069 warns of interception, S0922 confirms receipt, and S0897 asks for a key amid concern about the Lviv post. S0081 mentions isolated 888. The OCR names and mentions alone do not establish substantial unread cipher passages.
- III.239f-S0076, S0971 and S0991 and III.239d-S0251, S0311 and S0783 need primary visual comparison before interpreting the reported marks. III.853-S0137 was returned for a docket, “Szyfr. stary N 50”, on what otherwise appears to be a blank archive scan. All remain outside the count.

[Public AGAD OCR directory](https://zrodlacyfrowe.pl/archiwum-kameralne/), [cipher search](https://zrodlacyfrowe.pl/szukaj/?widok=zbiory&q=szyfr&collection=agad_kameralne), [encipherment search](https://zrodlacyfrowe.pl/szukaj/?widok=zbiory&q=zaszyfrowany&collection=agad_kameralne).

The lead reviewer independently inspected the six-scan context and four enlarged detail crops. They verified the numeric pair readings for `die bisherige occupirung`, `nation zu einem reichstage` and the final `solche`. The seven review JPGs, totaling 2,996,742 bytes, were deleted after review. The archive images remain linked above.
