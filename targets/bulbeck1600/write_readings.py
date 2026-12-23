import build_texts
rd, counts = build_texts.build()
PROSE = {
'f105r': ("Two recipes with single words in cipher. Aqua cinamomi: … nim **[..]** auf linder wärme stehen … "
          "Oleum croci: … geuß von dem allerreinsten **spiritu vini**, **putrificirs** auf ein **monat**, **in fimo equino**, … "
          "Thue in ihn **den helm**, Und geuß **s: v:** in dem **t:**, distilirs …",
          "Cinnamon water: … [..] let it stand on gentle heat … Oil of saffron: … pour on it some of the purest spirit of wine, "
          "putrefy it for a month in horse dung … Put the helm (still-head) on it, and pour s(piritus) v(ini) into the t. "
          "(a vessel; the abbreviation is not resolved); distil it …"),
'f114r': ("Ein Gutten gerechten Warhafftigen Balsam zu machen, welcher weder lebendig noch todt faulen lest … zu einem Volkommenen elixir "
          "gemacht werden, als aus **mirren**, **safran**, Und **aloepatico**. Und vonn **zimetrinden** … R. **mirre**, **aloepatico**, "
          "**croci**, **cinamomi**, Ana j. quart. Thue es in ein **pellican**, in **arena**, Las … zwen monat.",
          "To make a good, right and true balsam that lets nothing rot, living or dead … made into a perfect elixir, as from myrrh, saffron "
          "and hepatic aloe, and from cinnamon bark … Take myrrh, hepatic aloe, saffron, cinnamon, of each one quart. Put it in a pelican, "
          "in sand; let it … two months."),
'f114v': ("Primum ens de Mineralibus. Das mineral Auri od Antimonij klein greiben, j lb, **salis circulati** iiij lb, welches sublimato "
          "**salormoniack** ist, mische zusammen und las also **diegeriren** in **fimo equino** auf ein monat, so wirt ein **wasser** darauß … "
          "Separir purum ab Impuro. Dan nim R. purum, und **coaguliers in lapidem**, dem selben **soluir** mit **vino rectificato**. "
          "Darnach scheidt im widerumb … darvon, Und las **solviren** Super **marmor**, so wirst ein **liquor** darauß … "
          "Primum ens Gemmarum: R. Smaragd klein greiben ʒ 1, calcinirt **in sale soluto**, als lang bis es sich weisset. Und darnach "
          "**soluirt**, setz in ein viol, versigilliert mit Sigillo hermetis, setz in das … Δ, mit **blossen glas** … materia in den **hohe** "
          "(struck: **schdben**) **schweben**, **und nicht den boden** brennen …",
          "The first being of minerals. Grind the mineral of gold or of antimony small, 1 lb, with 4 lb of circulated salt, that is "
          "sublimated sal ammoniac; mix them and let them digest so in horse dung for a month: a water comes of it … Separate the pure "
          "from the impure. Then take the pure and coagulate it into a stone; dissolve the same with rectified wine. Then separate it "
          "again …, and let it dissolve on marble: you will get a liquor from it … The first being of gems: take emerald ground small, "
          "1 drachm, calcined in dissolved salt until it whitens; then dissolved, set in a phial sealed with Hermes' seal, set in the … "
          "fire with bare glass … the matter to float up high (the writer first wrote 'schdben' and struck it) and not burn on the bottom …"),
'f115r': ("Primum ens ex herbis. R. Chelidonie od. melissa, **zerstos zu einem mus**, thue es in ein glas, **versigillire es mit sigillo "
          "hermetis**, setz in **rosmist zu diegeriren auf ein monat. Darnach mer [..], auch ein monat diegerirt; scheidt das rein vom "
          "unreinen, leg das rein in ein glas mit sale solluto, mach es zu und las an der sonnen stehen ein monat. So finstu am boden ein "
          "liquor [?dem] [..] [..], und das saltz darauf schw[e]ben; das scheidt von einander**. So hastu …",
          "The first being from herbs. Take celandine or melissa, crush it to a pulp, put it in a glass, seal it with Hermes' seal, set it "
          "in horse dung to digest for a month. Then [..] more, also digested for a month; separate the pure from the impure, put the pure "
          "in a glass with dissolved salt, close it and let it stand in the sun for a month. Then you will find at the bottom a liquor "
          "[..] [..] [..] and the salt floating on it; separate them from each other. So you have …"),
'f115v': ("De arcano primae materiae. Primam materiam in ein flasco, **las digerir**en **in digestione, resolute** auf ein monat … "
          "darnach setz die **addizion, monarchie, in equali pondere**, las also diegeriren, in **einem auf den anderen monat**; nach disem "
          "nim die materiam, distillir auß dem Vass herüber … Von dem Arcano Lapidis philosophorum. R. Im namen des herren iij, und "
          "separier darvon **purum ab impuro**; denselbigen nach las **reverberire usque in albedinem, die sublimier** dann **salmiac**, "
          "so lang biß **resolvirt** wirt; das **coagulir** und **resolvirs** wider. Darnach setz in ein **pellican**, las **diegeriren** "
          "auf ein **mona[t]**, das **coaguliers** in ein **corpus**, das brant nimmermer.",
          "On the secret of the first matter. Put the first matter in a flask, let it digest in digestion, resolved, for a month … then "
          "set the addition, the 'monarchy', in equal weight; let it digest so from one month to the next; after this take the matter "
          "and distil it over out of the vessel … On the secret of the philosophers' stone. Take in the name of the Lord iij, and separate "
          "from it the pure from the impure; afterwards let the same reverberate until white; then sublime it with sal ammoniac until it "
          "is resolved; coagulate it and resolve it again. Then set it in a pelican, let it digest for a month, and coagulate it into a "
          "body that never burns."),
'f191r': ("Vitriol Öl zu machen. Nim C: **vitriol**, geuß so darüber so viel **gebrandten wein**, … Darnach zeuch dz Oel von dem "
          "**gebranden wein** durch AB, unnd distilier das Oel noch ein mal … dz Oel **an die sonnen**, voll zusammen vermacht …",
          "To make oil of vitriol. Take vitriol and pour over it as much burnt wine (brandy) … Then draw the oil off from the burnt wine "
          "through AB, and distil the oil once more … the oil [set] in the sun, filled and closed up …"),
'f117r': ("Mj: Darauff geuß das **leimen wasser**, welches vor **aufgang** ☉ **der sonnen geschöpfet** werden, unnd sich … Das ist "
          "**nicht gegen dem stram**, sondern darvon. Und … Der **leimen [..]**: aber auch das angemachte Wasser, unnd **ihn [..] "
          "zunemenden mon** gesamlet werden, 3 Tage **zuvorn, oder voll geworden**. Vor **aufgang** ☉ **der sonnen**. Und laß es "
          "verschloßen sieden 3 Stunde. Dann …",
          "Pour on it the loam water, which must be drawn before sunrise (☉) … that is, not against the stream but away from it. And … "
          "The loam [..]: but also the prepared water and [..] must be gathered in the waxing moon, three days before, or [when it has] "
          "become full; before sunrise (☉). And let it simmer, closed, for three hours. Then …"),
'f118r': ("… Oder **drei tage nach dem vollen mon gebrauchen** … 3 **tage vor dem neuen monde**.",
          "… or use it three days after the full moon … three days before the new moon."),
}
HEAD = ('# {doc}: reading\n\n<!-- {title} -->\n'
        '<!-- measure: cipher_markup=⟦⟧ -->\n<!-- Conventions: NOTES.md, "Reading conventions"; the same reading line by line is in lines_{doc}.md. -->\n\n{prose}\n')
import pages
titles = {d: t for d, t, _ in pages.DOCS}
import re
for d, ls in rd.items():
    prose = re.sub(r'\*\*([^*]+)\*\*', r'⟦\1⟧', PROSE[d][0])
    body = HEAD.format(doc=d, title=titles[d], prose=prose)
    open(f'reading_{d}.md', 'w', encoding='utf-8').write(body)
    lines = f'# {d}: the reading line by line (for replay.py); cipher words in ⟦ ⟧\n\n'
    for lab, t in ls:
        lines += f'## {d}.{lab}\n{t}\n\n'
    open(f'lines_{d}.md', 'w', encoding='utf-8').write(lines)
    open(f'translation_{d}.md', 'w', encoding='utf-8').write(f'# {d}: English translation\n\n{titles[d]}\n\n{PROSE[d][1]}\n')
print('written', len(rd))
