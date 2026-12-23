# R9653: Alonso Sánchez to Charles V, Venice, 20 November 1522 (RAH Salazar 9/26 ff. 299-300), reading

Re-read 23 Oct 2026 (Claude Opus 5.5, REREAD_BRIEF batch b23); log in `R9653_reread_log.md`, line-by-line cipher and
decode in `R9653_cipher.txt`. Rests on: the clear text of f. 299r-v read from the DECODE images (`read_r9653.md`), and
the two cipher passages (f. 299r foot, 2 lines; f. 299v, 11 lines, which is what the "six-line head paragraph" of
f. 299r really is: its mirror bleed-through) read sign by sign with Tomokiyo's 1522 key (`key_codes.tsv`, `alpha.py`)
and the values settled in this pass. No contemporary decipherment is bound with the letter (f. 300r is blank; f. 300v
carries a second cipher copy of the same letter, seen only as bleed-through; R9654, ff. 301-302, has no images on
DECODE). Not in CSP Spain 2.

Conventions: plain = carried by the clear text or by the figures; `[?word]` partly carried (a sense-only code value or a
spelled word that needs a look-alike sign); `[word]` supplied; `[…]` unread; `[…xug]` an open code group. Spelling as
written, abbreviations expanded only where the clear text abbreviates.

## Reading

Sacra cesarea y catholica magestad. A xiij del presente fue la postrera que escreui a vuestra magestad y dixe las
nueuas de Rodas que aqui hauia dicho vn patron de vn nauio; despues [vinie]ron cartas y los d'esta republica me
embiaron vn sumario, cuyo traslado sera con esta. Esta manyana han houido otras cartas y son de Candia de su general
de xx del passado, y las tenia el de Rodas de x del mismo. Han me dicho me embiarian tambien vn otro sumario de las
nueuas que tienen; si lo hizieren a tiempo que pueda yr con esta, yra; sino, embiarlo he a vuestra magestad con otro.
Lo que dizen es que hasta x de octubre hauian dado los turquos cinco conbates muy rezios a Rodas por diversos lugares,
y baterias, y por debaxo de tierra por las minas y por debaxo de la agua, y siempre los hauian rebotado y muerto gran
numero dellos; dizen xx mil. Pero vn secretario de la Señoria me ha dicho a mi que despues que el turquo esta sobre
Rodas se le han muerto cinquenta mil hombres en las batallas y de dolencia; su armada de mar estaua muy mal en horden,
y algunos hauisos hai que la persona del turquo se ha retirado y passado en tierra firme. Cartas de particulares no se
dan, y de mi opinion […] tienen ahun mejores nueuas de las que publican. Dizen que los de Rodas esperan socorro con
desseo, y que si les llegasen mil infantes ternian por muy cierta la victoria. No hai duda sino que ahora hauria buena
disposicion de hazer muy gran danyo al turquo y a su armada.

[?Este] embaxador y ahun la señoria tienen cartas de Francia de xxvi y xxvii del passado de [?Sangerman]; alli estava
el rey de Francia […]. [?Toda]via [?este] embaxador de venir franceses en [?Italia], y dize que passando los ingleses a
su [?tierra] se perdieron dos naos dellos en la […xug], y los otros dieron a traves en Bretanya, y que han se ydo […nu]
alli. Nuevas sin fundamento y de las mentiras que […zi] n publica[…].

De Geronimo [?Adorno] lo que se es, que me [?escrive] el señor [?protonotario] en carta de […] […lud] que el dia siguiente
[…qef] espera[…] alli, y que se […] detenido tanto por espe[…]ra. Llegase en […sob] don Ioan Manuel, el qual pen[…] los
[…ca] alli en […sob].

Nuestro señor la imperial vida y estado de vuestra magestad guarde con el cumplimiento de la monarchia. De Venecia a xx
de noviembre de DXXII. De vuestra magestad cesarea y catholica humillimo siervo y vassallo que sus imperiales pies y
manos beso. Alonso Sanchez.

## Notes

- **The cipher, sentence by sentence.** Foot of f. 299r: *este embaxador y ahun la señoria tienen cartas de Francia de
  xxvi y xxvii del passado* is carried group for group (`ta`+t+e, `vam vuc`+r, `zid`, `rug gub`+i+a, t+i+e+n+`vog`,
  `yeh`+s `xig tom xig cef` y `cif xel mog vuc`); *Sangerman* is spelled across the page turn (s-a-n-g-e-r / m-a-n; the
  sixth sign is an 8-shaped sign read r). f. 299v: *dize que passando los ingleses a su tierra se perdieron dos naos
  dellos … y los otros dieron a traves en Bretanya* and *don Ioan Manuel* (do+n I-o-a-n M-a-n-u+`veg`) are spelled
  sign by sign with codes used for syllables (`mog`+n+`vuc` passando, i-n-g-l-e+`gad`+s ingleses, `xig`+t-e+`nef`+`vuc`
  detenido, `geg`+g-u-i+`vog`+t-e siguiente), as R9605 showed.
- *Toda-via* = `fef` + v-i-a; `fef` is not in Tomokiyo's table and sits between `faf` todo and `fug` tres, so *toda* is
  the slot-and-sense value (flagged). `ref` = *Italia* the same way (between `rec` Inglaterra and `rof` justa?).
  `zub` = *Adorno* (first slot of the z-block, before `zid` a(h)un): Girolamo Adorno, who joined Sánchez at Venice that
  winter (CSP Spain 2 no. 515, "Adorno and Sánchez"); sense-only, flagged.
- *señor [?protonotario]*: spelled p-r-o-t-n-r-o, read as an abbreviation; who is meant is not settled.
- `feb` = *tanto* from R9635's contemporary decipherment (f. 22r, found in this batch), which holds here (*detenido tanto
  por espe[…]ra*).
- `tac` = *escrive* (entered 20 Dec 2026 from R9651's clear copy of a sentence of R9655, `dec2026/README.md` section 6)
  builds l. 8, *que me escrive el señor [?protonotario]*; marked `[?escrive]` because the value is not covered by the
  held-out test and three of its five places in R9607 (66r.12, 67r.05, 67r.14) do not build with it. The second
  paragraph still does not build sentences, so R9653 stays decoded, not read.
- Open: `xug`, `zi`, `lud`, `qef`, `sob`, `ca`, `nu`+s, the run b-r-a-v-s-a after *el rey de Francia*,
  the two signs at the right edge of f. 299v l. 8 (`çi xe`), the stain at the end of l. 9, the word after *de mi
  opinion* in the clear (ink bleed).
