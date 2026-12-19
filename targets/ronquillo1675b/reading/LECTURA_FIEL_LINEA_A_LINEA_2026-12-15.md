# Cartas de Ronquillo, diciembre de 1675: lectura fiel, línea a línea

Versión 3, 15 de diciembre de 2026, corregida tras las revisiones independientes `G7_REVISION_LECTURA_FIEL_2026-12-15.md` y rondas 2 a 4 (la cuarta, limpia). Forma parte del depósito de Zenodo [10.5281/zenodo.25226879](https://doi.org/10.5281/zenodo.25226879) desde la versión 1.0.1.

## Qué es esta tabla

Para cada línea de cifra hay dos columnas:

- **Lo que da la clave K2, sin tocar** (`LECTURA_K2_2026-12-14_2045.txt`): letras seguidas, sin espacios. `<…>` es un signo que la clave no lee.
- **La lectura fiel**: las mismas letras, separadas en palabras y con la ortografía de la época. Cada cambio va marcado así:
  - `{…}` = letras o palabras que pone la lectura y que **no** salen de la clave. Las palabras de contenido puestas por nosotros y los valores que damos a un signo llevan (?); las palabras gramaticales pequeñas (en, la, a, que, y, los, Su) solo van entre llaves.
  - `~~…~~` = palabra de la clave que la lectura quita porque no encaja en la frase.
  - Lo demás que la lectura quita, casi siempre letras sueltas, no se marca, pero se ve comparando las dos columnas. Son unas pocas por línea; el total está en la tabla de cifras.
  - `⟨…⟩` = letras de la clave que no sabemos leer. Se copian tal cual.
  - `[…]` = signo que la clave no lee.
  - `(?)` = palabra dudosa.
  - `emperador {= rey de Inglaterra}(?)`: la palabra sale así de la clave, pero por el contexto creemos que es el nombre en clave de otra persona. En la cifra hay dos grupos distintos que la clave lee «emperador» (`ap` y `fan el`), y que `ap` sea el rey de Inglaterra es solo una lectura posible.
  - V.E. = «Vuestra Excelencia». En la cifra va abreviado: «ve».
  - Un mismo signo puede salir con dos valores: `<u>` se lee «re» en la carta del 27 (E07, E11) y «Casa de Austria»(?) en A27 y B17; `<140>` se lee «Generales»(?) en A31 y «guerra»(?) en B05. En cada pareja, uno de los dos valores está mal; por eso llevan (?).
- La versión en español de hoy y la traducción inglesa parten de esta lectura, pero modernizan y a veces parafrasean. **La lectura que vale como resultado es esta.**

## Comprobación automática y sus límites

`check_fiel.py` comprueba, línea a línea, que todas las letras que no van entre llaves salen de la clave y en el mismo orden. Puede saltarse letras de la clave, pero nunca añadir una sin marcarla. Para comparar, trata como iguales las grafías de la época que se confunden: u/v/b, i/y, g/j/x, c/z/ç/q/k y ñ/n. También ignora la h muda y los acentos.

**Resultado: 252 de 252 líneas pasan.**

Lo que la comprobación **no** ve:
- si se quita una palabra entera sin marcarla (por eso existe `~~…~~`, y se ha revisado a mano);
- si se separan mal las palabras;
- si una h sin llaves cambia una palabra («a» por «ha»).

## Cifras

| Pieza | Líneas | Letras que da la clave | Signos sin leer `<…>` | Letras de la lectura que salen de la clave | Letras sin entender ⟨…⟩ | Letras quitadas marcadas ~~…~~ | Letras quitadas sin marcar | Letras puestas {…} | Letras de glosas {= …} | […] en la lectura | (?) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 57 | 2365 | 34 | 2185 (92.4 %) | 93 | 10 | ≈77 | 217 | 63 | 14 | 30 |
| B | 69 | 2740 | 20 | 2406 (87.8 %) | 208 | 2 | ≈124 | 196 | 42 | 14 | 22 |
| C | 80 | 3084 | 32 | 2838 (92.0 %) | 105 | 19 | ≈122 | 152 | 54 | 31 | 10 |
| D | 30 | 1287 | 9 | 1213 (94.3 %) | 30 | 0 | ≈44 | 69 | 0 | 9 | 5 |
| E | 16 | 541 | 16 | 453 (83.7 %) | 29 | 20 | ≈39 | 92 | 0 | 5 | 17 |
| Total | 252 | 10017 | 111 | 9095 (90.8 %) | 465 | 51 | ≈406 | 726 | 159 | 73 | 84 |

En la lectura hay menos […] que signos sin leer en la clave. Es porque algunos signos se rellenan con una palabra entre llaves y (?), y otros van dentro de un ⟨…⟩.

Hizo esta lectura fiel Claude (Anthropic) el 15 de diciembre de 2026, en colaboración con Miguel Vázquez-Prada Baillet. Ningún paleógrafo la ha revisado.

## A. Carta del 6 de diciembre de 1675

| Línea | Lo que da la clave K2 (sin tocar) | Lectura fiel |
|---|---|---|
| A01 | `sisellegasealaconlusiondelapafeporloque` | Si se llegase a la con{c}lusión de la pa{z}, por lo que |
| A02 | `mudariandesemblantelosinteresesdeestereyno` | mudarían de semblante los intereses de este reyno. |
| A03 | `loquecoredetenerestereysetratadoconfrancianomehace` | Lo que core de tener este rey s{u} tratado con Francia no me hace |
| A04 | `muchadudaperoamijuycionoesposiblequeescedade` | mucha duda; pero a mi juycio no es posible que esceda de |
| A05 | `loslimitesdelabuenavolantadporqueparaunro` | los límites de la buena vol{u}ntad, porque para un ro- |
| A06 | `mpimientoysocorerla<em>domesticadelreyesmenes` | -mpimiento y socorer la {necesidad}(?) doméstica del rey es menes- |
| A07 | `tertalsumadedineroqueparecoquedificultosamente` | -ter tal suma de dinero que parec{e} que dificultosamente |
| A08 | `lepudieransubministrarlasdoscoronasdeespaña` | le pudieran subministrar las dos coronas de España |
| A09 | `y<91+>peronoobstantequeenlorevelary<171>lesgae` | y […]; pero no obstante que en lo revelar y […] ⟨lesgae- |
| A10 | `rtoestoeldesvaratoydesproporcirodemanejar` | -rto⟩ esto, el desvarato y desproporci{ón} de manejar |
| A11 | `estereysusinteresescontrareypaslasreglasdesuconveniencia` | este rey sus intereses contra ~~rey pas~~ {todas}(?) las reglas de su conveniencia |
| A12 | `estavaquenomehara<um>lamayorestravagangaabo` | estava que no me hará {novedad}(?) la mayor estravaganga. ⟨abo- |
| A13 | `asegunheentendidoa` | -a⟩ Según he entendido, a- |
| A14 | `bisanlasultimas<hix>de<181>queelobispodeestrosburg` | -bisan las últimas {cartas}(?) de {París}(?) que el obispo de Estr{a}sburg{o} |
| A15 | `hapedidoalchristianisimoquenoatendiesealosinteresesdesuhermano` | ha pedido al christianísimo que no atendiese a los intereses de su hermano |
| A16 | `paradilatarlapafeyquehaviendosemostradoelchristianisimorenitente` | para dilatar la pa{z}; y que, haviéndose mostrado el christianísimo renitente, |
| A17 | `lemostrouna<h>delemperadorenestaconformidadcobu` | le mostró una {carta}(?) del emperador {= rey de Inglaterra}(?) en esta conformidad, co{n}- |
| A18 | `quesesosegoyqueconlamismaos<91>auncoreoalduquedebitre` | -que se sosegó; y que con la misma ⟨os⟩ {despachó}(?) a un coreo al duque de Bitr{y}, |
| A19 | `queestavaenlacampañaparaquesindilacionbiniesea<181>cobu` | que estava en la campaña, para que sin dilación biniese a {París}(?); co{n}- |
| A20 | `quefacilmenteconoceraveporloqueletenciescri<43+>` | -que fácilmente conocerá V.E., por lo que le ten{go} escri{to}(?), |
| A21 | `vocoreestanegociacionyquenohasidomuneinpropiomidiscu` | ⟨vo⟩ core esta negociación, y que no ha sido mu{y} inpropio mi discu- |
| A22 | `rsodequenuestrosenemigosllevanlamiraahir<53+>al` | -rso de que nuestros enemigos llevan la mira a ir {luego}(?) al |
| A23 | `congresoparainconlajuntaversipuedensacarseaconvenienci` | Congreso para ⟨in⟩ con la junta ver si pueden sacarse a convenienci- |
| A24 | `aoalomeossdesbiarseosaniadosybien` | -a, o a lo me{n}os desbiarse {l}os a{l}iados; y bien- |
| A25 | `doquelospsenipotenciariosdeespañayelemperadorsos` | -do que los p{l}enipotenciarios de España y el emperador {= Emperador}(?) ⟨sos⟩ |
| A26 | `llegaranatienporetirarseyhecharelodio` | llegarán a tienpo, retirarse y hechar el odio |
| A27 | `sobrela<u>es<12+>ertoquesuecodeseanlapafeyvocon` | sobre la {Casa de Austria}(?). Es {ci}erto(?) que {los} sueco{s} desean la pa{z}; y {y}o, con |
| A28 | `losbueosssucesosprosigaetengamosunobue` | los bue{n}os sucesos, prosiga{n}; e tengamos uno bue- |
| A29 | `noensicimiasindudaningunatendremosmenosmal` | -no en Sici{l}ia, sin duda ninguna tendremos menos mal |
| A30 | `paraentrarenelyavesaveeldi<9>taenndesos` | para entrar en él. Ya V.E. save el di{c}(?)ta{m}en desos |
| A31 | `estados<140>es<8+>aquepilegritavamveninguen` | Estados {Generales}(?), es […] a que ⟨pilegritavamveninguen⟩ |
| A32 | `<xe>quehupierenvur<57+>asistenciasefectiva` | […] que hu{b}ieren ⟨vur⟩ […] asistencias efectiva{s} |
| A33 | `con<ter>scompetentesaladefensadenuestrosdo` | con {medio}s(?) competentes a la defensa de nuestros do- |
| A34 | `linisoycontinaaciondesubsidiosparaconfor` | -{m}ini{o}s, y contin{u}ación de subsidios para confor- |
| A35 | `meestotomarsusmedidaspoquepalnosehusesespie` | -me esto tomar sus medidas, po{r}que ⟨palnosehusesespie- |
| A36 | `daculpar` | -da⟩ culpar. |
| A37 | `estabordelleciel<bar>de<181>ielemperadorenparticipo` | Esta ⟨bordelleciel⟩ […] de {París}(?), y el emperador {= rey de Inglaterra}(?) {m}e participó |
| A38 | `lacopiaquedoiavedeel<70+>quepasoen<181>elobispodeestros` | la copia que doy a V.E. de el […] que pasó en {París}(?) el obispo de Estr{a}s- |
| A39 | `burgainstangaadelemperadorsobrelaprisiondesu` | -burg{o} a instan{ci}a del emperador {= rey de Inglaterra}(?) sobre la prisión de su |
| A40 | `hermanoyresolucionsehaestampadoen<74+><m>delaresoluciondelchristianisimosobreeste` | hermano; y resolución se ha estampado en […] […] de la resolución del christianísimo sobre este |
| A41 | `punpiconquevuevequesevancon<76+>pirmabudo` | pun{to}, con que V.E. ve que se van con[…]{f}irma{n}do |
| A42 | `missospetasdequereyestomiraalfindejuntarse` | mis sospe{ch}as de que {este}(?) rey ~~esto~~ mira al fin de juntarse |
| A43 | `enniengaquantoantesyhaviendoisu<am>hecharnosacu` | en Ni{m}ega quanto antes; y haviendo i su {negocio}(?), hecharnos a cu- |
| A44 | `estaselodiodesa<142>magestadbritanicamediro` | -estas el odio de {e}sa {guerra}(?). {Su} Magestad Británica me di{j}o |
| A45 | `queanidieseestoala<h>deveparaqueelemperadortomaen` | que añ{a}diese esto a la {carta}(?) de V.E. para que el emperador {= Emperador}(?) tom{e} en |
| A46 | `breveresolucionalegandoqueelreydemuhacedidodesu<28+>` | breve resolución, alegando que el rey de {Francia}(?) ha cedido de su {empeño}(?) |
| A47 | `asuantesdesaverelanimocesareoyqueherali` | a su antes de saver el ánimo cesáreo, y que hera {menes}- |
| A48 | `pesterseenviasen<59+>lospasaportesyyodevoaas` | -ter se enviasen […] los pasaportes; y yo devo a{ñ}a- |
| A49 | `dirquenunoestuerasistanatrasyelrey` | -dir que n{ing}uno ⟨estuerasistan⟩ atrás; y el rey |
| A50 | `degutanadelantadoparasalirencampañaelprimir` | de {Francia}(?) tan adelantado para salir en campaña el prim{e}r |
| A51 | `headelapritaveraheraprecisodarsatisfa` | {dí}a de la pri{ma}vera, era preciso dar satisfa- |
| A52 | `cionalfranciandoconlaadistenciadelosple` | -ción al Francia ⟨ndo⟩ con la a{s}istencia de los ple- |
| A53 | `nipotinciariosaustriacosyparaesto` | -nipot{e}nciarios austriacos; y para esto |
| A54 | `devodeciravenuosloheditoaotroque<an>que<1875>ve` | devo decir a V.E. no lo he di{ch}o a otro que […] que […] V.E. |
| A55 | `meabisaqueseestaenaniondeenviaren<57+>lapleni` | me abisa que se está en áni{m}o de enviar […] la pleni- |
| A56 | `potenciaparapasaranimegaencasodetan` | -potencia para pasar a Nimega en caso de {fal}(?)- |
| A57 | `tarselosotrosplenipotenariosbo` | -tarse los otros plenipoten{ci}arios. |

## B. Carta del 13 de diciembre de 1675

| Línea | Lo que da la clave K2 (sin tocar) | Lectura fiel |
|---|---|---|
| B01 | `ninvehatenidomi` | n{i} ⟨ve⟩ ha tenido mi- |
| B02 | `nisterioniocupacisipositicaesbocuderodesacamara` | -nisterio ni ocupaci{ón} ⟨sipositica⟩; es {es}cudero(?) de {l}a cámara |
| B03 | `delreyqueesalgomasqueayudadecamaraenvuipuesto` | del rey, que es algo más que ayuda de cámara, ⟨envui⟩ puesto |
| B04 | `quedeseanhijosdeinsordesperonososmisordes<86>` | que desean hijos de {m}i{l}ores(?), pero no ⟨sos⟩ mi{l}ores(?). […] |
| B05 | `alprincipiodeesta<140>fueafranciamandabudo` | Al principio de esta {guerra}(?) fue a Francia manda{n}do |
| B06 | `quepatrocompaniasdelaguardiadelreynovol` | {cu}atro compañías de la guardia del rey, no vol- |
| B07 | `biocontentoperoescriaturayconfidentede` | -bió contento; pero es criatura y confidente de |
| B08 | `laduquesadeposmutquehapesardel<25+>dereyslosministro` | la duquesa de {Port}s{mou}t{h}, que ha pesar del […] de rey s{u}s ministro- |
| B09 | `sdeuenyotropaparcialidadquedeseavanalcava` | -s de {u}n{a} y otra parcialidad, que deseavan al cava- |
| B10 | `llerogasconiialquealelreyteniadabopalabrarepe` | -llero Gasco{ig}n{e}(?), al que el rey tenía da{da} palabra repe- |
| B11 | `tidasveceslesagademanopoderosavaasolicitar` | -tidas veces, le sa{c}a de mano poderosa. Va a solicitar |
| B12 | `queelprincigunlleronseapuestoenmaossdelemperador` | que el prínci{pe} Gu{i}ller{m}o sea puesto en ma{n}os del emperador {= rey de Inglaterra}(?). |
| B13 | `heditoavequeestapataratadelprincigunller` | He di{ch}o a V.E. que esta patarata del prínci{pe} Gu{i}ller- |
| B14 | `onesunacosarediculayqueyaaquebradolabonza` | -{m}o es una cosa redícula, y que ya a quebrado la {la}nza |
| B15 | `porelreydefranciacontenchandodedehaberhechadoconlamemo` | por el rey de Francia conten{t}ándo{se} ~~de~~ de haber hecha{d}o con la memo- |
| B16 | `riainpresaparaescandali<2295>ralmundocontra` | -ria inpresa para escandali{za}(?)r al mundo contra |
| B17 | `la<u>yelemperadordicenhavadoqueporestepunto` | la {Casa de Austria}(?) y el emperador {= Emperador}(?). Dicen ⟨havado⟩ que por este punto |
| B18 | `nosuspenderaelcongreso<pir>elchristianisimohaciaelmayorcadeno` | no suspenderá el Congreso {aunque}(?) el christianísimo hacía el mayor ca{u}d{al} en {n}o |
| B19 | `enviarsuspsenipotenciariossiantesnoestavaentre` | enviar sus p{l}enipotenciarios si antes no estava entre- |
| B20 | `gadoenmanosdeunprincineutraly<pir>ossetengapo` | -gado en manos de un prínci{pe} neutral; y {aunque}(?) ⟨os⟩ se tenga po- |
| B21 | `rnecesarioqueelemperadornocomvengaenespipor` | -r necesario que el emperador {= Emperador}(?) no comvenga en es{to}(?), {yo}(?), por |
| B22 | `soenossnolehalpoinconvenienteyhaviendoledeponerununter` | ⟨soenoss⟩ no le hal{l}o inconveniente; y haviéndole de poner {en} un ter- |
| B23 | `ceronoainingunacorteendondenobospuedabonar` | -cero, no ai ninguna corte en donde nos pueda ⟨bonar- |
| B24 | `siosesenestaporqueaquepivoheditoaveelreyyelduque` | -sioses⟩ en esta; porque a{un}que {y}o he di{ch}o a V.E. el rey y el duque |
| B25 | `deyorgnopuedensertas<45+>niencainnarlosmas` | de Yor{k} no pueden ser ⟨tas⟩ […], ni enca{m}inarlos más |
| B26 | `aestefinporquereyslosdiasrecivenlasinst<243>` | a este fin, porque rey{e}s(?) los días reciven las inst[…]- |
| B27 | `cionesdelreydefrancianotendramascortequeconso` | -ciones del rey de Francia no tendrá más corte que con so- |
| B28 | `spocosquetratandesisonvearalreyisiquepisi` | -s pocos que tratan de {li}son{je}ar al rey; i si qu{i}si- |
| B29 | `eremeterseaotrosfinesenelreynohallarasumerecidoy` | -ere meterse a otros fines en el reyno, hallará su merecido. Y |
| B30 | `siendolosotrosprinciscapacesdeestedepositovosonsusa` | siendo los otros prínci{pe}s capaces de este depósito, {com}o(?) son Su Sa- |
| B31 | `ntidaduvenecianoshejogravequantoruido` | -ntidad u venecianos, ⟨hejo⟩ {juzgue}(?) V.E. quanto ruido |
| B32 | `hicieraenaquellospaisesynucorieramenos` | hiciera en aquellos paises, y n{o} coriera menos |
| B33 | `riescienun<54+>delduquedeflorenciapodriata` | ries{go} en un […] del duque de Florencia, podría ⟨ta⟩ |
| B34 | `tantoomasdanoynomepersuadoqueelemperadorquepie` | tanto o más daño. Y no me persuado que el emperador {= Emperador}(?) quie- |
| B35 | `raacirahetarestasbulsaunprinciaquientiene` | -ra ⟨acirahetarestasbuls⟩ a un prínci{pe} a quien tiene |
| B36 | `buenavoluntadconqueaseguroavequesoide` | buena voluntad; con que aseguro a V.E. que soy de |
| B37 | `opiciondequemejorestraerseahaqueaparte` | opi{n}ión de que mejor es traerse a{c}á que a parte |
| B38 | `ningunaiqueesenjorqueesteenlondresqueenla<171>por` | ninguna; i que es {m}ejor que esté en Londres que en la […], por- |
| B39 | `queahupinoairiescidequeganeamicisien<38+>ve` | -que a{q}uí no ai ries{go} de que gane ami{go}s ⟨ien⟩ […] V.E. |
| B40 | `enla<171>pudieraobraralcaademasdequeelprincipa` | en la […] pudiera obrar al{go}; además de que el principa- |
| B41 | `ldelosendiadoresquehemostinesteresmagestadbri` | -l de los {m}ediadores que hemos ⟨tin⟩ es ⟨teres⟩ Magestad Bri- |
| B42 | `tanicaynoes<222>darleunaquejaymotivodequepueda` | -tánica, y no es […] darle una queja y motivo de que pueda |
| B43 | `conrazondecirquesoloelreydefranciaconfiadelni` | con razón decir que solo el rey de Francia confía del ni ⟨- |
| B44 | `queelpueblosepuedaen<20+>nariantisfijufegara` | que el pueblo se pueda en […] nariantisfijufegara⟩ |
| B45 | `quesisumagestadadetomarestaresolucionseacongrangalan` | que si Su Magestad {h}a de tomar esta resolución, sea con gran galan- |
| B46 | `te<22+>aymanifestarrepugasralasdemasins` | -te{rí}a(?) y manifestar repug{nancia} a las demás ins- |
| B47 | `tanciasienllegandosetehombressin<xe+>nelbi` | -tancia ⟨sienllegandosetehombressin⟩ […] ⟨nelbi⟩; |
| B48 | `porqueyasavevequenosotrossavemosnansgasabu` | porque ya save V.E. que nosotros savemos ⟨nansgasabu- |
| B49 | `teriasquenadiepenilasensuciamosconelmodo` | -terias⟩ que nadie, pe{ro} las ensuciamos con el modo. |
| B50 | `ialfinemperadoroaha<xe+>dorazondeahorcar` | I al fin, ⟨emperador⟩ o a ha[…]do razón de ahorcar |
| B51 | `alprincigunllermoonosisehapodidoinosehai` | al prínci{pe} Gu{i}llermo o no; si se ha podido i no se ha {hecho}(?), |
| B52 | `asidounyerodequesehablamutoenelmundoysi` | a sido un yero de que se habla mu{ch}o en el mundo; y si |
| B53 | `lohasidoosiossehapodidonjusticianosepue` | lo ha sido ⟨osios⟩ se ha podido {e}n justicia, no se pue- |
| B54 | `deofrecermijorocasionparareparareldaosique` | -de ofrecer m{e}jor ocasión para reparar el da{ñ}o {que} si que- |
| B55 | `darconairebo` | -dar con {buen}(?) aire ⟨bo- |
| B56 | `lomismodiciaveenquantoaenviarlospsenipo` | -⟩ lo mismo di{r}ía {a} V.E. en quanto a enviar los p{l}enipo- |
| B57 | `tenciariosoalomenosseosindilacion` | -tenciarios, o a lo menos ⟨seo⟩ sin dilación, |
| B58 | `porqueesennesterhiralencuentrodeelodici` | porque es {m}enester hir al encuentro de el odi{o} |
| B59 | `quesenospuedeatribuerdereusarsapa` | que se nos puede atribu{ir} de re{h}usar {la} pa- |
| B60 | `feyansenelestado<29+>veveequenoduquehallaonsiaeste` | -{z}, y {m}as en el estado […] V.E. vee que no ⟨duque⟩ halla{m}o{s}; si a este |
| B61 | `finospodredeciravecosapositivadenuestrosa` | fin ⟨os⟩ podré decir a V.E. cosa positiva de nuestra |
| B62 | `corteporqueconfaltarcuatropos` | corte, porque con faltar cuatro pos- |
| B63 | `tasdefsandesnohebistomisvasdere` | -tas de F{l}andes no he bisto mis {cartas}(?) ⟨vasdere⟩; |
| B64 | `peropuedocreerqueanresueltoelque` | pero puedo creer que an resuelto el que |
| B65 | `yopaseaniingasinaveardaralo<o>` | yo pase a Ni{me}ga sin a{gu}ardar a lo[…] |
| B66 | `compaesresysupsicoavenodevedecounni` | compa{ñ}er{o}s. Y sup{l}ico a V.E. no deve de co{m}uni- |
| B67 | `carenloqueenestohubiereportenersea` | -car en lo que en esto hubiere, por tener se a- |
| B68 | `lufeparacivernarmeinentrasnohubiereaquepi` | -⟨lufe⟩ para {go}vernarme {m}ientras no hubiere aquí |
| B69 | `ministrocesareo` | ministro cesáreo. |

## C. Carta del 20 de diciembre de 1675

| Línea | Lo que da la clave K2 (sin tocar) | Lectura fiel |
|---|---|---|
| C01 | `<1>do<mp+>essindudaquenoshasidodegrandanoelquela` | […] do […] es sin duda que nos ha sido de gran da{ñ}o el que la- |
| C02 | `stropasdelosduquesdefolfembutelyhosnabru` | -s tropas de los duques de {W}olfe{n}but{t}el y {O}snabru- |
| C03 | `fnoayantomadocuartelesdeibibuerno` | -{ck} no ayan tomado cuarteles de i{n}bierno |
| C04 | `enelelectoradodereducadodejuliers` | en el electorado de{l} ⟨re⟩ ducado de Juliers |
| C05 | `ysumagestadporquehudamossin<36+>pararesistirauna` | y Su Magestad; porque {q}u{e}damos sin […] para resistir a un a- |
| C06 | `tentadodelreydefranciaynuncaseapartademi` | -tentado del rey de Francia, y nunca se aparta de mi |
| C07 | `eltemorde<30+>yyahemoscomenzadoasenti` | el temor de […]. Y ya hemos comenzado a senti- |
| C08 | `relmalenseoscastillejosqueantomadocaque` | -r el mal en e{s}os castillejos que an tomado, ⟨caque- |
| C09 | `nunosonfuertessonvastantesaaseve` | -nuno⟩ son fuertes, son vastantes a aseve- |
| C10 | `rarsoscuartenesdeybiernoycor` | -rar {su}s cuarte{l}es de ybierno y cor- |
| C11 | `tarnossacounnicacionyonosabredecira` | -tarnos {la} ⟨sa⟩ co{m}unicación. Yo no sabré decir a |
| C12 | `veelfundaenntoconqueelmarquesdegranadefen` | V.E. el funda{m}ento con que el marqués de Grana defen- |
| C13 | `dioloscuarteneduquedeybiernodejulie` | -dió los cuarte{l}e{s} ⟨du⟩ ~~que~~ de ybierno de Julie{rs}, |
| C14 | `porquenuseoendicequeesteneriuntratadoco` | porque ⟨nuseoen⟩ dice que es{tá} ⟨neri⟩ un tratado co{n} |
| C15 | `buelduque<xe><mur>dequesevantesenimilhombresduquedando` | ⟨bu⟩ el duque […] […] de que se {le}vant{as}en {se}i{s}(?) mil hombres, ⟨duque⟩ dando- |
| C16 | `seeldineroparalasevaysubsidiosparaelsustento` | -se el dinero para la {l}eva y subsidios para el sustento. |
| C17 | `nopuedocreerqueayasidoestalaocasionpiesenla` | No puedo creer que aya sido esta la ocasión, p{u}es en la |
| C18 | `posturaenquenoshallasenflandesyenlamoselano` | postura en que nos halla{mo}s en Flandes y en la Mosela no |
| C19 | `pareceposiblequesepuedatirarmayorconvenienciade` | parece posible que se pueda tirar mayor conveniencia de |
| C20 | `unprincitancontrariovo<mur>queugualealhaber` | un prínci{pe} tan contrario ⟨vo⟩ […] que ugual{e} al haber |
| C21 | `aventeradoloefectivodelosdebransuycy` | avent{u}rado lo efectivo de los de Br{u}ns{w}ic{k}. |
| C22 | `supsicoaveessirvadeabisarenenqueestadoesta` | Sup{l}ico a V.E. {s}e sirva de abisar{me} en qué estado está |
| C23 | `eltratadodehanoverbo` | el tratado de Hanover. |
| C24 | `lavenignidaddesumagestaden<ed>rmeeslaqueyoprocuromire` | La venignidad de Su Magestad en […] {oí}(?)rme es la que yo procuro m{e}re- |
| C25 | `garensuinperial<81+>puesaseguroavenoomito` | -{cer} en su inperial […]; pues aseguro a V.E. no omito |
| C26 | `aquepinadadequantoentiendoseestereypabia` | aquí nada de quanto entiendo. ⟨seestereypabia⟩ |
| C27 | `nohapartidohequeltonynumagestadbritanica` | No ha partido {S}ke{lton}; y ⟨nu⟩ Magestad Británica |
| C28 | `solopidealemperadorponerleenmanostergarassequede` | solo pide al emperador {= Emperador}(?) ponerle en manos ter{ce}ras; sé que de- |
| C29 | `seasereldepositariodelprincigunllermo` | -sea ser el depositario del prínci{pe} Gu{i}llermo; |
| C30 | `yamientendersiendoestacortetanmalaenparu` | y a mi entender, siendo esta corte tan mala, en par{e}- |
| C31 | `celamejorparaeste<25+>porquevoheditoaveelminis` | -ce la mejor para este […]; porque {y}o he di{ch}o a V.E. el minis- |
| C32 | `terionopuedesermasdepravadonielanimode` | -terio no puede ser más depravado, ni el ánimo de- |
| C33 | `lreymaspropensoa<35+>dejandoseenganarde` | -l rey más propenso a […], dejándose engañar de |
| C34 | `hideasfantasticasyalinsmotienpolodemasde` | ideas fantásticas; y al {m}ismo tienpo lo demás de |
| C35 | `lanacisiescontrariaaelduqueenlacorte` | la naci{ón} es contraria a el duque; en la corte |
| C36 | `nopuedenmalafuerahallarasumericidosiso` | no pueden mal; a fuera hallará su mer{e}cido si {l}o |
| C37 | `ententayenotropaqualquierpartepuedeobrary` | {in}tenta; y en otra qualquier parte puede obrar. Y |
| C38 | `yaqueestereyhadeserendiadoresmenirquemagestad` | ya que este rey ha de ser {m}ediador, es men{este}r que Magestad |
| C39 | `cesareasehagaestecustoygalanteriaque` | Cesárea se haga este {g}usto y galantería, que |
| C40 | `puedeserhusascosassecompodgandeon` | puede ser ⟨husas⟩ cosas se compo{n}gan de ⟨on- |
| C41 | `ertequesediaaproveteyel<132>quetenia` | -erte⟩, que se ⟨dia⟩ aprove{ch}e. Y el […] que tenía |
| C42 | `elemperadordelosra<107>eshabracasadoporquehaviendo` | el emperador {= Emperador}(?) de los ⟨ra⟩ […] es habrá c{e}sado, porque haviendo |
| C43 | `prorrogadoelreyelparlamentosinpasarseiningunaco` | prorrogado el rey el Parlamento sin pasarse ninguna co- |
| C44 | `ncernienteal<112>pubsigunohatenido<27+>ladelos` | -ncerniente al […] pub{l}i{co}, no ha tenido […] la de los |
| C45 | `ra<109>esbo` | ⟨ra⟩ […] es. ⟨bo⟩ |
| C46 | `magestadbritanicacontinuasusinstanciasen<77+>a` | {Su} Magestad Británica continúa sus instancias en […] a |
| C47 | `queseentablelaconferenciaennimegaparadonde` | que se entable la conferencia en Nimega, para donde |
| C48 | `dicenqueestanpro<mu+>tosapartirlospse` | dicen que están pro[…]tos a partir los p{l}e- |
| C49 | `nipotenciariosdefranciaymonsieurtenquepinsqueesuno` | -nipotenciarios de Francia; y monsieur ⟨tenquepins⟩, que es uno |
| C50 | `desosdehaestaparaponercadadiaenevecucisi` | de{s}os, ⟨deha⟩ está para poner cada día en e{j}ecuci{ón} |
| C51 | `subiavetencaentenhedoqueelintentode<25+>es` | su bia{j}e. Ten{go} enten{di}do que el intento de […] es |
| C52 | `<53+>propoesrunatreguafundandoenel` | […] propo{ne}r una tregua, fundando en el |
| C53 | `ellogrodevastisimosdisignioscontraespañayel` | el logro de vastísimos disignios contra España y el |
| C54 | `emperadorcuyacopiaponcaenladeveparaqueadverti` | emperador {= Emperador}(?), cuya copia pon{go} en la de V.E. para que adverti- |
| C55 | `dodellosumagestadmandeconestaprecaucionnla` | -do dello Su Magestad mande con esta precaución {a} la- |
| C56 | `s<sor>esdesusministrosqueandehiralcongresoyveprocure` | -s […] de sus ministros que an de hir al Congreso; y V.E. procure |
| C57 | `quenobossucedaconellosloqueen<nus>aos` | que no bos suceda con ellos lo que en […]. A {e}s- |
| C58 | `toanadirequesehacen<ey>pasinstanciasdeparte` | -to añadiré que se hacen […] ~~pas~~ instancias de parte |
| C59 | `defranciaenlacortedevabieraparaquecon<te>rsevole` | de Francia en la corte de Ba{v}iera para que con […] se vol{v}{a} |
| C60 | `contraelemperadorcevandolecon<et>sdesadi` | contra el emperador {= Emperador}(?), cevándole con […]s de s{u} di- |
| C61 | `gnidadinperialypromesasdelcasamientode` | -gnidad inperial y promesas del casamiento de |
| C62 | `su<id>paconeldelfinparacuyoefectohaenviado` | su […] con el Delfín; para cuyo efecto ha enviado |
| C63 | `madamadesahayequeestaen<181>muverdelministrodefranciaen` | madama de {l}a Haye, que está en {París}(?), mu{j}er del ministro de Francia en |
| C64 | `conlacortelosdiaspasadosunpresentedemui` | ~~con la~~ {aquella}(?) corte, los días pasados un presente de mui |
| C65 | `ricasgasasalahijadelduquedepartedelchristianisimoydeva` | ricas gasas a la hija del duque, de parte del christianísimo y de{l} |
| C66 | `delfinconotrosregasosmuigblesunica` | Delfín, con otros rega{l}os mui {no}bles, única- |
| C67 | `mentealfindecarnosconestavacionaadmi` | -mente al fin de c{eg}arnos con esta ⟨vacion⟩ a admi- |
| C68 | `tirpatreguaindiciosefidentesdedepebu` | -tir {la} tregua; indicios e{v}identes de ⟨depebu⟩ |
| C69 | `delellogrodesusperniveososintentosbo` | ~~del~~ el logro de sus perni{ci}osos intentos. |
| C70 | `yoponcaenmanosdeveelpapeladjuntocopi` | Yo pon{go} en manos de V.E. el papel adjunto, copi- |
| C71 | `adoalpiedelasetradelqueamimehandado` | -ado al pie de la {l}etra del que a mí me han dado |
| C72 | `en<ey>paconfidenciaparaqueporelreobisponoucael` | en […] ~~pa~~ confidencia, para que por él ⟨reobispo⟩ {con}o{z}ca el |
| C73 | `estadodelaligaqueestahaciendoelchristianisimoconesgunza` | estado de la liga que está haciendo el christianísimo con es{gu}{i}za- |
| C74 | `rosyqueyaqueaunhudaabiertalapuerta` | -ros; y que ya que aún {q}u{e}da abierta la puerta |
| C75 | `alanegociacionsehagandepartidelemperadorpas<xe+>sconveniente` | a la negociación se hagan de part{e} del emperador {= Emperador}(?) pas[…]s conveniente- |
| C76 | `sparamejorarlaacuyofinyoparticipooi` | -s para mejorarla; a cuyo fin yo participo oi |
| C77 | `lamismacopiaalemperadorprincidesigniyde<ey>paselduquesu` | la misma copia al emperador {= Emperador}(?), prínci{pe} de {L}igni y de […] ~~pas~~ el duque. Su- |
| C78 | `plicoavesesirvaconlareservaquepideel<fen>` | -plico a V.E. se sirva con la reserva que pide el […] |
| C79 | `conquemelasanconfiadoymedevopromiter` | con que me la an confiado, y me devo prom{e}ter |
| C80 | `desu<171>` | de su […]. |

## D. Papel adjunto a la carta del 20 de diciembre

| Línea | Lo que da la clave K2 (sin tocar) | Lectura fiel |
|---|---|---|
| D01 | `reymonsieurdesanromain<al>pordelchristianisimoalosesgunza` | ⟨rey⟩ Monsieur de San Romain, […] ⟨por⟩ del christianísimo a los es{gu}{i}za- |
| D02 | `rosnoestamuisatisfetodelacorteporquepretendiaser` | -ros, no está mui satisfe{ch}o de la corte, porque pretendía ser |
| D03 | `plenipotenciarioconmonsieurdebitriycolvertnoyen` | plenipotenciario con monsieur de Bitri y Colvert, no yen- |
| D04 | `domonsieurdechaunescuyopuestoinfaliblementeseprometiapor` | -do monsieur de Chaunes, cuyo puesto infaliblemente se prometía por |
| D05 | `lasnegociacionesgaablesalafranciaquehaconsegundocon` | las negociaciones {a}g{r}a{d}ables a la Francia que ha consegu{i}do con |
| D06 | `esgunzarosqueansidopagadosyenteramentesatisfetosde` | es{gu}{i}zaros, que an sido pagados y enteramente satisfe{ch}os de |
| D07 | `sosatrasadosqueselesdebianensaldelcondadode` | {lo}s atrasados que se les debían en sal del condado de |
| D08 | `vorciaselditosanromainrespectodeestedisgusto` | {B}or{goñ}a(?). El di{ch}o San Romain, respecto de este disgusto, |
| D09 | `enelultimomemorialquedioaesgunzarosparalacon` | en el último memorial que dio a es{gu}{i}zaros para la con- |
| D10 | `csusionyratificaciondesutratadohapuestounarticu` | -c{l}usión y ratificación de su tratado, ha puesto un artícu- |
| D11 | `loanbiguoenel<180>delapartedondeandeserbirlas` | -lo anbiguo en el […] de la parte donde an de serbir las |
| D12 | `tropasqueselevantarenensusdominiosy<nap>queesta` | tropas que se levantaren en sus dominios; y […] que esta |
| D13 | `anbiguedaddaaentenderquenoserancadosaser` | anbigüedad da a entender que no serán {oblig}ados(?) a ser- |
| D14 | `birfueradefranciacontralaintenciondelreyqueprete` | -bir fuera de Francia, contra la intención del rey, que prete- |
| D15 | `ndeserbirsedellosenqualquierparteysegunlopidiere` | -nde serbirse dellos en qualquier parte y según lo pidiere |
| D16 | `laocasion` | la ocasión. |
| D17 | `laanbiguedaddeestearticulohaenojadountoalrey` | La anbigüedad de este artículo ha enojado {m}u{ch}o al rey, |
| D18 | `aquienlosenemigosdesanromainenlacorteanper` | a quien los enemigos de San Romain en la corte an per- |
| D19 | `<58+>suadidoqueestoloaiconanliciaparavengarse` | […]suadido que esto lo ai{zo} con {m}alicia para vengarse |
| D20 | `deinlajusticiaquedicehaberseleiinnegarleelpuesto` | de ⟨in⟩ la justicia que dice haberse le {hecho}(?) ⟨ii⟩ {en} negarle el puesto |
| D21 | `quepretendiaysuponenqueestearticuloleha<90+>` | que pretendía; y suponen que este artículo le ha […]- |
| D22 | `dodeconciertocon<el+>paraeste<25+>` | -do de concierto con […] para este […]. |
| D23 | `elreylehachandadoenteramentelodarestecapituloydejarlaco` | El rey le ha {m}andado enteramente ⟨lodar⟩ {borrar}(?) este capítulo y dejar la co- |
| D24 | `ncsusiondeeste<am>paraelquepalyanofaltacarequepi` | -nc{l}usión de este […] para el que ⟨pal⟩ ya no falta {o}{t}r{o}(?) {re}qui- |
| D25 | `sitoamonsieurdegravellequedentrodepocosdiaspar` | -sito; a monsieur de Gravelle, que dentro de pocos días par- |
| D26 | `teaiparasanvermaincandoleprimeroan` | -te ai para San {G}ermain, {en}ca{rgá}ndole primero |
| D27 | `unaprete<eb>tacisidequelaintenciondelreyysiyaenes` | una pr{o}te[…]{s}taci{ón} de que la intención del rey ⟨ysiya⟩ en es- |
| D28 | `tebormiosanbiguonoesquelastropassevantadasensus` | -te ⟨bormio⟩ anbiguo no es que las tropas {le}vantadas en sus |
| D29 | `dominiossirvansolamenteenaperoenqualquierparteadondeelrey` | dominios sirvan solamente en ⟨a⟩, pero en qualquier parte adonde el rey |
| D30 | `losmandarebo` | los mandare. |

## E. Carta del 27 de diciembre de 1675

| Línea | Lo que da la clave K2 (sin tocar) | Lectura fiel |
|---|---|---|
| E01 | `ic<u><bu>queenlahadepediraparaeltan` | ⟨ic⟩ […] […] que en la ha de pedir a para el ⟨tan- |
| E02 | `llertampocoselatencide<u>usarporqueceno` | -ller⟩; tampoco se la ten{go} de {re}usar, porque ⟨ce⟩ no |
| E03 | `deterunministrodepreyescusarningunasenadedesunion` | de{ja de s}er(?) un ministro de{l} rey, {y} escusar ninguna seña de desunión |
| E04 | `<xe>losdosparientesinportaaenpimasqueencapa` | {entre}(?) los dos parientes; inporta a{qu}í(?) más que en {cualquier}(?) |
| E05 | `parteestademostracionbo` | parte esta demostración. ⟨bo⟩ |
| E06 | `estosdiascoreunruidoqueelreypermitealchristianisimo` | Estos días core un ruido que el rey permite al christianísimo |
| E07 | `<u>clutadedosmiphombressparaelterci<bu>deesco` | {re}cluta(?) de dos mi{l} hombres para el terci{o}(?) de Esco- |
| E08 | `ciay<99>edeserquehaganalgoenirsanda` | -cia, y {pu}ede(?) ser que hagan algo en Ir{l}anda. |
| E09 | `elslordeyysyotracongresojamosenetarso` | El ⟨slorde⟩ y ⟨ys⟩ yo tra~~congreso~~{ba}jamos en e{s}t{orb}ar{l}o(?), |
| E10 | `nuquenoseamasqueparadaraentenderlaquejanu` | {aun}que no sea más que para dar a entender la queja. |
| E11 | `elrey<u>slondeicif<u>ce<ey>pasotisfacion` | El rey {re}s{p}onde(?) y {o}f{re}ce(?) {toda}(?) ~~pa~~ s{a}tisfación |
| E12 | `yniegala<77+>yyolatolerancianocib<bu>` | y niega la {orden}(?), y yo la tolerancia no ~~cib~~ […] |
| E13 | `tacite` | táci{tamen}te(?). |
| E14 | `yoquepisieraestartanciertodeesconia` | Yo {qui}siera estar tan cierto de Esco{c}ia |
| E15 | `aloestoidelos<ser>espuesnuelreyquepisiera` | {como}(?) lo estoi de los {ingleses}(?), pues {aunque}(?) el rey {qui}siera, |
| E16 | `nosa<25+>racienyy<bu>paraeleldeguen<ey>elreyno` | no sa{ca}ra(?) cien ⟨yy⟩ […] para el ⟨el⟩ de ⟨guen⟩ […]; ~~el rey no~~ |
