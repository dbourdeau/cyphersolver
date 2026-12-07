**The surviving key recovers most of the letter, including the requests for 136,000 imperials, 3,000 infantry, and inclusion in a general peace. Several words remain conjectural.** The clearest example is the peace clause. Its first occurrence reads `1722^ali 1234^ce`, securely *universali pace*. At the second occurrence the manuscript clearly has `1722^alem 1994`. The entry for `1994` is *November*. The earlier phrase establishes what peace Rákóczi means, but it cannot establish the exact missing wording. [Full-resolution Riksarkivet manuscript](https://lbiiif.riksarkivet.se/v3/arkis!R0003533_00008/full/max/0/default.jpg) · [Codebook p. 14](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p14_read.jpg)

I transcribed **24 physical lines containing cipher**, counting mixed lines and the line ending in a solitary `62`. That `62` supplies the *i* of *iam* on the next line. I ran the Python decoder below and checked all **51 distinct three- or four-digit values**, including `3000`, against the codebook. I used the adjacent manuscript page for the date and subscription. The request to save local copies failed at the approval step, so the complete runnable decoder and its transcription are included here. [Closing page](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/f09_left.jpg)

## Latin reading

Square brackets mark editorial restorations. Daggers enclose passages whose wording I could not recover. I expand ordinary abbreviations, supply punctuation and word division, and normalize *u/v* and *i/j*.

*Serenissima Regia Maiestas.*

Non dubitamus Serenissimam Regiam Maiestatem Vestram litteras nostras, 16 die proxime praeteriti mensis Ianuarii ad eandem datas, hactenus accepisse. In quibus perscripseramus nos circa finem eiusdem Ianuarii, vel vero sub initium Februarii, certo certius cum iusto [exercitu?] contra imperatorem Romanorum [processuros?], et in Ungaria superiore bellum contra eundem gesturos. Id quod, Deo benedicente, auspicati sumus, ac in arcem nostram Saros Patak sani et incolumes appulimus, universa provincia ultra Tibiscana sine guttula sanguinis effusione (excepto unico fortalitio) in potestatem nostram redacta.

Iam ulterius etiam pergemus. Sed quoniam illustrem dominum generalem in [longioribus?] regnis bellum gerere, Caesarem vero non parvam militum manum adversus nos legere intelligamus, quapropter Serenissimam Regiam Maiestatem Vestram demisse requisitam esse volumus ut nos bellum gerentes sibi commendatissimos habeat, ac ea omnia quae [mediatione?] eiusdem tractata, conclusa, compromissa sunt, ad belli iam †1154^ri† continuationem spectantia, [debito tempore] implere [velit et ita] benigne de nobis providere, ne coepto in negotio et praesertim mittendis 136000 imperialibus ac 3000 peditibus defectum aliquem †en absennia wsd† experiamur.

Intelligentes porro [ordinarios?] confoederatos de tractanda et concludenda universali pace consultare, superinde etiam Serenissimam Regiam Maiestatem Vestram diligenter requirimus, velit benigne perpendere nos etiam iuxta litteras plenipotentiarias domino generali datas confoederatos Maiestatis Vestrae factos, et ita eandem universalem [pacem …] et concludere, ut liberum religionis exercitium restituatur nosque illinc excludi minime [habeamur].

In reliquo Serenissimae Regiae Maiestati Vestrae demissa studia nostra deferimus, eidemque felicissimos vitae dies comprecamur.

Datum in arce nostra Sarospatak, die 22 Februarii, anno Domini 1644.  
Serenissimae Regiae Maiestatis Vestrae obsequentissimus,  
*G. Rakoci.*

## English translation

*Most Serene Royal Majesty,*

We have no doubt that Your Most Serene Royal Majesty has by now received our letter of 16 January. In it we wrote that, toward the end of January or at the beginning of February, we would certainly [advance with a full army?] against the Roman Emperor and wage war against him in Upper Hungary. With God’s blessing we have made a start. We reached our fortress of Sárospatak safe and sound. The whole province beyond the Tisza, except for a single stronghold, came under our control without a drop of blood being shed.

We shall now advance farther. We understand, however, that the illustrious Lord General is waging war in [more distant?] kingdoms, while the Emperor is raising a considerable force against us. We therefore humbly ask Your Most Serene Royal Majesty to take us especially under your protection as we wage this war. We ask you to fulfil in due time everything negotiated, concluded and pledged through [your mediation?] for the continuation of the war already [unclear], and to make gracious provision for us. May we experience no shortfall [several signs unclear] in the undertaking already begun, especially in the dispatch of **136,000 imperials and 3,000 foot soldiers**.

We understand, moreover, that the [regular?] allies are deliberating about negotiating and concluding a general peace. We therefore earnestly ask Your Most Serene Royal Majesty to consider that, under the full powers given to the Lord General, we too have become Your Majesty’s allies and may thus also conclude that same general [peace …]. May the free exercise of religion be restored, and may we in no way be excluded from it.

For the rest, we offer Your Most Serene Royal Majesty our humble devotion and pray that you may enjoy the happiest days of life.

Given at our fortress of Sárospatak on 22 February in the year of our Lord 1644.  
Your Most Serene Royal Majesty’s most obedient servant,  
*G. Rákóczi.*

## Doubtful signs and readings

| Lines | Manuscript and codebook evidence | Editorial judgment |
|---|---|---|
| C01–02 | `943^to` gives *iusto*. The next group is `694^u`, and 694 is *felicitas*. The book gives *exercitus* at 646 and again at 1911. After *imperatorem Romanorum* the manuscript has `199^ros`, possibly `^res`. Entry 199 is *anxietas*. | *Cum iusto exercitu* makes good military Latin. A future participle expressing movement would parallel the secure *gesturos*. The particular verb *processuros* has low confidence. [Key p. 2](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p02_read.jpg) · [Key p. 5](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p05_read.jpg) |
| C07–09 | `987^oribus` uses *longitudo*. The adjacent entry 986 is *longus*. `1249^em` uses *parvus* with *manum*. `156^sus` uses *Adversarij*. The ending over `252` resembles *ntis* or *ntes*. | *Longioribus* is possible. *Non parvam militum manum adversus nos legere* gives a coherent report that the Emperor is levying troops. *Bellum gerentes* agrees with *nos*. [Key p. 6](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p06_read.jpg) |
| C10–12 | `1037^e` is *medicamentum*. `1154^ri` is *nutare*. The words after the latter give *continuationem spectantia*. `439^ito` is *debilitare*, beside *debere* at 438. `1562^ere` is *tempestas*, near *tempus* at 1564. | *Mediatione* is conjectural. I leave the modifier of *belli* unresolved. *Debito tempore* is a plausible restoration of the two following groups. [Key p. 4](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p04_read.jpg) · [Key p. 7](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p07_read.jpg) · [Key p. 9](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p09_read.jpg) |
| C12–14 | After *implere*, the alphabet gives `neletetiit` with my provisional reading of the low, footed loop as `Q` = *i*. That identification works in the next line, `ne cepto in negotio`. The currency word gives `imperitlibus` under the regular numeric series. | *Velit et ita* is an emendation. For *imperialibus*, the second value of the ambiguous `26`, namely *a*, yields the word exactly. The amount reads `136000`, with a short stroke above part of the number. [Letter, strip 2](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/strip2_L10_18.jpg) |
| C14–16 | `3000` has a codebook entry for Cardinal Richelieu. Here it immediately precedes `1916^ibus`, securely *peditibus*. After *defectum aliquem* the alphabet gives `enabsenniawsd`, including the 8-shaped sign for *d* at the beginning of C16. | The syntax strongly favors **3,000 infantry**. Part of the damaged phrase resembles *in absentia*. Its ending remains unresolved. The superscripts on *experiri* and *intelligere* support the sentence division *experiamur. Intelligentes porro …* [Key p. 11](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p11_read.jpg) · [Key p. 13](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p13_read.jpg) |
| C16–19 | `1220` is *ordinarius*. Its superscript resembles *ij*. The end of *confoederat…s* crosses a line break, with a doubtful curl at the start of C17. C18–19 literally give `diliaentel reqirimus welit`. | The allies’ discussion *de tractanda et concludenda universali pace* is secure. The qualification *ordinarios* is less certain. *Diligenter requirimus velit* accounts for the later spelling slips. [Letter, strip 3](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/strip3_L18_28.jpg) |
| C20–22 | `1954` is *litterae plenipotentiariae*. I read the following `D.` as the abbreviation *domino*. `682^os` uses *factio*, beside *facere* at 681. `1994` is plainly written after *eandem universalem*. | *Confoederatos Maiestatis Vestrae factos* fits the construction. The earlier *universali pace* supplies the referent of *eandem universalem*. Whether `1994` was meant to supply *pacem*, a verb, or other wording remains open. [Key p. 14](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p14_read.jpg) |
| C23–24 | The initial oval plus `F` gives `lt` if the oval is reverse `O`. `972^rum` uses *libertas*, `649^ium` uses *exercitatus*, and the alphabet gives `nosqae illinc`. `638^ri` uses *excludere*. The final superscript on `762` resembles *amur*, possibly *amus*. | I read *ut liberum religionis exercitium restituatur nosque illinc excludi minime habeamur*. The request for free exercise of religion and inclusion in the settlement is clearer than the exact grammatical form of the closing words. [Letter, strip 3](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/strip3_L18_28.jpg) |

## Transcription and runnable Python decoder

The `rows` block is the complete cipher transcription in manuscript order. A caret introduces a superscript, `|` marks intervening clear writing, and `=D.` preserves a probable clear abbreviation. `bar136000` records the overstroke. Shape names distinguish the drawn signs, including the unresolved `curl`. Spaces replace manuscript separator dots, and letter case is normalized.

The numeric series on p. 14 has three ambiguous or duplicated-looking entries. The third numeral under A resembles `26`, the third under C resembles `70`, and the first under K resembles `55`. The regular series gives `28`, `76`, and `15`. I use that series for the literal run. Words such as *gesturos*, *quae*, and *contra* independently support `26=t`, `28=a`, and `76=c`. The decoder preserves each nomenclator headword and its superscript so the grammatical restorations above can be checked independently. [Alphabet table](/Users/richard/.gemini/antigravity-cli/brain/12415aa0-9675-4412-b633-3983ea6a0598/scratch/rakoczi1644/key_pages/p14_read.jpg)

```python
alphabet = "abcdefghiklmnopqrstuwxyz"
reverse = "ZYXWVTSRQPONMLKIHGFEDCBA"
first = (12,36,60,13,37,61,14,38,62,15,39,63,
         16,40,64,17,41,65,18,42,66,19,43,67)

key = dict(zip(reverse, alphabet))
for letter, start in zip(alphabet, first):
    for offset in (0, 8, 16):
        key[str(start + offset)] = letter

key.update({
    "theta": "a", "crossO": "u", "doubleS": "s", "barZ": "r",
    "venus": "n", "pi": "m", "doubleH": "b", "lambda": "e",
    "stemhook": "f", "eight": "d", "crossbox": "q", "loopstem": "o",
    "loopQ": "i", "oval": "l", "curl": "{curl?}",
})

# PDF page followed by individually checked code=headword entries.
pages = """2  156=Adversarij 199=anxietas
3  250=bellum 252=bellum_gerere 256=benignitas 323=commendare 339=compromittere 391=consultare 395=continuare
4  436=dare 439=debilitare 454=defectus
5  638=excludere 649=exercitatus 659=experiri 682=factio 694=felicitas 762=habere 813=imperator 818=implere
6  895=intelligere 943=justus 958=legere 972=libertas 987=longitudo 1020=manus 1037=medicamentum
7  1057=miles 1064=minimus 1070=mittere 1125=negotium 1154=nutare 1220=ordinarius 1234=pax
8  1249=parvus 1284=perpendere 1389=providentia 1425=regnum 1428=religio 1443=restituere
9  1510=spectare 1562=tempestas 1586=tractare
10 1722=universus 1756=generalis 1792=Ungaria_superior
11 3000=Eminentissimus_Cardinalis_Richelius
13 1916=pedites
14 1954=literae_plenipotentiariae 1965=Caesar 1994=November"""

book = {}
for row in pages.splitlines():
    page, *entries = row.split()
    for entry in entries:
        code, lemma = entry.split("=")
        book[code] = (page, lemma.replace("_", " "))

# C01–C24. One physical manuscript line per row.
rows = """60 42 63 943^to 694^u 68 40 16 18 41 12 813^em 49 48 71 20 24 56 H
50 N 199^ros 37 26 62 32 1792 250 76 56 M F barZ Z 37 58 venus 29 V N
14 45 65 26 50 57 L G | theta crossO doubleS K 78 X 20
18 Q 65 E 71 42 81
62
20 63 42 39 18 53 57 70 50 65 37 F Q Z N 64 53 H 22 lambda pi E
81 | 1756^em | 987^oribus 1425^is 252 1965^em 66 37 H L
32 40 venus 1249^em 1057^tum 1020^m 156^sus 24 56 73 958 895^amus
252^ntis? 65 70
44 62 323^tissimos 762 | 17 42 28 37 1037^e V Q 50 73 29 37
71 1586^ta X L 32 68 39 E G theta 339^ssa 73 crossO venus 26 12 13 250^i 62 28 pi
1154^ri 395^tionem 1510^ntia 439^ito 1562^ere 818 24 lambda 39 V F 37 26 70 loopQ 26 256^ne
29 53 16 40 44 70 73 1389^re 16 45 60 53 72 34 48 loopQ 24 1125^o
1070^ndis bar136000 62 pi 80 lambda 49 loopQ 26 oval 70 doubleH 42 doubleS 28 X 3000
1916^ibus 454^tum 12 55 70 17 crossO 53 N V 24 12 36 65 45 24 16 70 theta D 73
eight 659^mur? 895^ntes? 80 40 49 H L 1220^ij? 60 L 16 stemhook 40 lambda 21 V 41 Z 26
curl 81 W 37 1586^nda 53 34 60 L M X 47 E 29 lambda 24 W 20 1722^ali
1234^ce 391 | 29 70 47 78
12 lambda 32 34 53 47 H 53 crossbox 70 barZ 62 N 42 G 74 37 55 78 18
256^e 1284 24 48 81 | 1954 | =D. 1756^i 436^tas 76 loopstem 32 T
53 W 45 H 20 F 40 doubleS | 682^os 45 26 62 34 28 53 Z
16 21 37 71 1722^alem 1994 53 26 76 L 24 60 39 42 13 lambda 57 53
oval F 972^rum 1428^nis 649^ium 1443^atur 16 40 65 33 20 45 70 47 55 78 32
60 638^ri 1064^e 762^amur?"""

seen = set()
for line, raw in enumerate(rows.splitlines(), 1):
    output = []
    for token in raw.split():
        code, caret, ending = token.partition("^")
        if code in book:
            page, lemma = book[code]
            seen.add(code)
            if code == "3000":
                lemma = "3000 numerically / " + lemma
            output.append(f" [{lemma}{caret}{ending}, p.{page}] ")
        elif token == "bar136000":
            output.append(" [136000] ")
        elif token == "|":
            output.append(" | ")
        elif token.startswith("="):
            output.append(" " + token[1:] + " ")
        else:
            output.append(key[token])
    print(f"C{line:02}  {raw}\n     {''.join(output).strip()}")

assert len(rows.splitlines()) == 24
assert seen == set(book) and len(seen) == 51
```