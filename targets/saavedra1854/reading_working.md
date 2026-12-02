# Ayer MS 1425: working reading of the shorthand (in progress, 2 Dec 2026)

Notation: `[?]` after a word = uncertain; `[..]` = a sign not read; `[skeleton]` = consonant skeleton seen,
word not found. Longhand words in the original are in *italics*. Line numbers are the shorthand lines on the photo.

## 057: letter to Felix Ruiz de Fortuny, 8 August 1854 (letterhead "Direccion de Hidrografia")

- l.1  Mi apreciable amigo: la circunstancia de estar [..]mente en esta Corte
- l.2  el *Brig. D. Ramon Acha*, Comandante
- l.3  General del *Ap.o* de *Filipinas*, [aunque / unica?] [B: ocasion? quiza?] [C: v-s / v-r] [D: sea?]
- l.4  por mucho tiempo[?], me induce a decir a Ud. que en el
- l.5  informe que he [v-..-ado: evacuado?] con fecha de 7[?] de Julio ultimo

- l.1 again: the adverb after "estar" = hook + \ + horizontal + tick + mente: ultimamente[?]
- l.6  sobre el pensamiento de Saavedra [6.8: visto? justo? juzgo?] en[?] [6.10: lugar? el autor?]
- l.7  [7.1: ring + long stem] [7.2: arched dash] [7.3: cup + 7: un?] metodizar los trabajos hidrograficos del
- l.8  [Archipielago] *Filip.o*, indicaba despues de mostrar
- l.9  mi[?] [9.2: hooked stroke + loop + stem] [9.4: crossed sign] [9.5: looped word, -mente?] mi/me[?] [d-d-a: dada? indudable?] necesidad y la conveniencia
  (cf. the plain letter of 9 Aug: "demostrando razonadamente su urgente necesidad y conveniencia, manifestaba lo util que seria oir la opinion de V.")
- l.10 de oir [narrow loop: antes?] [cup + 7, as 7.3] [7 + stem + big loop] el/al [d + hump: dicho? del?] [mas?] ...
- l.11 ... *Acha* [11.1: long word with tail] [11.2: big loop sign] con [11.4: big left arc + loop + horizontal] de que todos[?] [por?]

Notes: -mente / -miento = horizontal (m) + long down-stroke ending in a big loop to the left (l.1, l.6). The arched
dash = y (l.9 "necesidad y la conveniencia"). oir = ring + dash + rising stroke with a round hook.

Signs fixed in lines 6-8: sobre = stem + ring + dip + rising stroke with a hook; Saavedra = rising arc + small cup +
\ + / with a hook; metodizar = long horizontal + \ (two segments) + notch + big round corner and long tail (r written
downward); los = hooked stem + loop at the foot + thin upstroke; trabajos = hooked \ + / + dip + left curve + loop +
upstroke; hidrograficos = \ + / + loop + right arcs + horizontal + long stem + loop + tick; indicaba = hooked 7 +
\ + tick + long stem curving left (aba); despues = \ / | / (W-shape); mostrar = horizontal + small notch + hooked \
+ / with a round hook; Archipielago = hooked upstroke + big arch + stem.

Signs fixed in lines 1-5 (add to KEY_working.md): aunque[?] = wave + 7 + vertical; mucho = horizontal + dip +
tall arch + ring; tiempo[?] = 7-like + horizontal + long stem + ring; me/mi = horizontal with a down-tick;
induce = 7 + \ + rounded foot + /; a = short tick; decir = \ + / + notch + / with a round hook; Ud. = small cup
+ long \; que = short steep stroke; informe = Z + ring + rising stroke + long horizontal; he = small caret;
con = stem with a ring at its foot on the left (d-like); fecha = hooked horizontal + arch + wiggle; Julio = big
left arc + small angle + stem + ring; ultimo = curl + stem + hump + horizontal ending in a ring.

## 057 lines 9-11, second pass (2 Dec, after the report of 7 July, Ayer MS 1426, was found)

The passage of the report that the letter refers to (MS 1426, images 016-017): "sería útil, si así lo considerase
V. E. que informase por su parte, alguno de los gefes de la Armada existentes actualmente en la Córte ... y
particularmente el comandante general del mismo, que accidentalmente se encuentra en la Península, en razon á que
este gefe reune á su acreditada competencia en la materia, la circunstancia de poder apreciar ..."

- l.10: the long diagonal with a bowl at its foot after "de oír" is not a sign of this line: it is the -encia
  flourish of "conveniencia" (l.9) coming down into l.10. The line is: de | oír | [10.3: thin rising narrow loop,
  small cup at the top, 7: loop + u-n? "un"? "bien"?] | [10.4: tall stem with a small curl: el / al] | [10.5: thick   + hump, h-shaped: d-ch "dicho"? d-t?] | mismo (horizontal + / + short horizontal + small ring: m-s-m-o, sure) |
  [10.7: left arc + bar + long / + long bowl to the right: j-f...? ...encia?] and then l.11 opens with *Acha*.
- l.11: *Acha* | [11.1: narrow rising loop + hump + wavy 7 with a long stem + thick \ + long tail down-left:
  ...n-d-r / ...n-t-ado: presentado? entender?] | [11.2: large oval loop with a short dash inside and a flag at the
  top right: a convention sign, not read] | [11.3: stem with a curl at the top and a loop at the foot: lo (not "con",
  which has no curl)] | [11.4: big left arc running over into a loop and a horizontal: j + f = gefe? or objeto?] |
  de | que | [11.7: hooked \ + loop + upstroke: todos?] | [11.8: figure 8 with a tail: por?] (goes on on 058).

## 057 l.9-11 and 058 l.1-6, third pass (2 Dec, with the 223-sign dictionary and `tools/skel.py`)

Signs fixed on the strokes first, then checked against the sentence; the 9 August letter to Acha (061-062) is the control.

- 057 l.6-7: sobre el pensamiento de Saavedra [..] [..] [..] | con este[?] fin[?] metodizar los trabajos hidrograficos del
- 057 l.8: Archipielago *Filip.o*, indicaba despues de mostrar
- 057 l.9: [m..] [..] [..] [..] [de toda?] necesidad y la conveniencia
- 057 l.10: de oír oficialmente[?] (f-s-l-mente, the build of "Oficialidad" in 077) el del[?] mismo [s.., big bowl: Señor?]
- 057 l.11: *Acha* - presentado[?] (p-r-s-n-t + -ado tail) - no obstante[?] (no + st + the -ante loop) de que tanto[?] por
- 058 l.1: haber llegado hace poco de[?] (smeared) su destino (d-s-t-n-o) [blotted false start] por [cup + stroke]
- 058 l.2: [..] [..] conocimientos esta en el caso[?] de poder
- 058 l.3: ilustrar (l-s-t-r-r) [al / le] no solo sobre el modo de llevar
- 058 l.4: a cabo una disposicion (the sign of 077) tan necesaria a nuestra navegacion (n-a-v-g + -cion) como
- 058 l.5: a nuestra [con.. / honra?] - ~~[struck]~~ [t-m-p-o: tampoco?] - sobre todo en la
- 058 l.6: parte mas [d/k-..-f-..-r] para[?] [lo / no] que se la [con...]

Control: the letter of 9 August (062), longhand, says of the same thing "que tanto interesa á nuestra navegacion en aquellos
mares como á nuestra honra" and "ilustrase por su parte al Govierno sobre este importante punto".

## 047 l.1-7 and 049 l.1-4, second pass against the photo (2 Dec)

- 047 l.2: the longhand word looks like *extraordinario* / *estraordin.o* (guess; blotted). The sign after it is written over.
- 047 l.3 first long sign: \ + rise + blot + stem + p + rise + arc. No word in `skel.py`; not read.
- 047 l.3 last sign: n-f-o-r + bar + hook + bar: "informarme" fits the strokes; "informe" alone does not.
- 047 l.6-7 bracket: the signs agree with "Ud. sabe con que clase de ... puedo yo contar para esto".
- 049 l.1 end, l.2: "sigo trabajando ... y es necesario como Ud. debe conocer" agrees with the strokes; 2.8, 3.2, 3.3, 3.5 not read.
- 049 l.4: "desairado con la conciencia de no merecerlo" agrees with the strokes.
