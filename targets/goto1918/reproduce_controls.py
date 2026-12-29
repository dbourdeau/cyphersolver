"""Pure-stdlib reproducible controls for goto1918 (#7140). Flags: --verify, --full, --out-json PATH."""
import argparse
import base64
import collections
import json
import math
import pathlib
import random
import re
import sys
import lzma
ALPHA = "abcdefghijklmnopqrstuvwxyz"
A2I={c:i for i,c in enumerate(ALPHA)}
VOWELS_5 = set("aeiou")
VOWELS_6 = set("aeiouy")
DOUBTFUL_TOKENS = {"bocazasyeyi", "akotulbaod", "roviaxiliw", "bylotuutra"}
B13080295100_4 = ["kyiknoushi", "igoudeopta", "olyegyxais", "rudikyomee"]
Y1919_G = ("berimacaem puupemceda yotomatoma naugdyikna detogoisuf kemaettoik ovajneisuv upuemiegto yuxomakuar maulonedzy upoymapalo tiirgoetsu miabikuexo yuwakydape ugantoemkn otdecatude arpulivuzy siufovetur etdaseozyo fyiskunaug toemkunauf ovucdexiuw ofzuevozne zuununigro ogupolerze upotulizto gocaotdeca tydearkuli kulokutoda kufexedeis reoziyanow xedeozneoy maeljazyab upuggeyoty deofkuchfa heuptosuog suetkyyoiy gozyfuirum ikxetoempu upkewuetaw yootoeyoup upbupeliik etyuwaupow mimukukyek lepeokoyma pyokmoemis ikmozetoda mietweowpu sizysizyog izuykuyaoz peugannaku wudeogliup culiikku ugofdaewty nenakyiyem maumtonego").split()
SATORU_8=[
 "bianodojus", "feajubegol", "ubilodmeiy", "byesubilas",
 "urubelgina", "ijebewsaew", "tewiokodme", "akotelkaod",
]
P11_GROUPS=[
 "obdada",
 "onutsiegnu", "urdisygezo", "uolupruba",
 "lytinineij", "bosoolujoi", "urozododuj",
 "yepaewilnu", "ubuhiliwhy", "kalauysool",
 "upmoubopwy", "bokoilubgo", "yeewlyfywi",
 "pobaizijok", "armyododuj", "akpapaewil",
 "akokyekaew", "nuurnyileg", "xufylysuel",
 "xiiyayasow", "owzimonytu", "ononiwewen",
 "ajojodny",
]
P28_SEGS=[
 ("pre_285",      (0, 3),    "ハルビンソウリヨウジハツホンダイジンアテライデンダイ"),
 ("285_anchor",   (3, 6),    "285"),
 ("285_to_117_1", (6, 30),   "ゴウニテゴシヨウチノトホリドウソウリヨウジニオイテモダイタイホンダイジンハツハルビンアテデンポウダイ"),
 ("117_1_anchor", (30, 33),  "117"),
 ("117_1_to_2",   (33, 70),  "ゴウノホウシンニイゾンナキモヨウニツキドウソウリヨウジライデンマツダンイケンノシダイハアルモヤハリミギオウデンダイ"),
 ("117_2_anchor", (70, 73),  "117"),
 ("post_117_2",   (73, 112), "ゴウトウホウホウシントホリノシユシニテレンゴウガワダイヒヨウシヤトシヨウギヲススメラレサシツカエナシミギサンコウノタメハルビンヘテンデンアリタシ"),
]
P28_KANA = "".join(s[2] for s in P28_SEGS)
YARDLEY_JA={
 "wi": "a", "ub": "i", "po": "ru", "mo": "ra", "il": "n", "re": "do",
 "os": "ku", "ok": "ri", "bo": "tsu", "as": "o", "fy": "wa",
 "ba": "mo", "ly": "dai",
}
YARDLEY_KANA_STRICT={
 "wi": ["ア"], "ub": ["イ"], "po": ["ル"], "mo": ["ラ"], "il": ["ン"],
 "re": ["ド"], "os": ["ク"], "ok": ["リ"], "bo": ["ツ"], "as": ["オ"],
 "fy": ["ワ", "ハ"], "ba": ["モ"], "ly": ["ダイ"],
}
YARDLEY_KANA = {**YARDLEY_KANA_STRICT, "as": ["オ", "ヲ"]}
SYDNEY_1916 = {"on": "2", "ut": "8"}
STRIDE_NUM_INFERRED = {"oy": "3", "ra": "4"}
SYD_G2 = ["ot", "od", "an", "od", "ue"]
DIGIT_WINS={
 "0": {"mu","my","na","ne","ni","wo","wu","wy","xa","xe"},
 "3": {"ou","ov","ow","ox","oy","oz","pa","pe"},
 "4": {"pu","py","ra","re","ri"},
 "6": {"ti","to","tu","ty","ua","ub","uc"},
 "9": {"va","ve","vi","vo","vu","vy"},
}
FIXED_ALL={**YARDLEY_JA,**SYDNEY_1916}
FIXED_TIER12={
 **FIXED_ALL,
 "od": "1", "si": "5", "uj": "7",
 "ew": "shi", "ye": "no", "nu": "ni", "iz": "ya", "ij": "ha", "iw": "na",
 "ur": "te", "ny": "re", "ow": "su", "ay": "gi", "zi": "me",
 "el": "shiya", "go": "ken", "xu": "ga", "eg": "gou", "pa": "hou", "ak": "tou",
}
FIXED_4D = {**FIXED_TIER12, "ol": "riyo", "ka": "shiyu", "wy": "ma"}
PROPOSED_REPEATS={
 **YARDLEY_KANA,
 "eg": ["ゴウ"], "nu": ["ニ"], "ur": ["テ", "デ"], "ew": ["シ"],
 "ye": ["ノ"], "pa": ["ホウ"], "ak": ["トウ", "トホ"],
 "ny": ["レ"], "iw": ["ナ"], "ij": ["ハ"], "ok": ["リ"],
 "ow": ["ス"],
}
GOJUON = "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヰヱヲン"
IROHA  = "イロハニホヘトチリヌルヲワカヨタレソツネナラムウヰノオクヤマケフコエテアサキユメミシヱヒモセスン"
DAKUTEN_BASE={
 "ガ":"カ","ギ":"キ","グ":"ク","ゲ":"ケ","ゴ":"コ","ザ":"サ","ジ":"シ","ズ":"ス","ゼ":"セ","ゾ":"ソ",
 "ダ":"タ","ヂ":"チ","ヅ":"ツ","デ":"テ","ド":"ト","バ":"ハ","ビ":"ヒ","ブ":"フ","ベ":"ヘ","ボ":"ホ",
}
SINGLE_HIGH={
 "wi": "ア", "ub": "イ", "po": "ル", "mo": "ラ", "il": "ン",
 "re": "ド", "os": "ク", "ok": "リ", "bo": "ツ", "as": "オ",
 "fy": "ワ", "ba": "モ",
}
SINGLE_EXT={
 **SINGLE_HIGH,
 "ew": "シ", "ye": "ノ", "nu": "ニ", "ur": "テ", "ny": "レ",
 "iz": "ヤ", "ij": "ハ", "uh": "ゾ", "ko": "ダ", "xu": "ガ",
 "iw": "ナ", "ay": "ギ", "zi": "メ", "ow": "ス",
}
TIER2_SIBLING_GLOSS={
 "od": "1", "uj": "7", "si": "5",
 "ew": "shi", "ye": "no", "nu": "ni", "pa": "hou", "ak": "tou/toho",
 "iz": "ya", "ij": "ha", "ar": "migi", "my": "oudendai", "ny": "re?",
 "eg": "gou?", "ur": "te?", "iw": "na", "ka": "shu?", "ol": "riyo?",
 "so": "sou?", "el": "shiya", "wy": "ma?", "go": "ken",
 "xu": "ga", "op": "den?",
 "ay": "gi", "zi": "me", "ow": "su", "su": "hiyou", "xi": "to", "iy": "shiyou",
 "aj": "p11#108", "oj": "p11#109", "en": "p11#107", "tu": "p11#102",
}
LM_BLOB = (
"{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;PX{MSX}@;h=`{nfH%73LCbrTDy*~<Clrk-zE(j3OhSP#2|RTHkamB)Q?O0?`j|fqpR{4ZG&ZrAVLRdOI~Oyz!`~2~AtRhc_<Xo>FMv6GjHWOS0#U|9obFaMqLCJLsTifads}rp5dfQC=+3shj_EW@_tpM2(1D?U@Dk?T8EQ8-ti9wX;07dD;77H-Z`dU*)uOoPs6Bmk$FFE*RI^Zz6_3azKc<#OT~>>L>GQ3jCd9^<%~O)c+<o>ZcQ4!|$6gS_z=T-T{0|pDL2)#P)RDY?zR6}g8OPF84~mT0ztsTXCJ*9F+CAHJ@kIDhds9tk%8Q~dFN6}>k|*toIN3MWr^`xYoQW-KmZ_GIm8HXn538`1%kZp+E)$wEtK3{@ifTW1+JdL;nHj}D(r&6~+1KhtdV~-Y{VE+QEO8u`DF-r;_YA^uzqbt%d1BX~9~4pV(WVQLaLm<m#s)1;jgN}h;Lm$l(maq%Wuldm{`fXdKn5`zsG*J7WLe=1a}=*>TaYvE6`tJ%+0BEM%oW5<DZ9b?_8ys{0)Jszd30Jzr(r|+Xd~r=y@zEYNm@%FX)*LzLT-kC{4O!Xm6_=#j49Y`jSul!gy;dJ!M4#_b?T#T%A1XgT)Na?8S}Z0-RAiwF^ZeuUzcqz6kqaS765@ZPJL*sXZ`rx@!WAz<EFO2D%-6;_kxAKehh(5$|pLIlh}8SVVr3>e2EUsd~4upUrDi{!)|+X3vUqwPb@5R9@p4yBhLFLW;NS%$YDWzL&37&Drm~)zW}vKn3;Fh%-etDfhP>LSm{!D#{Bb<jN3ts0`Cn)@HJIL%{G!nGDEj7M{-k-^}`vJPIxj3m=pm`3Wn{Jg<F}6zj9Cn-hdl1D-QO%+VCYoF{4txSFU!}"
"Q8wRijegTeF#l&)<@XWrzKtrux8eF*F0l60F2~F@c`7tvsZ5xa24VEQKUFLrY-OjYnh?zxfOd<$&^y}*Q!hdo2*kE8oCFFSvIM_wtbW#CJzXn3p1%NYM@5c}dIs~a;Prf5@U+uEcitAnS<-nF890ZRS^8zbP9>Fg3*4-pO2#rSSEQEN&uEw`^=+t%>|l~dml#$x`kB-+z5KOup5y-~UVRjn-yfoGLN+xJD!YVRX=@MRFPJ$KT}VrYh<TFwG<xzXpvpp8Yr3N$9Qv@M#JQsoRL2rB`WUkEo=eB5LUmjP4>^e7RmKb8%295l@rDM`F?TJq*jQ|kv<=PfdKX_&Fo8Yzw*9ww?GrJZtBWcdS)b|gM{#3HWymT7v_DSCId{~p#0hu#0q1#%;KA}RX$?x2g}}s$#xyk=m5C`LcdheQt-U=LngkaFM7O&N#L2(hq)6|dgj9hF)}kI_uA2DQY40WOfxDeSl?6^eZ42kL6zUj=BZSz<qy0s!>j8L+cz_~mPppaOBCLyyWM${x`;zK7n8Iai^oHyQVs=Ha-EIfe0o_^504kRyf-|Jf?wzh(vN(STS42-r+k%5F%*f9<53H8wd`u2z$8xRkk6==L6wOOx!`u@_7<3A9Z_Bd(zzmPY4$1H1+0@K6m)uwGJlKFwvdz2DhfdM|3>;T#aV2*b3KAm&00rqf&k^e`(P{elu$ms=hbr|jDOvS)NA*~35(=id^4;6o#G$l#TBcavJZfFALg5km7*y+44cb`P4}v$=l$hDaLVSx%p-2`$LSx+Gq+xe@{ERY@D+@lPI2Npg+K4hj{1Tmug6BM@7OW0DLmF@)%>3d;=yZbNt&1%oqS`<zl~#sKycwqf^PflWEv|0I2bzZJa7a9MEsA<;)w)M+9l_5wp*N24g$0!3d6$xJ"
"JQP{me*g%YW_<W?L1ViXWca58WLB!C=sD<^3Cm393XOred@X6!IYK)by{4W1$ikjJw!{vN)lkx&p6^QYK7Tv{q;0gWmuqOz6n`F9c|qW{_Mi9+r`H){8;lp@!k(Fs1JZtt83awK#(UW+U#uMmYlkf+zW1LZS)Y;ab2Z<`Eqm@hh-6%nlD$gIWw7hKb2Nf}Vq~s$Jk%L-QLf#QXZq0`SZv07j3lkN0unS`<7beYonk9kg5#?W6fXj(HOZ-?yneXLJ$l#rI292u;3Q5rW63fL4v0nQ0QB0Aaf`rK?t^Sg6McM`t{{#wJFFK&KvX2Y`9DeMvnmP0-rxoBgsa#cET`V5UkT4ZH|#$`pM1(k^3r7KZxk5#W>tjDpHJR@(kH3l2l><8^|4f)JX2^$ZR>$KxvW#xp(0dXuv<Hc6?d1hwswroiW=q87c(ufr)R_#K!j?~EbO}w2pMN{#pK=1=r$;q6*O^m{%^fF|2Fm(2nV>jZHTDNsnBkeqBGz0@(GPm90lrEDWHvn)%*XW?e}3fSYHFnG-DGzVJd&G1s1*!e4hsol#L9Am%$+QXiWDB$jId(&|Xt3`@-%$80EIkp#2{r^LtJQGHe^si%xYL$*J8D+i|7Ki+E>z@w-MD$3z7q!YbZr@}GpzJ%PRX=tynt@Ci3p%_XP*lk~kD!2#WETTkVdA3`pOXETBt3eu&@w|G{)lH>~5p~FwIqr-;D=kAYV_LmWKRh?F)N2t5`EaCM4!0F2AT0JJ-1#{Re{s?w8o={fBih1<uK7a|#&ULKuUR3K`qQm;u{~?fzJ(1m>jn&(Q9)BR86!1T-@WN@&*T~aL8;gOX923aiYeY8DS1)lwYM50})B4WR9vb@1ns2U0tEQ&V^rCZG41|pwfi^a5I1RTYR9tbKx{P4Or3&9m"
"{1kORZrPt((2_t2%v%)EsfgIx%K~S#L&<GUOp7(j2J!Fx4uu1?=RB34t4e##z#R1AD$ZiNx;T0St3+!`I0UaD1>bY^Ci+Gk?Rb@12U#xAGKL5zrWO{W_%%y`g7jYmH?;lGShN6>w}k#K0|5V@{$PH#VIw3EI6A6ox}n}^J3Z6s$HYh{7fS%9J{o%(;RSu!qd+;U6fG(BlxUc3zy%uQJnoF<Gt2>&Ujis9D219!1&NAiwxMr?vtiu>)Q1U9eJ~%mn9PU4wW(L7B3*yNBahy<2z8oZ?2@AK{j&Y`dF`DNT(b)EKT$YImg7}<ie+X^XeXb5N#dOLB#4RuqelvAu3O!37suT6(}#UF4G}9vVpEalOq13^zbJp`@ob17gk3rh%MU&g>rMhpOO%$5=er%botq?(GJh>|K<fZ~ao%>YhR~D^j<`!OJl8<!&hP>)<>H-LJY4c<@wP@5@1l(vVNL+9N$YH5F}cgu@mJX6K!Pv$N_2Wq2V?e#9qxpd7Pc4_!I7c($-#jv=`0mr(t{2)yM&WA)KC~g3LJ&B`=MS|>7*STNt}!w8*R~EOpqqX;r~io6-v(5+EeX>4`YI;vrNiih?GusP#qW?H52!n2GChK-D2mo&O}&N-Z;wP{)YR|!bPi<-pYR*Rwoh5-(P`r#&b6kU_!3ZjJ~!snmD{Ml&;7MwsjQn|Hr;DIv@$Q=3*NTi=%KXL$r4+m;EG1YL{-{(QzNXr0ef3qj58$?w%5ekLPC$qF0Y_zkS#KV<%{LsrM+qRcrWBLZF=||1i>LfH$iKGwY(@xPitu2mG#@qKnG{C4Nu9_*QWKa!)0}j@0x_b6qG$3V&3V#@zPD5e>ASe7#*PquFhYWX$XQuNyz7!_$!iwZXSHIpIBtoLTRv98UHH1y-CmL_+0C|9vTt"
"m*9~-6I?E=`VuLEPg0ZEPJGj&kjs|pRR#A@qXGMHLvw>h1qM}ts(y*aP!~kIP0iw=;HR^w=Nfa+0+^gDxlVqI4361HipXYmPVK(CI*OH`YxzlA(?sGrUnuxqDA#F6o4hw90N!O~9$0^_DgmbCQ53RrU{`Jbk|@0n#LkzFo(<8GG}8^IqN4wYWKC~$568{(LYpd)qVYtIIeTvF+>^_%eqee4b-CF9q(0UG15*>*kg!aBIHXidXl+X2JTv|!x@<6((RhVn0zyug(B4Nry1-cu|I-LGT^EipE~d8GK#g3oX3>E(Dxs=lh#1Wt2iC7+4oXP5h!aK_hGQV*h+F{pwqd~#LD-f>YsT6ztF5|!IUx+^gZ9zozpc9vE1hhED`}0;*%~lxhRgQODQ0cx;g8}E?j-BXwkUAwWDD;;4_Yler<ondcPM2iw<=D)oKLRKeQuqJ)8A->df8HGtbcLT8)K*s*F#0`woUBd9B{Q^8@MjcTAkJsv>}C=2xI=-S72c%KaT=fzoQ{k;GI7a1zSF6Q~10QSHps<!Rb;p#^<}hcC0>sqwpq4%w}P>&>pF!2=&S%<3Q)qWy&8v{sQZfjBNKbE6KxgGLT)iyEG21c@Lck9*o2@_&sG;D3af1lJ=68t8O@Bn+GVyHf8*HxkuFI5H;Zw^4?;KrtE*;<ThY)<o8alPO+E(FH-YZD}@>{s!4Kq&1~nfDJh-!>xERdfaT<YMVBZSpQ$65TwwvIWr7S$`D4n($erb6X5_FhXI8aSSfglM9n=+6H|yP#X;Y(94+r0c1%+21J&zLJXF@sqBnja^6FYdUh%Uk6aPo~DXP8B_S>1NjU96#Tv?DuGkLO9x3{D6;8`RVb=QMC4kAWZ76eOSEeGVI|B+CK4Rp01=B(6{c1;Y_1U!jJLz#Dsp"
"`H{{S?G=3tCn{#ZM*cMDqnCM2TibfMr9XXDFD4Ok!DlGDF;h`z?B-L-GcO`4eG34dBpfnurdxt`mq#puk?%fg#K3a*L&r7jZbt90hlilYhy)!@*&8)%B?_+b;dos|XWiyY-ORTL{$WCP3VYz3PI<H7^vWs8>cy}WwPYjA#h|x5LCupg_z`lJ@a*85;v)6{*)VUY$5%t3rzEG9&7LJWHl!X+nZXBmYqC6jWq}}m!WKkRkIQU5hXMbktGLqwJrHYQIWD;=7S==0qot+*x@sn^GM+?$GC)w#b=rNoo&sV$ps(cj!sj{wf!}OAN7M|cMT=~AO?=<5=|>_n!`JhWZ%GavK1W+e^>*>FYNjjI=Z}7t+RYJNBVJI%_Of(91o#h(X2F6Jve*v5?v`yr<^Ss{?4In5E3vb`?0!E-+CtIH%ffFN0xqBl3rF7T$Ruxn>0;X5IC?e|@-ri1W6WTXKMFzK=r-NenOLq8%^172W-w}tHU7yg&_gI4E3nu5I|5v*TXS^f?_vSFRp*nIg2ts#KTGf4({YTR+q+0^Bqu1&EKC7F!<JUF5XwOu*-S*2ypnn$nbXAVF6IvqjnEd5+FcgU4<z+*0y>e$j?7|78+M^!d^ExJrUt5GP^@kmsY}Q4)QB}S60%ld1;<MZT3C?R2+l-~tAD^X+mjlj&iKPO^yHqNaXvt=$|jQIwBF^k8MesuY9y4RIv^Jcx~#ugbVjp+j`S#%mi;j#jPL)<|DFwHa}0f;P!TZYyE4?(+?`Qtlr7QH@H-aHlG^8l=W}Q5zF$HqMnPAFk6yKY6v1rc6bB?mSSD3t$~5V}bKLgo=|iphF-ewtt<Zb4%~`ztU*u~>Yf{r1tk?Jda4V?03ociQHGmvn3Xs{uykG7eaqP;%uOkEJ{Gs*|l_zv*5FEHl"
"1!0FBDGjeV?bCgU`xaS#ButLgn)ey7OKO+^g2WWUPjWVVUQdmEX+e?x-$#MH<`hY$D6oWcI#IVNE3o6sBQJBrU*w&mP{5vbY`I3=PL&(VS`H=nh&SDZ7~{(z%+Y{JtifWE6j|8BijXPhiC*0&PtJ-ndy#N~c%8T}PisNn&D@a;QQ$^|2i#9P4_217Sgt)#swP0XnDATMdt0swtQF|lh5gM0)V|db2O*w*2c{V`tiCqqEE<qH+Wz3AEMJJOn5}GyBijD%p{)8O>U|kE*bUWABqD^hRzFW3pry;CjJu`PphD84TD`4`ZAW94ar<q#AC14zJ9mq&axEr&D4LaaRjPfbBN({p{0oP)J2L(HCt>q8d_CR@P8aJ6T33LRs&TG3`PHg&cZXAnxYe9(`%C%n3FT8<X3_CoPuC;x@#V;VNE$O$Aoj}t`OemFlFQ@>W>(d;el>1V{?mqXE)HFF$zB~EpdWG65gG@Kq!-*E@Sr~5lHX9f{(2yyNwX4ypcW1<Z~3mW*$*+wuL=XOFf#f>!lfK^_-zvbohotv<}&6xrE}|o8Cz_;R!=JD-&H@|cmi<*bDJ=k_>!30N9{8r_-=t5Qwh9k;TFdE-Z%2d%cQN_HD=J}zSjR~h(kh9WPx3o07oQbbtyBCM5*B^LLy6&7R>tv#Q|F!5G|55#p-`$kGdtcWI<dF<#iY~du}*!A@S9uvzqF?TcaWg@aI|o2!CntGm|((WMK0l8O2Cn39A;8Xk*@@n)>ES3c&YwF@LX5J3QByCv!2l_9YB{R&6wKW2Kr=>?WnQv&Js|JS&{KIx*LTkO9I(I9(2LP!3NJT614OL!IzRe1RU4f_S`V7A!H`??eUl(*GA_;S;PHR%gW=@0-toqZ|S|^fS_+1igmmQ1W{XVxXUXLkn{~*{?sP"
"(CZM=*xGrE3OpkQH(Uun;eDbbd(hj}3=VEgJ3xX}M<id^g?(XAu??KsT?kY^`S7C8GT7Av2+`%^wiufkzBjD4x_9m27i$C)_Asz7S9HdZ!{-?N3&}*4Wd&I)`=PZuw&7v_<+D`z)LvUp|5Yn)6oN|@#-XuPSx3=S+=!EShC+Gbqeyy_T8^-T=;g=@`*Qon&M&2=kFL&lNk@D4u`PY@rJEU3{N0M0{*zlTq2fm?3w6?QhE;8~kpOrnDsH56Nfiss?~dxT2y+NJNGsduav1W&@nfju)%&^A+?!cQdJt+8Gnf;uLys-gNcDEzW!%8!%rBfPjA4Pt0}*H6<!b%$ZN5{H*HaN!q+JubWE}S8{FfTvM{NVrn9PP0eUV;y{Ol0TAnrA2b@h}pf4wcSNpOp=p*}#;RkAY%Q1N|z-?7u-QQSaqgN5Td9VLd6W(JxLcA7Rj#Z9tBg08+(n)qndTaf==c=AR;)v<3FupHc|c<BDgDt{y^@D=K)p*#yaR>q^r6o8jP!g;DQ`0fpW8uwprO)?YB(`#adXSqV3n1vQF*Vnzt!H6&(zxf7C4mxW{@JP4Xn)VBF8(}Kjn+IAb<o<_G@4kX*3o7p(B;*h2s$8+8+l|nQPVi<o2{<l%60q=dW@<~VI*D0dYN6^k{NiW9Jpr8;pZfQ_F)!Bc@B6HFMacvDnoN(}oDw7#&M`PF(j?B^>s&V6$T~|}Hb#nw*Ja$}PC%n;-w|mbQo4e6l_&@TK6f<1tbIej{P@Y{a>NIKs<dO%ilkA@T@4<uHF%XktZE6D!&k$yVAxb@eq6vGcgeBgSlltJ9N%^x=JVWn##mwbKrKCHTU^~fx^nYbf+mRloy;-p3S+^DFb}3AefE#w^~E}PwwTl=5l=@+>%j?Y_qIPCyZk56$J}LPG08ne"
"(g#u%LI=dtR#qattbzb`x6KOSutMt&;qAiP50dr2u_ga#Q=*nR9U?o_Af%LNa<5RhrAmm1x#UT7n(uvdES8wJ9K0O%pCxRndsgzQ>AfNOjh^Bt3~I~<t1LHr8|U+Ex9%0f2tL>0W}Ow+aTVwQh!bWA)?n%g&&@@M&N!h@#Tq&NxK4M=vO>Su2JfDpNG>}7ouTl)UYKC3A2b{11W9rAy14I{k9}JLS*7>vRe<}ygV0mePn4`TQVb(Ga|155xpLX)+L!W5$?ng>G1gAPYE!wJ0+W#R($BIDbJkcg2Q&AF$lhdr8-0sK;Bq)ia?0gYI`)>8k*0pPMVkJ7kX+tgn;_}3;JxeZMiy5=B&f3me`GRC5*xyIj9T>3yw>XFtgUJaj$?7(vHE3sr_j+NrGDk}HxRf9wD_Jr2Vg`0h2Fm@_c|vt?C3aiwL|>wR{J3JYhce<>zLzwqZ<)lmYQ32B%o^k%X(yTS^$X~%EMqb9;pDp+37zq2$@@7y4+3?l=nDT6zQF*$r8HY&X&jBda2XCfk1D}C>byNzuG84)Q+V`p0*?1>SdE_5DfQY(<%7F5$T-EwjjGK#PTlT%}3%nO3v8=Tb%6L>H8f}m`!FZFx|ei$O_~%yp*=ft!@?e9WzR6GB;yL9b@Ti`Zo*~&A2W%m*+ckhR|5gl@b(P>Ld&Fij-!<Lr$42ca^45?&`r7gUj<9V=k<tMCSz#?yj~laH_#S^*b6MjPg=j{905Hm)g(VcxP`p-nP-~A94<o)l%XHmdcE==)v#PU0Lo&PhetLL%1Q0EY8{a&^^fgXs#fXE=Y_R_utNM{eJ#C@>3$YFWnOLmI*&S7m+@k8!HJd(Vs9hgt@SPcT_m>gL%BKVYUdPxis_fM~t5bnj3pAj2Ea+PdKE{g1jg>5c4u`up9P|"
"ct~Ii_ULIv1FA@BJKwaY6>XRQmSS!E30H=|R_PJQ|45*xwOth~LWOZEc1{u?3_nrsJ$M%{EQ=#9mYSRmy=$!XEd*b=AEiYrLAE<dub`Uo)oryVWW3E>mdx1GIZ;4UPlne|lHMr!uh=`S;Nr(2z`ex21yXCcopZvn3MkpUjjTx85CtEtx8TS9-oNadjt|>RnFH<%;$bC{@I@VrcMa9Uj4$Ozr%o5@Ti!H!d7Oa^S^D$VPBsx<s>^D${5AKIa<rm$<3T7UwTpTmodM1!b?-vr%eQe`e$5(niG-Rf6YrBsV89}C$#gf!2<x!(gT$T~eVTiEHxlR{dZ<ne7Q=Sb8TN?YzHdo#w__?qs~f`+BLpkWib-uk3^I7WK;9I-as#kP5)~t0bh(Kf&uGC*;E@}7xo^Tb8&)l`7Z)|(7)Kb7K_;l$*8WRkBgb;YmEks$>JXnS#)$AwMxmu->H1qD8I9>2j*1hE1J+owDvICP(hY&;$CJ-H-zCGov@}CQy+n(3&rtE|$E*up$q>|TElqjUTM>6?+gRe|k#{NbUpagv)Qk&e_L8svZliW$s&jCoja@pr5Q)%ld#|asVx>0}|2=~ABD8BAVqQvI8x+EvOWd6uR82o8;_EfUxS5~IlKZ}qxtxho^rep`21LMJ#IU-uSwVwLTr2&W<fqq-Hi!q_(2|_=ctbydWxgcs-{XB;KN3(w+SQ#+hYnxHhBprqIX7p#Fb!bBNSBPjUkQOo2J1|(Ceely#J?p&Da;|UUx*36$XhKesC;p<75nr*0Z#cZbd~KlJIR`XtSI*6!x7)2NH20SObHxNy3W5D>3sv)rC4#xE~0Ma^h%2rm%0Q%u$InZ53jAQ@!g&?|D8ePy?yg+oUgw4wYosG(|?SJwHkVgCK<Da{?$``XyyJ*7bvX_"
"Ui!L|P#|C!4W6$*WOw2fhCwxV@S}SdA1sRtbit2Kdo`hH<066jHT;3f|C*dYigFt1mLo*=T{NstS}Jaf_nrN^4qWNet+r)4kKsE?5+jsqFC0CfY_Odl8xMP%`{>~1YgZPP4h|e3Q+?rZ7sLFW|M)Uk=`93mRnSi4%L>Koh8P(77V>b&FYY%Xg=SNY1D<&u`Hkq0n_ieOrpaH63gpz!rp}sE5b<+2JoQ<A7&$^D+hJ>l?HNx{j6+(+sww#-puqm0@OEm5K7pkJdBC0RsxYfP?Tp|mZtd?)#~4tWU65&~mErxk;}un4DLuPw%iY(LwIE(=&bj!oMHxQ+pKS)M@8*bgy`#EZh+?Q&%T0$Jz(3|~NOD5t#nHrpRfm;u{ytceEkQK(MRA%5dQQYwEL#FZ@k@2HY!Mz8+X(dSnlX9C;SePQOKH03mXXiREb4&}P2xM`*H7QpxZ);7*caZT!abO;M6DO@>w_y5`Q7&9B9;6=G}Dl<`$V%~%?CV2xPSuqwuX56h^Uf1w<0)Vl^sPch0?eVdXw+ssnuJaw%UX{Qi4EDJu5HYIF_b3jrI#Y{~opKC$F5N0V!xIIAFzEJjYPpm&aG>xngeS_b5G3qA)U*w5{EYzL5KtpTes_202D*<cTZ#7$7$oqr<8yx&K2+qeB?4d#vPX@5!Iw@_y_2AlWTK+Y_?Na3)Azfidz&<D>G%pYNspE+ik>9eG@Au8el^4JVH|VikZksomj`@37)pTSNpvP3dMqM=TqF{x)&v`6Zb~>=|}0Zv*lz!s<*7-)Qp3WNruSYhz?He4Va0B@iB`3C^2$-vguLz>m&QOCxIYJ8Wx{CXy7$q=^@N841}I<7F8Wl!sEF1PI1}cGO+(KbZl5WwuSq(W`^b@#I5=FUu;J<T77<@TqPMPDCb{"
"wD_6EV{^HYB???aKmQoT)(T|$IR%(}coFVIXq4N4P^L-<Yg%2t{(r{W%^}rJrJ`-WR$o+dBDX{yZUTP|PV^%D=_DM#R1f*^?{3u;rVFww=M!z?80THuEzDDJJM5U|T1PFkWKi@#!CS~M@eq^r>>cmE86ME*oUO|b>>>Av8K9nztY(Mq(KEhaiuYin$gfVE669uRIkU#S&OM6|J8%*4cbP*UPJ3bw0O9hNNr$YM7>+?9c-y>c7ZhAw+Tw$3!xRXB7hDg<GdcBIvbe}kN+GKVg^#BLjAG|>K;39Bm66$hRldhaBu~Ishj<FSL^?L=q*N<tDU^`7%@+rhb}bl!@$R3>H4&DYm`8I?)c);ob*{0_0$l<7P(1quULvni_3^MON~?a#1FHUto0ubf1ln3eb4Vp$Wg_wS2fh3?G`3{Tn!x9C$Zqp0T0C2s&6=AhXAtCm^L0*wqym%pYG3y*5Bd1tzPywUzXsZeikKqda@ST-*gS+EVCo_spdEtF@_#enTEKJ=qen+G{rg`9mbPha)Ab@aD&uhB&%R5GkEFv8Jz^Fqs-AlFN-_$u!rvU~9nq_xGAU&Fu`Yf&K=UV_Z>4$J6?D2M8)L>O3BEKwwniFt6m}Q(igWo3JyMsPeFBX#o)p1<0<uQ@9y*`!jCcmj(oJMW%#te1(7r{*1L4`|YON#qk5vqCEzFt9<SvYgt6juoze59#(+kba`jC!QO_c2~kt$uwJEApGJ3O_Af#xdZb3Q4i>}q1o9{#T)TFjMN@}Me2hjD`3=6u0@zbcl^!;guPI7!BPb6p5srwKl|FKW<m&S`*{a^OAdlh?6CyF)eWQ=95rZS~wpXATEiaQPloohv&(X*%q=O^$OAQVkN%#?s>#r=AEsl$J`4-ZxRvqz;DDmX+=-nC*8pX}7$r"
"oJP^KeXmQZZUHt&W{>D19@d$_tM7NKz?bfQKZo*#)6hI7nz<KMfci&LUMcMC+J&l2WhM^AjZ;)({>0O8B)j)0G3&4$T@|BPTsoU2nVPFzIT{#sU%oe<zgpN#EEQ0lQ(x-im35Ie#%`Nmu5ekq-1cjwp(V{^H`e*NjkeOXom3~+JpN-S%_+M`Q#3=#g3tqB5Vc1T9p@0uvMC+@aGA&i?c~ky^i*ezBeGcG+|#RUO)G(KEs}qWe!Ue_fp#mM7qswtNJQ0QNdfSKn3gBc!AaJkX^Z!{><Q^|0Ys_5S}v$ni`eb5tH4ma7+OGpWPkv)hnC~P3%7*TxmafLXWuzA{B>0Sk1pdCTDjd}EIi~bf4j#d9vrr2ZEP{7ztd;inaU;kTwhpkceK!rk&5>)7-p-d9d_{cbl+t;JEMD5KcrNqbL*D;YYd(bo<JKYU}=b(mi+G(RDT5@9Un&#^)uNAPgw=uS0egRP%aYBYCrx&35cIJ;wcs{){RY}Hc`P7rX)@4nAbB}o$`|;RDfhx3x3c)yq@Rg;i9sR;fy4ob{=!z`r%VM7Tvd$(#q&BMZoD<WM8kT6&3agfT8@K0S#!NQ;?J$_YY;-<&48-xx+{IyZloI)!aHHOb?UM(WMF!gJXJ#r45cP-^f*>7JE{`2mt_uL#2k82M&~D|Nqjk@9C%Y{O0|(omfQFyIFqw*0fXM6xs{2Z`XTpz?y8No>COGcRJyQIrKR7T^@ujaRUs04de1m9Vw6i2jK-#OP1!(6_eJ9ldbU;CghxrA*6q&O;DT3V;ODms%(N|{%ydE3BrMaw+nTl$&HS@eDz{6eI2vivXA@<bjEBq?D57PR%q!!cvOFW05KhSDcB>_%mw7b*Vm+Gv^~h5s}!SwLl(QtMzUllO>``c&|K!Mrkb-yLZ;<E"
"S{^4C_A|wA0O2UX7~IpzPD%doxVp$`3gI68HPB<rM8qwxYbT{|LQ7#VHTQBVdnU3f#<HmfC{h<y<WL8`r-k;)w`uLABpl-E2De!M3pnG(YX-cFP}r%SA59v3)STT)ty-nP@kwToYzBMim=_(bD<7gcdd1}so>taV-iZ0X#;fB%=i_GTq3b8~gpu$JWFW@>nf3)Q%76K&Weclu%Xyeijv<$et0DNaA3%!rgrItc*g=zjRvQtyQ<tWwP#s(mw_O><RG)nx5SQLn7OSr<nY^qv36h~ZvLGmCTUv*O3r51xJrlf_GithPCmhrL;WeN!fBkU-=w2TH8|H}$?rh*Dk!`oG4vJh|B9Ma!+pOQ!g(*I1${0WrKaGzK;f{%PO-o16f$ekB3$(fvlz#OkjzDhF`#|WWvDV7kd0BwkocP`P#P|rgb^v_tZfWcKCS=B7L%J|dM5)VFNj1MN)<<`*95p-z$~kEX$rIIQXvWX=j6z6Nb~S806j?lf$>H5h$fNY<D0o@%|5_WT2@|=1=M>QnElOdWZ-&m7M7yK6SJO@2ZwgV4M1!O<k-2jh!R&G1(3(BO|HcJQef<9oJ6}Db#o~{%BAm}{A8rdlADN;DH~6y;lhNj5=~s;kVwy^%uY=~EPQ9sG&A*4P2+}p<`4-Q{PWD6A*xV$=+rb_ZRHE-bvy}w{S*I9XMp@&?Oxhi=yUuu1&RT9DKdSd_PnJV}RGFA83?EOJi^EOShPh1-V)2CK1rn?BRd43R21!m>1*jj~|E%>L!$o?Zz8YMq%<I$bf_@rXIywgIF;k{z_b0AbeAusu=A)h=f(_(F&TTh>w)!<?(yO@O3G;Vn#5>r0Q3MWl9dENW<eg`|dK@OPOW^%l2QUsnkuSmB`&Qyp7)%(hDA0Ye-=6c<!F!1Nd>?uQ"
"M75_ML_^*(X@?fUig*t!`5eg&b3`lLszGPk9L{{G%ULZEP`5y!K>H*IDtxKRMFpk6*PdqEl|nOPT+c3^j&n7+6btik@-&azO!Kj^yX8rbO7o_?t$w6DoyCuwQ0~}HuQ3cEGQM0m4?H%&mBY8M<-uKcs&r`Uw0%CuNsTIMfFpBKAw#F5S>F$z*Nu~)1o1qn&R-}~lL_@tGc^941`afOhq)qFjukw~1TTGJBv7^4{S{&?5VB7iMU<!DP$n=t&^-?BTFgr#;5)1I29y}7laI`Q2pLe)7G&s@gyGn=L1GPA|DGeCqt8iWrmO&Br?f;$g~Qd%*e6Y%eUb*&O3sJsFh<7anER0gsn2j?q>N&cD~mXe0Jyss(K%9v0sb6KqB`~70z0+L9aqUl5g>U$Pc_}+u-q)eai_6vz=Ib4Tu(DGaiI6IEonF#7zc^OIMJd2E;5xw(thNjW<K(-PaWt2OxF{T+iUg{ks@P?#S-;u<VRe_{;7+v#7bRzV-ks^FQpGT5MNH!?!Jut0bvoU9NZ!g+H`0J$sCkeasP~i^*0=9X%qr5M!<z2*w?{NP|*0kxXMv|#b9ECJq%ABb&lSUbXo>VBBFUcm?4r_frOS7H62`MM^{BlvwSa0PNoa35bVm3o|SLCa&II#9hm2hqsg~v46x&coB`MLd>M}I9y_gF+l%fj@KiA`8vias7TNbbH<YKVO9dw_9IG`<>(VxdZe(s4_j&_o?m#UH2z~ed1!kzj3Sv_0FRRrMO+Y>v(`t&<W;FY%T#<zK!3Kmb$@yG4JRiZVGv;Hhs%lGhG!q7@&6_|km`{<sttC4x+=ds7R;n$#T*^4k90_FxBo};ZgnHv^T76Zfi_v?|AbpK}x!JNPD>IO7!ilO$L$~)kZO#S7jFo=8n%wQWnEeTP^SORN"
"GDRi-gP?*I<~2q-z<u?uTNu$s;VNSakvGC-2ot;DqRwXs0De-v5I=?Vm<rc3TX*P%&r#-iuyM8;%Quy(1#&Pa68SYF7s5%U2<1ZuN4{X-_mmplfR3@s#FV*@qAwdK-?@VLl)~m=7~CJ_Vg4WnFa&1$2Y{{8D#J*WUNLt4{c4{(*Jzx;DfY)Ir{HjwSafDQ3yt#HP8Ol>k;9g$!-D!!%y7ijG_euCxk2~u0rHOX(I4+51waYJ889hOc{%(83XZ`Hni+k*6JdSn<^E;LEqe|w)Mfm?w~Tb^Q637yL^;$!xYW0w%rg-hM;=~R@IHIiDYKqSkOf;&mhKqLjWpPb*d~RZ9%UX}x-PsOTIl$hQl#B7Y$Ac|FA{tu(E$sEuv>n7{ald7B2eYw)+BZGp;^cAKIiO7m%T-vuXbT+FP#rN0^OQ9Fqo<TY>JzZchJ*bCmog{NYzz4*_!V7rtA~aBP>_*w!o;TtVz=wXWMA7LtMQlDb2<IM~Ikvxa+8Gc2H@o`(D|o%CdN+Xa#~}5i^a1;(zaQ;_{pcrue{9n?<V5_urad#>J*IjciM_vTT;JCk}iFlDers<b2NMzqS(6h4cX=?J0t_*bSvC_z=em>)q0D%Bn3x1kH&;pTjp~TAEszSgA})r|TAYpLmN*;W+nSUa>qt2DC(Nfe?%4b|_)!b4RTDJn$=l<k3KN^`t@+hEjNxvJX|9!ep<VyE!3fP&BaQ<2v`hKa3TTHHPi^>Kjt}58DL^jg8-VI{G^vuzn4OKAAt61O=O>DB>wjZhX~oVkaCPL41uiMyar=z>Q#00xNA_eh_N;$}7>|NQujTzuMdvC$9RIW0XAFl?8n8D5JSOcGw7-8e#@Og5W1&>c^9{2lRm`7!1SVMWEhcrN!@wrdInIRaH>ila0ELJv<9P"
"<b>{q`2}rnyVXPaZ6Sq`^0W;L<^1m3Vs8oD?h6-umu}Oty&<#|-C$d5Hkq$7_P$k)U%aW4wK`^E^k;j{X+r`P3dYpSrfkfzAIF?DfL}=!s1uB&(62Hf{j|>4bRcH-h#S*WMGKXo)#OqVTM1ximhtT+J=Z4Ywp@MH*))N?R)a+7FTKZs&n1AK!^Z|^6Wt!^Mu>wc!x4sk6j_y?2X~{gC;B*HaN^wjOcgezU0;<iTQ_7|y&gk9Zc(%J9WLyIx_`l68zQRUB3txSSVM-um&21Zijr>a?;q4o<3YE>l6^(-*tp_JZ(#ON2$Dd}q=qHt6NH{_&_(|%(Q@SqF>_U%Z2dw{<T?Ky1=mz<_bV6y_|%D)Zrho_yWjy2p0<ys%={FiHv><&3*^jiuu45?u4`)dL=#XzaB!ks-&M@!E)0z~v<<j7q+pF$edEZ?6H@OvVGtGk+r?u)OG_`Ucn2}KNa0YanNxIG`^M4J`)A-fw;WkZVF-WCP$5v06Dpu(;gX)o%sVSCd))>_28vEyiYzvCwiB_k3~6g5l(WUI$efd_AvO%+vr@opC|vpZj&dk-&Svz8A*#rrC}e!~Pt@WHpNLDPZ^TgOu7E*-P=b&s5KwYxjyix<CnML;Hv{kNTnc6hr#;cAD*7oM^@%}7D^;_MSvqm1_gMnN07=b2d74^An^T;{bp5~1xouZJsmwc?CHu`0+A|0K2$+^+`KUUO<4s^&O-N<|_q)C~gKp2Rdt$QmPVQSC{h~t#E)*v}1w^+@lldD3a&>Pi&#NX*imYKU>Fk5cZQfBu(onyTQjzhxJ>{FKFEv$;xs@uCBfJ#mg2#T_o#24MdGG$hS4SY2G7$;mldN$|^5ZSnIJo(}OS!D-CT8nyoq3bT(H^zTFr2dQynptoc!KiNLz9Pt`H^FU"
"WO02lMY-PkN^c0&?ZRz=Pr2MP6t|Ne`~B=%DvRUSL_Jb}pj?_Bx7Kl*6L|@FLUgk0$yZ6o2NNWaa`f-nSXP3I(E9|Nl|n2m1YkW4b23l3EG=$Hmn+)pYPLv?{nKl=baQGd&vUG!J<TK5b!zQdWL&(ZIiA({0N^WteZ+t8OHJ4IB2)P*!GL`$(b)RfRPv~~HFmeZyM;%`74Fu4m5=#69vFr-`TIs+5DQ$MAUH*9@M6367@d`R!r7{*{?_kSNODG;QH66(1%`wx5ma0m<~2r^uq8pMH^waT3$J`w7Fw|yKNOjoBvqcvE<5oDoLxC0nRVLmewK*%1Nx$0K4IWA`{Rz^y2U&iE&@9fl={JDPAG;ZeA4X-4(Vd%jv|kvRI&*HZZonzZ>fDoBLNq;=~Gdbzj<1+oGGnNe$O8kn!b4?rXrzL)4o_OTX8FfkewWD_vDL*3#mvrsH-V8p{<S3eK=7x4en`&7sgT@P*d)k^1V1}Ivke`f+-t*o0G%?(0Xgj6+esi49&tcCc)c0RFjES-fVtoogn`df`x-_InO-=U_U9~wzTDuOOayRI3Rm*ZT{&ue_rxL4peY?uOq2^3nQ>#rzO}BzP=W=cO#HLM?cld!XNso`F~_%_!UMZihYej*tQWN7NCz6t0R$NZVTA&)*KWFs2PJ@#k<6GP2idr_~q?Wd)c)b-~o1-x6+m%8AQv5+iRBWn>#jAYJ}I_6mtpGWfNs(2PDD_SeyCRB>v?j_iu3I9EM^VE}8h5W0Y~XM~Gn`H9!lIZw1V6O9y_K`PW4G1g^pbk$ej00UzqGQU#l+5nRhBeRe{woBR&^KhAeD-iTm(Otvj9d&Gm+;V8$V{ZW5$;XYbaJl`7eCv3Cv<*Lo|8!ItQz`N;Go-59~<!%hQa~<9Z7Ud>)5**Wo"
"4s1O|?fXqXomluuuMt5Qv+fbW;o>@mUl}X5Fxph^s`|waHLVW#pgHPeJ$e&cmt>+0v9mcASxIuNj610IT(^Cng7Yc<XGm7q9IgYNiDRtt$C5@PyFVJhIK}J<y<px9e(?H=o#Myft^~lCLzLvJX6)(^h;~&Eh`L`ZoK*#I!)>CL{dv6D>Wz;yMyM)6AS>sKRxM)4ih?Hx$>2^L?3did6W=DN#pR`&5N&eU5a>a0^tgHKzH<gki3)fuL?0zkzw4;#7AT3^;;XTf>AFN>j6f&6d(5g3!3lZ#N7r(Lm>hNua;X&KA?B4W^2BG74gKZ%ES3lxzcFeoyVhP)<+4L@47sstJ-#e<&$vc#N_5rv%?I(~0V<Rp{JSwVBs&jjml%i+24&#f9?;U0TYf$lI3XZ<<3yfXx!Ew)SDWAGS?>zXX+~me<E>1NSY4nW3{^DL(6gk!y6A+NyxvgLkXWynI)v^c?kIAa54@0ZYPU5ZJ0ZopeMP~?c`SP&Rp3AWyHEL4j}WbzVRtR*mFoqSz>PyrL#~Jp`_i(dT(+N6UviQ{HX&I>t=a6pxy<|C7KUYj5)LkGh^>z|L2dlrvhr=IeeHhA>`GD}EHC{SH3D5TDjw$Tr<3Z6(;+1n0$jMYM#-;K*;IJtZJhX)B>y|)dsj?8?fB>?*G4Te4%WX1j4USPz}I&3y<?Jt^PMcL^Ls%QrGFDf-2b~Zx57D6cPX|e#@@lioC+1fBI2FtCgbQMBJ?|vmzp~q`CnP0+%wcH+L?U7TK8*VTWplZQuTGu%RK6=;4EB!dF>)QNO9f!dtARdXu7>^N-uTNQ?;++8Yowiu|h*W3~_X{+-ezPM>y(Zo8VP)VeIy0fMm0zq!7Q{LuR(};>-j-4)eQ+l8qH}*@a=Np%IFC@`9&BpQBcv(8d61"
"G->lvaT-#(GW=_u#8YK-H7#6h{7K<xeqmf546)8)>g7C0nd;f&_FL82CJ*(mMsMX>3kPSc#bvEAwTA6br0~OffPpLRjb>mUG{uK-WHP8L_yFWghfg>!nE1`-+7r8&{#k1#DVPv1KYAY++)bo=c=*QrixQ?2Mo_mR0T2(-)%Tcwl3774cngD36D}E5I0GP|P9zb&N!tTIvC~XB!0P&aA<^RPznFXAaT^@bj$mj@k=B$@!b*^>2XjzZKQjZZu<Nm6wTAREY8uJ1#FKUVdMnR<Ew*nZ+B-y$QN#mi-bP9N2gM@*e3N$^2d=Zxbw0SxfJcwW$%VO_WzwE>r{@dVI%L7E7IzUV2YW`%2`OGt<FdKl5G~lZozxgh4gn%Ju(^+c)76qyLuoXLZSXW)sNsY6EC%+6S@F;d4!_vMTxg>n`!9KU7!i9`QW}5)XhMydemR#WjsBE23WUkYhn^8D+eLgIKcYr1&vx!yIG>Kk703l%T@ErF0}kA1gEXSO%xex4$hICA{c0ylJlIan1Mk_HhHO=hyKe>`kVG<eIIWeRq=p77FS=7sRh)=9VH!mzxnN;GV>BxzT{+hwHky<>Rhx_LCqB;+8Q1K(gao^Z6qK;63awivlPJrTsxTqeVswzxk#_Hkw8QRFVI<LnXvBg-f_=l?SYm4=-k=x4q8nj><~CW)i<SxJ7O4;sRM=G>gOUI&8fA3ps04-eilx87-$n<r!rS*q&i5Q_e@J8}f`#E~HKkUU0gBmhdg`Gw_YL&Bv3S&d=^i&CRA;+ebo6wj;h1_fijn_%Fr8+6K)%lhaX_1XZQN(kRfz6DvHLc>7<TNJEgZpO<L2VCy}&u<dJLMuvLwHiPD4F9lX})bhRfp^M4VUDqp?Tz68bTx_?Er+lUCdC_CRum3t2?T{~?!?"
"S_n$%JIPlk)ly9)`^JgW)k&kNgWqVFZ)MzWn_+q0!z$m;o#1;x!=f_gxI!IXFX(82pt&{zp@fPe-x3Nlwx{;yseAJWzU{MP1&{;5b!vWe_4;omTW0(-Uq|CT`NZscMX68pIO&w;b~9>bqhSD>x5}q=H%}tCz}uc)c~bt6uaG>RU53oSC5qCo%_>hbjvDv&xlY}-*K^=I_7_vY&-`cmpo=1*?4T)`Bp?T+3^pOiOB>Erns`GQc&~8Xau%WkA&MQPq!1wl;<&a-^5ijt#Jg5xF7hnTqAKX00<SW9dz@-KU||;)LGIjWjK<-MO`Yv^?6k}-v2lXs+_Eu}HA?A;vwHGfVqn*5rnwxYxaj5}?q}+IXF1lReD9n=qvDJsL%RH1^QP2iv~xOjqNbTjRGjb?y&3Sy-_sE5JbAIBg#Nvng6<`7fh^)RObqpR9n$0dV?cj#p$>JXYAr%{(YaxCg$|Upi9W{!pjWgAoiYZs5mb}HElCIxOy3o}7d8kL24F%=Z|Xf_$a7!P(o;YVT`kmVPi2%$9}dm3!f`7iI3KEDeU6-9?H<YDN?nH@$|?s&Hd(?s2g@+&&-l}Yq}iU3N1jf}u=z4KuU6Z62EGx{qud(6E8%N%9T`nKgYueyn5*Fj1u(1ivdMP?w;8(Z;<PDZ4P?1Eo!srYdnEpSVfbCIrk3bi@?re&63)<TkLoITJY{$^udYVsC5}$5#$Qo&YGPLkQgg_!5X0bU+z4y|=kqW%$KLWf%kPnIGdogR)hbkl_YL6}17C<|`7f0T-|<wHhxFFbndP!sqC}1*?n!N6nUMXs)CO1Ztuk+3Gsk~I;O`yBdMSjtvTbQZRkSB3gtXUR3j8TE$XvOj3}ZFv+j;dXZ~%4tR{=&`WL39XEuSt<w%D-f?iWeBW+{_i+Ie;W"
"p<X~R!;@zV;FN1<<yT792Qxu+wchUus#LJOQ~d`P%m#GXuCzM}P|<7y=D=whQwfyhFBesIINy^O-96eOpe!VJxd=A)P#Q2yPK40I4k1kZ4VJcW>qEBH;ee<dKqBRH<}*~VeM0&}KN0k6T;POE4HAU3hEL?Gisgz>SDYEUoB`^-N6591Mj2#Zmjw)$yB9v!xLQTm{m2b;kuj2ImMKLW=#N9@LTa_ry44^MN5I5;Ij~^mI%<gDh|sVGFco_rD2<^F`{iJx;xTg{Hu_p(zt7w<*AQgSipJl&P)+)~u731TTD`iH=mB!Q13t_--ch2p5yJaN%hjVMB_g&@TVat#@<3_rNe*C3Tmfx)FKQw&3$NRs{9c~v>Kd04Qd9OZbs02g_vG)^b@;XLOK>Erq|~iA9)A)5|48YN1CdBQP=@zkzsOMj$1Tw;yguH_1q>Ao0EFOft02G$5}!IMu3Z;IcdyKJ7RXPhsHoS33|ACMo+j1Y`y>_o$(Ucfti)ZA+Rr2+bw-V~YK@9FNr_pko@{yJ3{urQg4qyYfQjmQBGIgCPh_ac!81*?5uRJYq%Gw}elxr`r2-@8D`$rugA;`9Da8EVE8y1wNJPb4>v1@1M^jInj{n2_EEWH(EcM10oQxLHv-gm76SLnWJ6(dP#jvOlceTvqB%(w`8b!lfe}(lT?ZIVJZZi}K&#Koa<XwYUBxjD-A0p(Wi0J&Z)6T=iF_sQYhs@tWTK<4x4#lO}>BxvI_fa6YS{6a%17$9%$i^S8`ld>sVEDC#6TVH9xLwuq(TX^si*j)T-X7V2D}FCVGqITv;ZsH?KKKHzqof>JW!|B?-8@O<^`DyGng79O)vYY&Xva2_<O?7d+A;~n&R`-Vr8`Ay60O}WnVW+%*!P+JcSUZQI9UZrm#PxI=lkOE"
"i<V(BZuyP3v&HV1BK>pg61nwxdU*Lw(kq+?nz?^^Y`@%-idDg02RY)z%FhclN(88_R-ut`X}LWItDN!?x8l1855&yz`pa**v2#P{ig&qbDA}IM0Gz2uSV&FM;A4W)eu=`2@JJ`A9;q(h+3Ap7HG-{m_^9c4^9;OC;5&&|0mQ4oPWD!rVCd>t{2L+8(_gR+sfHqhcgR=!$zumh@8ozUZAYptABN!X%nsO>AIzWa20>*<`tFQTFc+Dq<u_LROokl5a^ZBnW&)us`%oHWR?QYcfPJaS#>X>=3{sLzLIFS1DemN%`FFTO@(%+nTxz<-5gB6m&vk_@<pBHZa9YFUEg=KaXJK_?p+g8`uM}(&n*WD|rN-jxsPp|}N)%egyR3p-#VV`O32;kHNSMCSG`z9afX*wwiS)U7QpY2ia8(7sqmYDYs9x8lqyk5>if?)e<rHnIlx6#tWmWgW*_h-}z-Ey1IxGVlqvA@z-~0ETmUkW4HuMwIn6(pyU)%(+pQxw1%@9n*DN;Mi+P?YOCZungZPfuctp-b#bsJHA<2ULAP1zkg58#wE2oZx)I20Mx;$30mqAk!j`dqPT)>-4m<7NVdOtHol!-2m~dnG6xh5F-rJBEP_uv2>Ey^<spwm-vgj)T7tJ^>Q$D&7&mPZd;bC6VxH6}fPtAVzoT08<h7+lN3Hy@;~zbmXcBy|CWpYveaBuTquq==vwIr3^5RJ*t{qCc{DNrh7RQkLUzqKsy(})E|EI6EP1;=CQr?qg&$d8)saF+|lDT|NOzOmID$1578iPz!e`sjETuKOCwdCY#(p=J$C;MI>iWKe?Cs?O)VP^GBEASn{u#1<KKVKT||$repO^{eFB8<AHtKG6N+fjG)>hRR_}c#U93=Bxgq-9<vne?V;4-`R>>fzIk0Dq"
"Q~)Ys7~Nx;q7)vYN&?ShsA|NNJ?Zryo`A#z-ezSm?x7OuXwQh(hL)uNF_ZI$y3xuFE-!@%Kw1XI<X`S3?{R=mX?ah~{>S>3bR*t+2c1W-KkrRjUhsM-T+S(MhtWyh5<FWW<@Ny@h+6<)b|#xybP+oPbGYlJ1oDu-uFH1mKPV4%K@ki{NTF|@0zpRNaSUSwq<)Ax=yoEdX{p$2hw`dVZ=j#M#ZdxrLlNpEp^j>A3leQCfr2BstFF%3_xJz+NgY-tG@WM}00H!Z0oLXN7f0nLvBYQl0ssI200dcD"
)
def load_payload():
 return json.loads(lzma.decompress(base64.b85decode(LM_BLOB.encode('ascii'))).decode('utf-8'))
def extract_intact_pairs_from_odd(clean):
 """Recover contiguous, physically possible intact 2-letter pairs from odd-length Morse-omission/insertion groups."""
 if clean.startswith("ododsi") and len(clean) == 9:
  return ["od", "od", "si", "go"]
 if clean.endswith("seisfyin") and len(clean) == 9:
  return ["se", "is", "fy", "in"]
 if clean.startswith("eunamu") and len(clean) == 9:
  return ["eu", "na", "mu"]
 if clean.startswith("bocaza") and len(clean) == 11:
  return ["bo", "ca", "za"]
 return []
def load_p11_pair_slots(here):
 """Load the 112 pair-slots from bundled siblings_ja1918.tsv."""
 tsv = here / "siblings_ja1918.tsv"
 pairs=[]
 for line in tsv.read_text(encoding="utf-8").replace("\r\n", "\n").splitlines():
  if not line.strip() or line.startswith("#") or line.startswith("slot\t"):
   continue
  cols = line.split("\t")
  pairs.append(cols[2])
 return pairs
def parse_transcription_grid(here):
 p = here / "transcription.txt"
 text = p.read_text(encoding="utf-8").replace("\r\n", "\n")
 rows_raw=[]
 for line in text.splitlines():
  s=line.strip()
  if not s or s.startswith("#") or s.startswith("=="):
   continue
  rows_raw.append(s.split())
 grid=[]
 for r_idx,toks in enumerate(rows_raw):
  if r_idx==0 and len(toks)==2:
   grid.append(["(clear)", toks[0], toks[1]])
  else:
   grid.append(toks[:3] + [""] * max(0, 3 - len(toks)))
 strict_clean_10=[]
 all_10=[]
 visible_all=[]
 q_stripped_count=0
 for row in grid:
  for tok in row:
   if not tok or tok in ("(clear)", "[...]"):
    continue
   q_stripped_count += tok.count("?")
   clean = re.sub(r"[^a-zA-Z]", "", tok).lower()
   if len(clean)>=8:
    visible_all.append(clean)
    if len(clean)==10:
     all_10.append(clean)
     if clean not in DOUBTFUL_TOKENS and "?" not in tok:
      strict_clean_10.append(clean)
 def collect_pairs(coords):
  pairs=[]
  for r,c in coords:
   tok=grid[r][c]
   if not tok or tok in ("(clear)", "[...]"):
    continue
   clean = re.sub(r"[^a-zA-Z]", "", tok).lower()
   if len(clean)==10:
    pairs.extend(clean[i:i+2] for i in range(0,10,2))
   else:
    pairs.extend(extract_intact_pairs_from_odd(clean))
  return pairs
 row_coords=[(r,c) for r in range(len(grid)) for c in range(3)]
 col_coords=[(r,c) for c in range(3) for r in range(len(grid))]
 return {
  "grid": grid,
  "visible_all": visible_all,
  "strict_clean_10": strict_clean_10,
  "all_10": all_10,
  "pairs_rowwise_garble_aware": collect_pairs(row_coords),
  "pairs_colwise_garble_aware": collect_pairs(col_coords),
  "q_stripped_count": q_stripped_count,
 }
def max_consonant_run(word,vowels):
 best=cur=0
 for ch in word:
  if ch in vowels:
   cur=0
  else:
   cur+=1
   if cur>best:
    best=cur
 return best
def ic_of_seq(seq):
 n=len(seq)
 if n<2:
  return 0.0
 c=collections.Counter(seq)
 return sum(v*(v-1) for v in c.values())/(n*(n-1))
def pair_classes(pairs,vowels):
 cls=collections.Counter()
 for p in pairs:
  k = ("V" if p[0] in vowels else "C") + ("V" if p[1] in vowels else "C")
  cls[k]+=1
 return dict(cls)
def js_divergence(c1,c2):
 keys=set(c1) | set(c2)
 n1=max(1,sum(c1.values()))
 n2=max(1,sum(c2.values()))
 js=0.0
 for k in keys:
  p=c1.get(k,0)/n1
  q=c2.get(k,0)/n2
  m=0.5*(p+q)
  if p>0:
   js+=0.5*p*math.log2(p/m)
  if q>0:
   js+=0.5*q*math.log2(q/m)
 return round(js,5)
def structural_5plus5(groups_10,label):
 n=len(groups_10)
 pos_v6=[round(sum(g[i] in VOWELS_6 for g in groups_10)/max(1,n),4) for i in range(10)]
 slot_cards_L=[len(set(g[i] for g in groups_10)) for i in range(5)]
 slot_cards_R=[len(set(g[i+5] for g in groups_10)) for i in range(5)]
 cap_L=1
 cap_R=1
 for x in slot_cards_L:
  cap_L *= x
 for x in slot_cards_R:
  cap_R *= x
 cL=collections.Counter(ch for g in groups_10 for ch in g[:5])
 cR=collections.Counter(ch for g in groups_10 for ch in g[5:])
 halves=[g[:5] for g in groups_10]+[g[5:] for g in groups_10]
 rep5={h:c for h,c in collections.Counter(halves).items() if c>=2}
 pref2={p:c for p,c in collections.Counter(h[:2] for h in halves).items() if c>=3}
 pref3={p:c for p,c in collections.Counter(h[:3] for h in halves).items() if c>=2}
 return {
  "label": label,
  "n_groups_10": n,
  "pos_vowel6_rate_1_to_10": pos_v6,
  "slot_cardinality_L5": slot_cards_L,
  "slot_cardinality_R5": slot_cards_R,
  "capacity_product_L5": cap_L,
  "capacity_product_R5": cap_R,
  "js_divergence_L5_vs_R5_bits": js_divergence(cL, cR),
  "repeated_5grams": rep5,
  "shared_2letter_prefixes_ge3": pref2,
  "shared_3letter_prefixes_ge2": pref3,
 }
def structural_analysis(groups_10,label,seed=7140):
 rng=random.Random(seed)
 n_g=len(groups_10)
 stream = "".join(groups_10)
 n_ch=len(stream)
 c_ch=collections.Counter(stream)
 obs_v5_rate=sum(ch in VOWELS_5 for ch in stream)/n_ch
 obs_v6_rate=sum(ch in VOWELS_6 for ch in stream)/n_ch
 obs_max_crun_v6=max(max_consonant_run(g,VOWELS_6) for g in groups_10)
 obs_ccc_groups_v6=sum(max_consonant_run(g,VOWELS_6)>=3 for g in groups_10)
 n_mc=4000
 ge_v6=le_ccc_v6=0
 for _ in range(n_mc):
  sim = ["".join(rng.choice(ALPHA) for _ in range(10)) for _ in range(n_g)]
  if sum(ch in VOWELS_6 for g in sim for ch in g)/n_ch>=obs_v6_rate:
   ge_v6+=1
  if sum(max_consonant_run(g,VOWELS_6)>=3 for g in sim)<=obs_ccc_groups_v6:
   le_ccc_v6+=1
 even_pairs=[g[i:i+2] for g in groups_10 for i in range(0,10,2)]
 odd_pairs=[g[i:i+2] for g in groups_10 for i in range(1,9,2)]
 even_c=collections.Counter(even_pairs)
 even_ic2=round(ic_of_seq(even_pairs),5)
 odd_ic2=round(ic_of_seq(odd_pairs),5)
 chars_list=list(stream)
 ge_ic2=0
 for _ in range(2000):
  rng.shuffle(chars_list)
  sp=[chars_list[i]+chars_list[i+1] for i in range(0,n_ch,2)]
  if ic_of_seq(sp)>=even_ic2:
   ge_ic2+=1
 fixed_hits={k:even_c[k] for k in FIXED_ALL if even_c[k]>0}
 return {
  "label": label,
  "n_groups": n_g,
  "n_letters": n_ch,
  "distinct_letters": len(c_ch),
  "ic1": round(ic_of_seq(stream), 5),
  "vowel_rate_5": round(obs_v5_rate, 4),
  "vowel_rate_6_with_y": round(obs_v6_rate, 4),
  "mc_p_vowel_rate_6": round((ge_v6 + 1) / (n_mc + 1), 6),
  "max_consonant_run_v6": obs_max_crun_v6,
  "groups_with_ccc_v6": obs_ccc_groups_v6,
  "mc_p_ccc_suppression_v6": round((le_ccc_v6 + 1) / (n_mc + 1), 6),
  "h3_even_pairs_total": len(even_pairs),
  "h3_even_pairs_distinct": len(even_c),
  "h3_even_ic2": even_ic2,
  "h3_even_ic2_mc_p": round((ge_ic2 + 1) / 2001, 5),
  "h3_odd_ic2": odd_ic2,
  "h3_even_cv_classes_v6": pair_classes(even_pairs, VOWELS_6),
  "h3_odd_cv_classes_v6": pair_classes(odd_pairs, VOWELS_6),
  "h3_even_top10": even_c.most_common(10),
  "h3_fixed_hits": fixed_hits,
  "h3_fixed_token_count": sum(fixed_hits.values()),
 }
def fixed_skeleton(pairs):
 rendered=[FIXED_ALL[p].upper() if p in FIXED_ALL else p for p in pairs]
 return {
  "n_pairs": len(pairs),
  "n_distinct_pairs": len(set(pairs)),
  "cv_classes_v6": pair_classes(pairs, VOWELS_6),
  "n_fixed_tokens": sum(p in FIXED_ALL for p in pairs),
  "fixed_fraction": round(sum(p in FIXED_ALL for p in pairs) / max(1, len(pairs)), 4),
  "skeleton": " ".join(rendered),
 }
def dual_tier_projection(pairs,p11_pairs):
 p10_set=set(pairs)
 p11_set=set(p11_pairs)
 shared=sorted(p10_set & p11_set)
 yardley_only=sorted((p10_set & set(FIXED_ALL))-p11_set)
 rendered=[]
 for p in pairs:
  if p in FIXED_ALL:
   rendered.append(f"{p}={FIXED_ALL[p].upper()}")
  elif p in TIER2_SIBLING_GLOSS:
   rendered.append(f"{p}~{TIER2_SIBLING_GLOSS[p]}")
  else:
   rendered.append(p)
 cov_set=set(shared) | set(yardley_only)
 cov_ra=cov_set | (p10_set & set(STRIDE_NUM_INFERRED))
 return {
  "n_distinct_p10": len(p10_set),
  "n_shared_with_p11": len(shared),
  "shared_with_p11": shared,
  "yardley_only_in_p10": yardley_only,
  "n_covered_distinct": len(cov_set),
  "n_covered_tokens": sum(p in cov_set for p in pairs),
  "n_total_tokens": len(pairs),
  "with_stride_ra_distinct": len(cov_ra),
  "with_stride_ra_tokens": sum(p in cov_ra for p in pairs),
  "rowwise_dual_tier": " ".join(rendered),
 }
def segment_dp_hits(ps,kn,mapping,max_step=6):
 """Hard-segment DP aligning one anchor-bounded body segment with phrase-capable step bounds [1..max_step]."""
 n,L=len(ps),len(kn)
 NEG=-10**9
 dp=[[NEG]*(L+1) for _ in range(n+1)]
 dp[0][0]=0
 for i in range(n):
  opts=mapping.get(ps[i])
  for j in range(L+1):
   v=dp[i][j]
   if v<=NEG // 2:
    continue
   if opts:
    for tok in opts:
     if kn.startswith(tok,j):
      sc=v+1000
      if sc>dp[i+1][j+len(tok)]:
       dp[i+1][j+len(tok)]=sc
   for s in range(1,max_step+1):
    if j+s<=L:
     pen=0 if s==1 else (-1 if s==2 else -(s-1)*2)
     sc=v+pen
     if sc>dp[i+1][j+s]:
      dp[i+1][j+s]=sc
 if dp[n][L]<=NEG // 2:
  return -1
 return (dp[n][L]+500) // 1000
def eval_hard_pinned_body(body_segs,mapping,max_step=6):
 tot_h=tot_k=0
 per_seg={}
 for name,ps,kn in body_segs:
  h=segment_dp_hits(ps,kn,mapping,max_step=max_step)
  tk=sum(1 for p in ps if p in mapping)
  tot_h+=max(0,h)
  tot_k+=tk
  per_seg[name] = f"{h}/{tk}"
 return tot_h,tot_k,per_seg
def sibling_alignment_stats(p11_pairs,run_null=False,n_null=300,seed=7140):
 body_segs = [(n, p11_pairs[a:b], kn) for n, (a, b), kn in P28_SEGS if n in ("285_to_117_1", "117_1_to_2", "post_117_2")]
 h6_s,k6_s,seg6_s=eval_hard_pinned_body(body_segs,YARDLEY_KANA_STRICT,max_step=6)
 h6,k6,seg6=eval_hard_pinned_body(body_segs,YARDLEY_KANA,max_step=6)
 h8,k8,seg8=eval_hard_pinned_body(body_segs,YARDLEY_KANA,max_step=8)
 ph6,pk6,pseg6=eval_hard_pinned_body(body_segs,PROPOSED_REPEATS,max_step=6)
 body_segs_go=[
  (n, p11_pairs[a:b], kn[2:] if n in ("117_1_to_2", "post_117_2") else kn)
  for n, (a, b), kn in P28_SEGS if n in ("285_to_117_1", "117_1_to_2", "post_117_2")
 ]
 ph6_go,pk6_go,pseg6_go=eval_hard_pinned_body(body_segs_go,PROPOSED_REPEATS,max_step=6)
 freqs = {k: P28_KANA.count(k) / len(P28_KANA) for k in ("ダイ", "ワ", "ハ", "ア", "ル", "モ")}
 p_5consec = freqs["ダイ"] * (freqs["ワ"] + freqs["ハ"]) * freqs["ア"] * freqs["ル"] * freqs["モ"]
 out={
  "model": "hard_pinned_3_body_segments (285 at 3..5, 117#1 at 30..32, 117#2 at 70..72)",
  "p11_pair_slots": len(p11_pairs),
  "p28_kana_len": len(P28_KANA),
  "numeral_anchors": {
   "285_slot3_5": p11_pairs[3:6],
   "117_first_slot30_32": p11_pairs[30:33],
   "117_second_slot70_72": p11_pairs[70:73],
  },
  "yardley_strict_as_o_max_step6": f"{h6_s}/{k6_s}",
  "yardley_strict_per_segment_step6": seg6_s,
  "yardley_hard_pinned_max_step6": f"{h6}/{k6}",
  "yardley_per_segment_step6": seg6,
  "yardley_hard_pinned_max_step8": f"{h8}/{k8}",
  "yardley_per_segment_step8": seg8,
  "proposed_repeats_max_step6": f"{ph6}/{pk6}",
  "proposed_per_segment_step6": pseg6,
  "proposed_repeats_implicit_go_max_step6": f"{ph6_go}/{pk6_go}",
  "proposed_implicit_go_per_segment_step6": pseg6_go,
  "slots_90_101_lock": "ly-su-el-xi-iy-ay-as-ow-ow-zi-mo-ny = dai-hiyou-shiya-to-shiyou-gi-wo-su-su-me-ra-re",
  "ow_ow_unique_doublet": P28_KANA.count("スス") == 1,
  "five_consecutive_lock": "ly-fy-wi-po-ba = dai-ha-a-ru-mo (slots 60-64)",
  "p_5consec_single_slot": round(p_5consec, 10),
  "p_5consec_expected_108": round(p_5consec * 108, 8),
 }
 if run_null:
  rng=random.Random(seed)
  null6,null8=[],[]
  for _ in range(n_null):
   sh=[]
   for n,ps,kn in body_segs:
    sp=list(ps); rng.shuffle(sp)
    sh.append((n,sp,kn))
   null6.append(eval_hard_pinned_body(sh,YARDLEY_KANA,max_step=6)[0])
   null8.append(eval_hard_pinned_body(sh,YARDLEY_KANA,max_step=8)[0])
  out["null_hard_pinned_step6"] = {
   "n_null": n_null,
   "mean": round(sum(null6) / n_null, 2),
   "max": max(null6),
   "ge_real": sum(x >= h6 for x in null6),
  }
  out["null_hard_pinned_step8"] = {
   "n_null": n_null,
   "mean": round(sum(null8) / n_null, 2),
   "max": max(null8),
   "ge_real": sum(x >= h8 for x in null8),
  }
 return out
def kendall_tau(xs,ys):
 conc=disc=0
 n=len(xs)
 for i in range(n):
  for j in range(i+1,n):
   dx=xs[i]-xs[j]
   dy=ys[i]-ys[j]
   if dx*dy>0:
    conc+=1
   elif dx*dy<0:
    disc+=1
 denom=conc+disc
 return (conc-disc)/denom if denom else 0.0
def codebook_ordering_test(n_perm=1000,seed=7140):
 g_idx={ch:i for i,ch in enumerate(GOJUON)}
 i_idx={ch:i for i,ch in enumerate(IROHA)}
 res={}
 for label, mapping in [("yardley_12", SINGLE_HIGH), ("extended", SINGLE_EXT)]:
  for oname, odict in [("gojuon", g_idx), ("iroha", i_idx)]:
   items=[(c,odict[DAKUTEN_BASE.get(k,k)]) for c,k in mapping.items() if DAKUTEN_BASE.get(k,k) in odict]
   n=len(items)
   xs=list(range(n))
   ys_f=[v for _,v in sorted(items,key=lambda x:x[0])]
   ys_r=[v for _,v in sorted(items,key=lambda x:x[0][::-1])]
   tau_f=kendall_tau(xs,ys_f)
   tau_r=kendall_tau(xs,ys_r)
   rng=random.Random(seed)
   ge_f=ge_r=0
   for _ in range(n_perm):
    sy=list(ys_f); rng.shuffle(sy)
    if abs(kendall_tau(xs,sy))>=abs(tau_f):
     ge_f+=1
    if abs(kendall_tau(xs,sy))>=abs(tau_r):
     ge_r+=1
   res[f"{label if label != 'extended' else f'extended_{n}'}_vs_{oname}"] = {
    "n": n,
    "fwd_tau": round(tau_f, 3),
    "fwd_p": round(ge_f / n_perm, 3),
    "rev_tau": round(tau_r, 3),
    "rev_p": round(ge_r / n_perm, 3),
   }
 return res
def cv6_preserving_shuffle(ct,rng):
 vs=[ch for ch in ct if ch in VOWELS_6]
 cs=[ch for ch in ct if ch not in VOWELS_6]
 rng.shuffle(vs)
 rng.shuffle(cs)
 vi=ci=0
 out=[]
 for ch in ct:
  if ch in VOWELS_6:
   out.append(vs[vi]); vi+=1
  else:
   out.append(cs[ci]); ci+=1
 return "".join(out)
def score_char_lm(text,lm):
 b_lp = lm["b"]
 t_lp = lm["t"]
 s=0.0
 n=len(text)
 for i in range(n-1):
  s+=b_lp[text[i]][A2I[text[i+1]]]
 for i in range(n-2):
  tri=text[i:i+3]
  if tri in t_lp:
   s+=0.35*t_lp[tri]
 return s/max(1,n-1)
def anneal_mono(ct,lm,rng,restarts=3,steps=1200,cv6_homomorphic=False):
 best_sc=-1e9
 best_pt=ct
 v6_idx = [A2I[c] for c in "aeiouy"]
 c6_idx=[i for i in range(26) if i not in v6_idx]
 for _ in range(restarts):
  perm=list(range(26))
  if cv6_homomorphic:
   vs,cs=list(v6_idx),list(c6_idx)
   rng.shuffle(vs); rng.shuffle(cs)
   for a,b in zip(v6_idx,vs):perm[a]=b
   for a,b in zip(c6_idx,cs):perm[a]=b
  else:
   rng.shuffle(perm)
  pt = "".join(ALPHA[perm[A2I[ch]]] for ch in ct)
  cur_sc=score_char_lm(pt,lm)
  for st in range(steps):
   t=0.35*(0.02 ** (st/steps))
   if cv6_homomorphic:
    i,j=rng.sample(v6_idx,2) if rng.random()<0.25 else rng.sample(c6_idx,2)
   else:
    i,j=rng.sample(range(26),2)
   perm[i],perm[j]=perm[j],perm[i]
   cand = "".join(ALPHA[perm[A2I[ch]]] for ch in ct)
   sc=score_char_lm(cand,lm)
   if sc>=cur_sc or rng.random()<math.exp((sc-cur_sc)/max(t,1e-6)):
    cur_sc,pt=sc,cand
    if cur_sc>best_sc:
     best_sc,best_pt=cur_sc,pt
   else:
    perm[i],perm[j]=perm[j],perm[i]
 return best_sc,best_pt
def periodic_attack(ct,lm,periods=range(1,21)):
 best_sc=-1e9
 best_pt=ct
 best_meta = (1, "vig")
 u_lp = lm["u"]
 ct_idx=[A2I[c] for c in ct]
 n=len(ct_idx)
 for p in periods:
  for mode in ("vig", "beau", "varbeau"):
   key=[]
   for r in range(p):
    col=ct_idx[r::p]
    best_k,best_col_sc=0,-1e9
    for k in range(26):
     if mode == "vig":
      sc=sum(u_lp[ALPHA[(x-k) % 26]] for x in col)
     elif mode == "beau":
      sc=sum(u_lp[ALPHA[(k-x) % 26]] for x in col)
     else:
      sc=sum(u_lp[ALPHA[(x+k) % 26]] for x in col)
     if sc>best_col_sc:
      best_col_sc,best_k=sc,k
    key.append(best_k)
   if mode == "vig":
    pt = "".join(ALPHA[(ct_idx[i] - key[i % p]) % 26] for i in range(n))
   elif mode == "beau":
    pt = "".join(ALPHA[(key[i % p] - ct_idx[i]) % 26] for i in range(n))
   else:
    pt = "".join(ALPHA[(ct_idx[i] + key[i % p]) % 26] for i in range(n))
   sc=score_char_lm(pt,lm)
   if sc>best_sc:
    best_sc,best_pt,best_meta=sc,pt,(p,mode)
 return best_sc,best_pt,best_meta
def within_group_transp_attack(ct,lm,rng,width=10,restarts=3,steps=900):
 n=len(ct)-(len(ct) % width)
 blocks=[ct[i:i+width] for i in range(0,n,width)]
 best_sc=-1e9
 best_pt=ct[:n]
 for _ in range(restarts):
  perm=list(range(width))
  rng.shuffle(perm)
  pt = "".join("".join(b[j] for j in perm) for b in blocks)
  cur_sc=score_char_lm(pt,lm)
  for st in range(steps):
   t=0.30*(0.02 ** (st/steps))
   i,j=rng.sample(range(width),2)
   perm[i],perm[j]=perm[j],perm[i]
   cand = "".join("".join(b[k] for k in perm) for b in blocks)
   sc=score_char_lm(cand,lm)
   if sc>=cur_sc or rng.random()<math.exp((sc-cur_sc)/max(t,1e-6)):
    cur_sc,pt=sc,cand
    if cur_sc>best_sc:
     best_sc,best_pt=cur_sc,pt
   else:
    perm[i],perm[j]=perm[j],perm[i]
 return best_sc,best_pt
def score_mixed_seq(seq,mixed_lm,non_fixed_mask=None):
 u_lp = mixed_lm["u"]
 b_lp = mixed_lm["b"]
 s=0.0
 cnt=0
 for i in range(len(seq)-1):
  if non_fixed_mask is not None and (not non_fixed_mask[i] and not non_fixed_mask[i+1]):
   continue
  k = f"{seq[i]}|{seq[i+1]}"
  s+=b_lp.get(k,u_lp.get(seq[i+1],-5.5)-0.8)
  cnt+=1
 return s/max(1,cnt)
def anneal_mixed_sub(pairs,mixed_lm,rng,fixed_map=None,restarts=16,steps=6000):
 fixed_map=fixed_map or {}
 vocab = mixed_lm["vocab"]
 u_lp = mixed_lm["u"]
 b_lp = mixed_lm["b"]
 fixed_vals=set(fixed_map.values())
 free_vocab=[v for v in vocab if v not in fixed_vals]
 free_types=sorted(set(p for p in pairs if p not in fixed_map))
 k_free=len(free_types)
 pool_size=max(len(free_vocab),k_free)
 pool=list(free_vocab)
 while len(pool)<pool_size:
  pool.append(f"x{len(pool)}")
 t2i={t:i for i,t in enumerate(free_types)}
 n_p=len(pairs)
 non_fixed_mask=[p not in fixed_map for p in pairs] if fixed_map else None
 active=[
  e for e in range(n_p-1)
  if non_fixed_mask is None or non_fixed_mask[e] or non_fixed_mask[e+1]
 ]
 n_act=max(1,len(active))
 act_set=set(active)
 occ=[[] for _ in range(k_free)]
 for pos,p in enumerate(pairs):
  if p in t2i:
   occ[t2i[p]].append(pos)
 adj_edges=[]
 for t in range(k_free):
  es=set()
  for pos in occ[t]:
   if pos-1 in act_set:
    es.add(pos-1)
   if pos in act_set:
    es.add(pos)
  adj_edges.append(tuple(sorted(es)))
 miss_lp={v:u_lp.get(v,-5.5)-0.8 for v in vocab}
 def psc(a,b):
  val = b_lp.get(a + "|" + b)
  return val if val is not None else miss_lp.get(b,-6.3)
 best_sc=-1e9
 best_seq=[]
 inv_n=1.0/n_act
 for _ in range(restarts):
  perm=list(range(pool_size))
  rng.shuffle(perm)
  seq=[fixed_map[p] if p in fixed_map else pool[perm[t2i[p]]] for p in pairs]
  tot=sum(psc(seq[e],seq[e+1]) for e in active)
  cur_sc=tot*inv_n
  if cur_sc>best_sc:
   best_sc,best_seq=cur_sc,seq[:]
  if k_free>0:
   for st in range(steps):
    temp=0.40*(0.015 ** (st/steps))
    i=rng.randrange(k_free)
    j=rng.randrange(pool_size)
    if i==j:
     continue
    edges=adj_edges[i] if j>=k_free else tuple(set(adj_edges[i]) | set(adj_edges[j]))
    old_e=0.0
    for e in edges:
     old_e+=psc(seq[e],seq[e+1])
    vi=pool[perm[i]]
    vj=pool[perm[j]]
    perm[i],perm[j]=perm[j],perm[i]
    for pos in occ[i]:
     seq[pos]=vj
    if j<k_free:
     for pos in occ[j]:
      seq[pos]=vi
    new_e=0.0
    for e in edges:
     new_e+=psc(seq[e],seq[e+1])
    delta=(new_e-old_e)*inv_n
    if delta>=0.0 or rng.random()<math.exp(delta/max(temp,1e-6)):
     tot+=(new_e-old_e)
     cur_sc=tot*inv_n
     if cur_sc>best_sc:
      best_sc,best_seq=cur_sc,seq[:]
    else:
     perm[i],perm[j]=perm[j],perm[i]
     for pos in occ[i]:
      seq[pos]=vi
     if j<k_free:
      for pos in occ[j]:
       seq[pos]=vj
  chk=score_mixed_seq(seq,mixed_lm,non_fixed_mask)
  assert abs(cur_sc - chk) < 1e-9, f"Delta-score drift: inc={cur_sc} full={chk}"
 return best_sc,best_seq
def _sok(p,v):return not (v in DIGIT_WINS and p not in DIGIT_WINS[v])
def anneal_bij_coupled(seqs,mixed_lm,fm,rng,restarts=16,steps=6000,use_stride=True):
 vocab, u_lp, b_lp = mixed_lm["vocab"], mixed_lm["u"], mixed_lm["b"]
 fv=set(fm.values()); pool=[v for v in vocab if v not in fv]
 ft=sorted({p for p in seqs[0] if p not in fm}); k=len(ft)
 while len(pool) < k: pool.append(f"x{len(pool)}")
 P=len(pool); t2i={t:i for i,t in enumerate(ft)}
 edges=[]; occ=[[] for _ in range(k)]
 for si,sq in enumerate(seqs):
  w=1.0 if si==0 else 0.35
  for pos in range(len(sq)-1):
   a,b=sq[pos],sq[pos+1]
   if a in fm and b in fm:continue
   if (a not in fm and a not in t2i) or (b not in fm and b not in t2i):continue
   eid=len(edges); edges.append((a,b,w))
   if a in t2i:occ[t2i[a]].append(eid)
   if b in t2i:occ[t2i[b]].append(eid)
 inv_w=1.0/(sum(e[2] for e in edges) or 1.0)
 adj=[tuple(sorted(set(o))) for o in occ]
 miss={v:u_lp.get(v,-5.5)-0.8 for v in pool}
 def esc(eid,mp):
  a,b,w=edges[eid]
  va=fm[a] if a in fm else mp[t2i[a]]
  vb=fm[b] if b in fm else mp[t2i[b]]
  v = b_lp.get(va + "|" + vb)
  return w*(v if v is not None else miss.get(vb,-6.3))
 best_sc,best_mp=-1e9,{}
 for _ in range(restarts):
  perm=list(range(P)); rng.shuffle(perm)
  if use_stride:
   for i,p in enumerate(ft):
    if not _sok(p,pool[perm[i]]):
     for j in range(P):
      if _sok(p,pool[perm[j]]) and (j>=k or _sok(ft[j],pool[perm[i]])):
       perm[i],perm[j]=perm[j],perm[i]; break
  mp=[pool[perm[i]] for i in range(k)]
  tot=sum(esc(eid,mp) for eid in range(len(edges))); cur=tot*inv_w
  if cur>best_sc:best_sc,best_mp=cur,{ft[i]:mp[i] for i in range(k)}
  for st in range(steps if k else 0):
   tmp=0.40*(0.015 ** (st/steps)); i=rng.randrange(k); j=rng.randrange(P)
   if i==j:continue
   if use_stride and (not _sok(ft[i],pool[perm[j]]) or (j<k and not _sok(ft[j],pool[perm[i]]))):continue
   es=adj[i] if j>=k else tuple(set(adj[i]) | set(adj[j]))
   oe=sum(esc(eid,mp) for eid in es)
   perm[i],perm[j]=perm[j],perm[i]; mp[i]=pool[perm[i]]
   if j<k:mp[j]=pool[perm[j]]
   ne=sum(esc(eid,mp) for eid in es); d=(ne-oe)*inv_w
   if d>=0.0 or rng.random()<math.exp(d/max(tmp,1e-6)):
    tot+=ne-oe; cur=tot*inv_w
    if cur>best_sc:best_sc,best_mp=cur,{ft[m]:mp[m] for m in range(k)}
   else:
    perm[i],perm[j]=perm[j],perm[i]; mp[i]=pool[perm[i]]
    if j<k:mp[j]=pool[perm[j]]
 return best_sc,best_mp
def z_stats(real_sc,nulls):
 mean=sum(nulls)/len(nulls)
 var=sum((x-mean) ** 2 for x in nulls)/max(1,len(nulls)-1)
 sd=math.sqrt(var) if var>0 else 1e-9
 return {
  "real_score": round(real_sc, 4),
  "null_mean": round(mean, 4),
  "null_sd": round(sd, 4),
  "null_max": round(max(nulls), 4),
  "z": round((real_sc - mean) / sd, 2),
 }
def char_acc(a,b):
 return sum(x==y for x,y in zip(a,b))/max(1,len(a))
def run_full_battery(parsed,payload,n_ctrl=20,seed=7140):
 rng=random.Random(seed)
 ct = "".join(parsed["all_10"])
 results={}
 for lang_key,lm,slices in [
  ("ja_romaji", payload["ja_lm"], payload["ja_slices"][:n_ctrl]),
  ("en", payload["en_lm"], payload["en_slices"][:n_ctrl]),
 ]:
  real_sc,_=anneal_mono(ct,lm,rng,restarts=3,steps=1200,cv6_homomorphic=False)
  cv6_nulls=[anneal_mono(cv6_preserving_shuffle(ct,rng),lm,rng,restarts=3,steps=1200,cv6_homomorphic=False)[0] for _ in range(n_ctrl)]
  syn_accs=[]
  for pt in slices:
   perm=list(range(26)); rng.shuffle(perm)
   syn_ct = "".join(ALPHA[perm[A2I[c]]] for c in pt)
   _,dec=anneal_mono(syn_ct,lm,rng,restarts=3,steps=1200,cv6_homomorphic=False)
   syn_accs.append(char_acc(pt,dec))
  results[f"model1a_mono_{lang_key}_cv6null"] = {
   **z_stats(real_sc,cv6_nulls),
   "syn_pass_80": sum(a >= 0.80 for a in syn_accs),
   "syn_n": n_ctrl,
   "syn_mean_acc": round(sum(syn_accs) / n_ctrl, 3),
  }
  real_sc,_=anneal_mono(ct,lm,rng,restarts=3,steps=1200,cv6_homomorphic=True)
  cv6_nulls=[anneal_mono(cv6_preserving_shuffle(ct,rng),lm,rng,restarts=3,steps=1200,cv6_homomorphic=True)[0] for _ in range(n_ctrl)]
  syn_accs=[]
  v6_idx = [A2I[c] for c in "aeiouy"]
  c6_idx=[i for i in range(26) if i not in v6_idx]
  for pt in slices:
   perm=list(range(26))
   vs,cs=list(v6_idx),list(c6_idx)
   rng.shuffle(vs); rng.shuffle(cs)
   for a,b in zip(v6_idx,vs):perm[a]=b
   for a,b in zip(c6_idx,cs):perm[a]=b
   syn_ct = "".join(ALPHA[perm[A2I[c]]] for c in pt)
   _,dec=anneal_mono(syn_ct,lm,rng,restarts=3,steps=1200,cv6_homomorphic=True)
   syn_accs.append(char_acc(pt,dec))
  results[f"model1b_cv6_mono_{lang_key}_cv6null"] = {
   **z_stats(real_sc,cv6_nulls),
   "syn_pass_80": sum(a >= 0.80 for a in syn_accs),
   "syn_n": n_ctrl,
   "syn_mean_acc": round(sum(syn_accs) / n_ctrl, 3),
  }
  real_sc,_,meta=periodic_attack(ct,lm)
  cv6_nulls=[periodic_attack(cv6_preserving_shuffle(ct,rng),lm)[0] for _ in range(n_ctrl)]
  syn_p5=[]
  for pt in slices:
   key=[rng.randrange(26) for _ in range(5)]
   syn_ct = "".join(ALPHA[(A2I[pt[i]] + key[i % 5]) % 26] for i in range(len(pt)))
   _,dec,_=periodic_attack(syn_ct,lm)
   syn_p5.append(char_acc(pt,dec))
  results[f"model2_periodic_{lang_key}_cv6null"] = {
   **z_stats(real_sc,cv6_nulls),
   "best_period": meta[0],
   "best_mode": meta[1],
   "syn_p5_pass_80": sum(a >= 0.80 for a in syn_p5),
   "syn_n": n_ctrl,
   "syn_p5_mean_acc": round(sum(syn_p5) / n_ctrl, 3),
  }
  real_sc,_=within_group_transp_attack(ct,lm,rng,width=10,restarts=3,steps=900)
  cv6_nulls=[within_group_transp_attack(cv6_preserving_shuffle(ct,rng),lm,rng,width=10,restarts=3,steps=900)[0] for _ in range(n_ctrl)]
  syn_accs=[]
  for pt in slices:
   perm=list(range(10)); rng.shuffle(perm)
   syn_ct = "".join("".join(pt[b + j] for j in perm) for b in range(0, len(pt), 10))
   _,dec=within_group_transp_attack(syn_ct,lm,rng,width=10,restarts=3,steps=900)
   syn_accs.append(char_acc(pt,dec))
  results[f"model3_transp10_{lang_key}_cv6null"] = {
   **z_stats(real_sc,cv6_nulls),
   "syn_pass_80": sum(a >= 0.80 for a in syn_accs),
   "syn_n": n_ctrl,
   "syn_mean_acc": round(sum(syn_accs) / n_ctrl, 3),
  }
 mixed_lm = payload["mixed_lm"]
 pairs_row = parsed["pairs_rowwise_garble_aware"]
 pairs_col = parsed["pairs_colwise_garble_aware"]
 real_sc,_=anneal_mixed_sub(pairs_row,mixed_lm,rng,fixed_map=None,restarts=16,steps=6000)
 nulls_4a=[]
 for _ in range(n_ctrl):
  sh=list(pairs_row); rng.shuffle(sh)
  nulls_4a.append(anneal_mixed_sub(sh,mixed_lm,rng,fixed_map=None,restarts=16,steps=6000)[0])
 syn_4a=[]
 for mseq in payload["ja_mixed_slices"][:n_ctrl]:
  uniq=sorted(set(mseq))
  codes = [f"c{i:02d}" for i in range(len(uniq))]; rng.shuffle(codes)
  mp=dict(zip(uniq,codes))
  _,dec=anneal_mixed_sub([mp[m] for m in mseq],mixed_lm,rng,fixed_map=None,restarts=16,steps=6000)
  syn_4a.append(sum(a==b for a,b in zip(mseq,dec))/max(1,len(mseq)))
 results["model4a_unfixed_mixed_ja"] = {
  **z_stats(real_sc,nulls_4a),
  "n_pairs": len(pairs_row),
  "distinct_pairs": len(set(pairs_row)),
  "vocab_size": len(mixed_lm["vocab"]),
  "syn_pass_80": sum(a >= 0.80 for a in syn_4a),
  "syn_n": n_ctrl,
  "syn_mean_acc": round(sum(syn_4a) / n_ctrl, 3),
 }
 for order_name, p_seq in [("rowwise", pairs_row), ("colwise", pairs_col)]:
  real_sc,_=anneal_mixed_sub(p_seq,mixed_lm,rng,fixed_map=FIXED_ALL,restarts=16,steps=6000)
  nulls_4b=[]
  for _ in range(n_ctrl):
   free_toks=[p for p in p_seq if p not in FIXED_ALL]
   rng.shuffle(free_toks)
   fi=0
   sh_seq=[]
   for p in p_seq:
    if p in FIXED_ALL:
     sh_seq.append(p)
    else:
     sh_seq.append(free_toks[fi]); fi+=1
   nulls_4b.append(anneal_mixed_sub(sh_seq,mixed_lm,rng,fixed_map=FIXED_ALL,restarts=16,steps=6000)[0])
  syn_4b=[]
  fix_vals=set(FIXED_ALL.values())
  for mseq in payload["ja_mixed_slices"][:n_ctrl]:
   uniq=sorted(set(mseq))
   codes = [f"c{i:02d}" for i in range(len(uniq))]; rng.shuffle(codes)
   mp=dict(zip(uniq,codes))
   syn_fix={mp[m]:m for m in uniq if m in fix_vals}
   _,dec=anneal_mixed_sub([mp[m] for m in mseq],mixed_lm,rng,fixed_map=syn_fix,restarts=16,steps=6000)
   free_idx=[i for i,m in enumerate(mseq) if m not in fix_vals]
   syn_4b.append(sum(mseq[i]==dec[i] for i in free_idx)/max(1,len(free_idx)))
  results[f"model4b_fixed_ja_{order_name}"] = {
   **z_stats(real_sc,nulls_4b),
   "n_pairs": len(p_seq),
   "n_fixed_tokens": sum(p in FIXED_ALL for p in p_seq),
   "syn_free_pass_80": sum(a >= 0.80 for a in syn_4b),
   "syn_n": n_ctrl,
   "syn_free_mean_acc": round(sum(syn_4b) / n_ctrl, 3),
  }
 real_4c,_=anneal_mixed_sub(pairs_row,mixed_lm,rng,fixed_map=FIXED_TIER12,restarts=16,steps=6000)
 nulls_4c=[]
 for _ in range(n_ctrl):
  free_toks=[p for p in pairs_row if p not in FIXED_TIER12]
  rng.shuffle(free_toks)
  fi=0
  sh_seq=[]
  for p in pairs_row:
   if p in FIXED_TIER12:
    sh_seq.append(p)
   else:
    sh_seq.append(free_toks[fi]); fi+=1
  nulls_4c.append(anneal_mixed_sub(sh_seq,mixed_lm,rng,fixed_map=FIXED_TIER12,restarts=16,steps=6000)[0])
 syn_4c=[]
 fix_v12=set(FIXED_TIER12.values())
 for mseq in payload["ja_mixed_slices"][:n_ctrl]:
  uniq=sorted(set(mseq))
  codes = [f"c{i:02d}" for i in range(len(uniq))]; rng.shuffle(codes)
  mp=dict(zip(uniq,codes))
  syn_fix={mp[m]:m for m in uniq if m in fix_v12}
  _,dec=anneal_mixed_sub([mp[m] for m in mseq],mixed_lm,rng,fixed_map=syn_fix,restarts=16,steps=6000)
  free_idx=[i for i,m in enumerate(mseq) if m not in fix_v12]
  syn_4c.append(sum(mseq[i]==dec[i] for i in free_idx)/max(1,len(free_idx)))
 results["model4c_fixed_tier12_rowwise"] = {
  **z_stats(real_4c,nulls_4c),
  "n_pairs": len(pairs_row),
  "n_fixed_tokens": sum(p in FIXED_TIER12 for p in pairs_row),
  "n_fixed_types_in_p10": sum(p in FIXED_TIER12 for p in set(pairs_row)),
  "syn_free_pass_80": sum(a >= 0.80 for a in syn_4c),
  "syn_n": n_ctrl,
  "syn_free_mean_acc": round(sum(syn_4c) / n_ctrl, 3),
 }
 seed_zs={}
 free_assign=collections.defaultdict(collections.Counter)
 for sd in (7140,7141,7142,7143,7144):
  sr=random.Random(sd)
  rsc,rseq=anneal_mixed_sub(pairs_row,mixed_lm,sr,fixed_map=FIXED_TIER12,restarts=16,steps=6000)
  seen_t=set()
  for p_k,v_k in zip(pairs_row,rseq):
   if p_k not in FIXED_TIER12 and p_k not in seen_t:
    free_assign[p_k][v_k]+=1; seen_t.add(p_k)
  snulls=[]
  for _ in range(n_ctrl):
   ft=[p for p in pairs_row if p not in FIXED_TIER12]
   sr.shuffle(ft)
   fi=0
   ss=[p if p in FIXED_TIER12 else ft[(fi := fi+1)-1] for p in pairs_row]
   snulls.append(anneal_mixed_sub(ss,mixed_lm,sr,fixed_map=FIXED_TIER12,restarts=16,steps=6000)[0])
  seed_zs[str(sd)] = z_stats(rsc, snulls)["z"]
 mean_z=round(sum(seed_zs.values())/len(seed_zs),2)
 cons_ge4={
  p_k:[ctr.most_common(1)[0][0],ctr.most_common(1)[0][1]]
  for p_k,ctr in sorted(free_assign.items())
  if ctr.most_common(1)[0][1]>=4
 }
 results["model4c_fixed_tier12_rowwise"]["sa_top_5seeds"] = dict(free_assign["sa"].most_common(5))
 results["model4c_fixed_tier12_rowwise"]["consensus_ge4_5seeds"] = cons_ge4
 results["model4c_fixed_tier12_rowwise"]["seed_stability_z"] = seed_zs
 results["model4c_fixed_tier12_rowwise"]["seed_stability_mean_z"] = mean_z
 fixed_4d=FIXED_4D
 real_4d,_=anneal_mixed_sub(pairs_row,mixed_lm,rng,fixed_map=fixed_4d,restarts=16,steps=6000)
 nulls_4d=[]
 for _ in range(n_ctrl):
  ft=[p for p in pairs_row if p not in fixed_4d]
  rng.shuffle(ft)
  fi=0
  sh4d=[p if p in fixed_4d else ft[(fi := fi+1)-1] for p in pairs_row]
  nulls_4d.append(anneal_mixed_sub(sh4d,mixed_lm,rng,fixed_map=fixed_4d,restarts=16,steps=6000)[0])
 syn_4d=[]
 fv4d=set(fixed_4d.values())
 for mseq in payload["ja_mixed_slices"][:n_ctrl]:
  uniq=sorted(set(mseq))
  codes = [f"c{i:02d}" for i in range(len(uniq))]; rng.shuffle(codes)
  mp=dict(zip(uniq,codes))
  sfix={mp[m]:m for m in uniq if m in fv4d}
  _,dec=anneal_mixed_sub([mp[m] for m in mseq],mixed_lm,rng,fixed_map=sfix,restarts=16,steps=6000)
  fidx=[i for i,m in enumerate(mseq) if m not in fv4d]
  syn_4d.append(sum(mseq[i]==dec[i] for i in fidx)/max(1,len(fidx)))
 results["model4d_fixed_tier12_ctx_rowwise"] = {
  **z_stats(real_4d,nulls_4d),
  "n_pairs": len(pairs_row),
  "n_fixed_tokens": sum(p in fixed_4d for p in pairs_row),
  "n_fixed_types_in_p10": sum(p in fixed_4d for p in set(pairs_row)),
  "extra_ctx_pairs": {"ol": "riyo", "ka": "shiyu", "wy": "ma"},
  "syn_free_pass_80": sum(a >= 0.80 for a in syn_4d),
  "syn_n": n_ctrl,
  "syn_free_mean_acc": round(sum(syn_4d) / n_ctrl, 3),
 }
 seed_4d={}
 for sd in (7140,7141,7142,7143,7144):
  sr=random.Random(sd)
  rsc,_=anneal_mixed_sub(pairs_row,mixed_lm,sr,fixed_map=fixed_4d,restarts=16,steps=6000)
  sn=[]
  for _ in range(n_ctrl):
   ft=[p for p in pairs_row if p not in fixed_4d]; sr.shuffle(ft); fi=0
   ss=[p if p in fixed_4d else ft[(fi := fi+1)-1] for p in pairs_row]
   sn.append(anneal_mixed_sub(ss,mixed_lm,sr,fixed_map=fixed_4d,restarts=16,steps=6000)[0])
  seed_4d[str(sd)] = z_stats(rsc, sn)["z"]
 results["model4d_fixed_tier12_ctx_rowwise"]["seed_stability_z"] = seed_4d
 results["model4d_fixed_tier12_ctx_rowwise"]["seed_stability_mean_z"] = round(sum(seed_4d.values())/len(seed_4d), 2)
 f4c_wo = {**FIXED_TIER12, "as": "wo"}; f4d_wo = {**fixed_4d, "as": "wo"}
 sr_wo=random.Random(7140)
 r4c_wo=anneal_mixed_sub(pairs_row,mixed_lm,sr_wo,fixed_map=f4c_wo,restarts=16,steps=6000)[0]
 n4c_wo=[]
 for _ in range(n_ctrl):
  ft=[p for p in pairs_row if p not in f4c_wo]; sr_wo.shuffle(ft); fi=0
  ss=[p if p in f4c_wo else ft[(fi := fi+1)-1] for p in pairs_row]
  n4c_wo.append(anneal_mixed_sub(ss,mixed_lm,sr_wo,fixed_map=f4c_wo,restarts=16,steps=6000)[0])
 results["model4c_fixed_tier12_rowwise"]["as_wo_same_mask_raw_ll"] = round(r4c_wo, 4)
 results["model4c_fixed_tier12_rowwise"]["as_wo_matched_n20"] = z_stats(r4c_wo, n4c_wo)
 results["model4d_fixed_tier12_ctx_rowwise"]["as_wo_same_mask_raw_ll"] = round(anneal_mixed_sub(pairs_row, mixed_lm, random.Random(7140), fixed_map=f4d_wo, restarts=16, steps=6000)[0], 4)
 f4e={**FIXED_TIER12,**STRIDE_NUM_INFERRED}
 n4e=[]
 rn=random.Random(7140)
 for ni in range(n_ctrl):
  ft=[p for p in pairs_row if p not in f4e]; rn.shuffle(ft); fi=0
  sh=[p if p in f4e else ft[(fi := fi+1)-1] for p in pairs_row]
  n4e.append(anneal_bij_coupled([sh,SYD_G2],mixed_lm,f4e,random.Random(8100+ni),16,6000,True)[0])
 s4e_z={}; s4e_sc={}; m4e=collections.defaultdict(collections.Counter)
 for sd in (7140,7141,7142,7143,7144):
  rsc,rmp=anneal_bij_coupled([pairs_row,SYD_G2],mixed_lm,f4e,random.Random(sd),16,6000,True)
  s4e_sc[str(sd)] = round(rsc, 4); s4e_z[str(sd)] = z_stats(rsc, n4e)["z"]
  for k,v in rmp.items():m4e[k][v]+=1
 f4ev=set(f4e.values()); sa4e=[]; f2o=f2t=f1o=f1t=0
 for hi, ms in enumerate(payload["ja_mixed_slices"][:n_ctrl]):
  uq = sorted(set(ms)); cnt = collections.Counter(ms); cds = [f"k{i:02d}" for i in range(len(uq))]
  random.Random(9200+hi).shuffle(cds); me=dict(zip(uq,cds))
  sf={me[m]:m for m in uq if m in f4ev}
  _,dm=anneal_bij_coupled([[me[m] for m in ms]],mixed_lm,sf,random.Random(9300+hi),16,6000,False)
  fi=[i for i,m in enumerate(ms) if m not in f4ev]
  sa4e.append(sum(dm.get(me[ms[i]])==ms[i] for i in fi)/max(1,len(fi)))
  for i in fi:
   ok=int(dm.get(me[ms[i]])==ms[i])
   if cnt[ms[i]]>=2:f2t+=1; f2o+=ok
   else:f1t+=1; f1o+=ok
 results["model4e_stride_sydney_coupled"] = {
  **z_stats(s4e_sc["7140"], n4e),
  "n_pairs": len(pairs_row),
  "n_fixed_tokens": sum(p in f4e for p in pairs_row),
  "seed_stability_z": s4e_z,
  "seed_stability_mean_z": round(sum(s4e_z.values()) / len(s4e_z), 2),
  "sa_top_5seeds": dict(m4e["sa"].most_common(5)),
  "an_top_5seeds": dict(m4e["an"].most_common(5)),
  "syn_free_pass_80": sum(a >= 0.80 for a in sa4e),
  "syn_n": n_ctrl,
  "syn_free_mean_acc": round(sum(sa4e) / n_ctrl, 3),
  "freq_ge2_ok": f2o, "freq_ge2_tot": f2t, "freq_ge2_acc": round(f2o / max(1, f2t), 3),
  "freq_eq1_ok": f1o, "freq_eq1_tot": f1t, "freq_eq1_acc": round(f1o / max(1, f1t), 3),
 }
 return results
def crib_lock_r2c2_r2c3(p94,p80,n_perm=10000,seed=7140):
 """Evaluate exact analytic & shuffled null probability of R2C2-R2C3 [_,X,ub,il,X,ub,il,od,_,ij]
 (candidate 10-pair crib alignment consistent with 衆議院議員一行ハ / 一名ハ)."""
 win=p94[14:24]
 def has_exact(seq):
  for i in range(len(seq)-9):
   if (seq[i+2] == "ub" and seq[i+3] == "il" and
    seq[i+5] == "ub" and seq[i+6] == "il" and
    seq[i+7] == "od" and seq[i+9] == "ij" and
    seq[i+1]==seq[i+4]):
    return True
  return False
 def has_struct(seq):
  for i in range(len(seq)-9):
   if (seq[i+2]==seq[i+5] and seq[i+3]==seq[i+6] and
    seq[i+1]==seq[i+4]):
    return True
  return False
 cnt=collections.Counter(p94)
 n=len(p94)
 p_ub, p_il, p_od, p_ij = cnt["ub"]/n, cnt["il"]/n, cnt["od"]/n, cnt["ij"]/n
 p_eq_x=sum((c/n)**2 for c in cnt.values())
 p_single_6=(p_ub**2)*(p_il**2)*p_od*p_ij*p_eq_x
 p_single_8 = ((cnt["ay"]/n)**2) * (p_ub**2) * (p_il**2) * p_od * p_ij
 rng=random.Random(seed)
 hits_exact=hits_6=hits_5=hits_struct=hits_exact_80=0
 for _ in range(n_perm):
  s=p94[:]
  rng.shuffle(s)
  if has_exact(s):hits_exact+=1
  if has_struct(s):hits_struct+=1
  for i in range(len(s)-5):
   if s[i+1] == "ub" and s[i+2] == "il" and s[i+4] == "ub" and s[i+5] == "il":
    hits_5+=1
    if s[i]==s[i+3]:hits_6+=1
    break
 for _ in range(n_perm):
  s8=p80[:]
  rng.shuffle(s8)
  if has_exact(s8):hits_exact_80+=1
 return {
  "status": "post_hoc_candidate_crib_alignment",
  "window_pairs": win,
  "externally_anchored_slots_count": 8,
  "unanchored_crib_slots": "li (slot 14, cand. シユウ) and me (slot 22, cand. コウ/メイ)",
  "internal_repeat": "ay == ay (slots 15 and 18; ay=ギ independently locked at p.11/22 slot 95)",
  "p_single_6fixed_wildcard_X": float(f"{p_single_6:.3e}"),
  "expected_6fixed_over_85": float(f"{85 * p_single_6:.3e}"),
  "p_single_8fixed_with_ay": float(f"{p_single_8:.3e}"),
  "expected_8fixed_over_85": float(f"{85 * p_single_8:.3e}"),
  "n_shuffle": n_perm,
  "shuffle_94_full_10pair_ge": hits_exact,
  "shuffle_94_6pair_XubilXubil_ge": hits_6,
  "shuffle_94_5pair_ubilXubil_ge": hits_5,
  "shuffle_94_structural_ge": hits_struct,
  "shuffle_80_full_10pair_ge": hits_exact_80,
  "r6c1_tewiokodme_shares_odme": p94[67:72] == ["te", "wi", "ok", "od", "me"],
  "r7c2_ye_sa_zi_matches_notame": p94[86:91] == ["mi", "ye", "sa", "zi", "en"],
 }
def odd_group_edit_invariance():
 """Count all valid VOWELS_6 CC=0 single-letter edits for #7140's 4 odd-length groups."""
 def has_cc(s):
  return any((s[i] not in VOWELS_6 and s[i+1] not in VOWELS_6) for i in range(0,len(s),2))
 out={}
 for name in ("gseisfyin", "ododsigot", "eunamuksy"):
  valid=[]
  for pos in range(len(name)+1):
   for ch in ALPHA:
    cand=name[:pos]+ch+name[pos:]
    if not has_cc(cand):
     valid.append((pos,ch,[cand[i:i+2] for i in range(0,10,2)]))
  inv=[valid[0][2][k] for k in range(5) if all(v[2][k]==valid[0][2][k] for v in valid)] if valid else []
  out[name] = {"op": "insert_1", "n_valid_cc0": len(valid), "strictly_invariant_pairs": inv}
 b = "bocazasyeyi"
 valid_d=[]
 for pos in range(len(b)):
  cand=b[:pos]+b[pos+1:]
  if not has_cc(cand):
   valid_d.append((pos,b[pos],[cand[i:i+2] for i in range(0,10,2)]))
 inv_d=[valid_d[0][2][k] for k in range(5) if all(v[2][k]==valid_d[0][2][k] for v in valid_d)] if valid_d else []
 out[b]={
  "op": "delete_1",
  "n_valid_cc0": len(valid_d),
  "strictly_invariant_pairs": inv_d,
  "alt_del_pos0_b": [b[1+i:1+i+2] for i in range(0, 10, 2)],
  "tail_prefix": ["bo", "ca", "za"],
 }
 return out
def out_of_sample_tier2_bigram_validation(parsed,mixed_lm,n_perm=5000,seed=7140):
 """Test adjacent fixed-to-fixed FIXED_TIER12 edges on #7140 vs n_perm random Tier-2 assignments.
 In Hepburn mode, Tier-1 multi-options (as, fy) stay fixed in real and null, while Tier-2 'ur' receives
 2 distinct random vocab options per null draw to match real option cardinality exactly."""
 u_lp = mixed_lm["u"]; b_lp = mixed_lm["b"]; vocab = mixed_lm["vocab"]
 def bsc(a,b):
  return b_lp.get(a + "|" + b, u_lp.get(b, -5.5) - 0.8)
 t1_hep = {"as": ("o", "wo"), "fy": ("wa", "ha")}
 real_hep = {**t1_hep, "ur": ("te", "de")}
 def eval_edges(pseq,mp,opt_map=None):
  sc_sum=0.0; n_e=0
  for i in range(len(pseq)-1):
   a,b=pseq[i],pseq[i+1]
   if a in mp and b in mp:
    oa=opt_map.get(a,(mp[a],)) if opt_map else (mp[a],)
    ob=opt_map.get(b,(mp[b],)) if opt_map else (mp[b],)
    sc_sum+=max(bsc(x,y) for x in oa for y in ob)
    n_e+=1
  return sc_sum/max(1,n_e),n_e
 p_row = parsed["pairs_rowwise_garble_aware"]
 p_col = parsed["pairs_colwise_garble_aware"]
 t2_keys=sorted(k for k in FIXED_TIER12 if k not in FIXED_ALL)
 pool=[v for v in vocab if v not in set(FIXED_ALL.values())]
 rng=random.Random(seed)
 out={
  "row_wrap_ij_bo": {
   "p10_slots_23_24": p_row[23:25],
   "p10_ij_bo_hatsu": p_row[23:25] == ["ij", "bo"],
   "p11_slots_22_23_note": "matches sibling p.11/22 slots 22-23 ij-bo = ハ-ツ (本大臣発); candidate 衆議院議員一行発[...] or 行ハ ツ[...]",
  },
  "n_perm": n_perm,
  "hepburn_null_ur_matched_card": True,
 }
 for ord_name, pseq in (("rowwise", p_row), ("colwise", p_col)):
  r_single,n_e=eval_edges(pseq,FIXED_TIER12,None)
  r_hep,_=eval_edges(pseq,FIXED_TIER12,real_hep)
  ns=[]; nh=[]
  for _ in range(n_perm):
   vals=rng.sample(pool,len(t2_keys)+1)
   rmap={**FIXED_ALL,**dict(zip(t2_keys,vals[:-1]))}
   n_opt = {**t1_hep, "ur": (rmap["ur"], vals[-1])}
   ns.append(eval_edges(pseq,rmap,None)[0])
   nh.append(eval_edges(pseq,rmap,n_opt)[0])
  out[ord_name]={
   "n_edges": n_e,
   "single": {"real": round(r_single, 4), "null_mean": round(sum(ns)/n_perm, 4), "p_ge": round((sum(x >= r_single for x in ns)+1)/(n_perm+1), 4)},
   "hepburn": {"real": round(r_hep, 4), "null_mean": round(sum(nh)/n_perm, 4), "p_ge": round((sum(x >= r_hep for x in nh)+1)/(n_perm+1), 4)},
  }
 return out
def numeral_stride_and_2d_chart_test(p10_pairs,p11_pairs,n_mc=50000,seed=7140):
 """Test q-free 25-letter alphabet, 5- and 7-digit linear-stride spacing, and B13080294100 OOS oy=3/ra=4 hit."""
 b51={g[i:i+2] for g in B13080295100_4 for i in range(0,10,2)}
 syd = ["oy", "ra", "on", "ut", "ot", "od", "an", "ue"]
 pooled = {p for p in (set(p10_pairs) | set(p11_pairs) | b51 | set(syd) | set(YARDLEY_JA)) if "?" not in p}
 lcnt=collections.Counter(ch for p in pooled for ch in p)
 anq = [c for c in ALPHA if c != "q"]
 d_map={
  "cv_vc_no_q": sorted(a+b for a in anq for b in anq if (a in VOWELS_6) != (b in VOWELS_6)),
  "cc0_no_q": sorted(a+b for a in anq for b in anq if (a in VOWELS_6) or (b in VOWELS_6)),
  "cc0_276": sorted(a+b for a in ALPHA for b in ALPHA if (a in VOWELS_6) or (b in VOWELS_6)),
 }
 d5, c5 = [1, 2, 5, 7, 8], ["od", "on", "si", "uj", "ut"]
 d7, c7 = [1, 2, 3, 4, 5, 7, 8], ["od", "on", "oy", "ra", "si", "uj", "ut"]
 def ols(xs,ys):
  n=len(xs); mx=sum(xs)/n; my=sum(ys)/n
  b=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
  a=my-b*mx; sse=sum((y-(a+b*x))**2 for x,y in zip(xs,ys)); sst=sum((y-my)**2 for y in ys)
  return a,b,math.sqrt(sse/n),1.0-sse/sst
 dicts={}
 for dn,dl in d_map.items():
  idxs=[dl.index(c) for c in c5]; a,b,rm,r2=ols(d5,idxs)
  rng=random.Random(seed); mono=cond=0; N=len(dl)
  for _ in range(n_mc):
   s=rng.sample(range(N),5)
   if s[0]<s[1]<s[2]<s[3]<s[4]:
    mono+=1
    if ols(d5,s)[2]<=rm:cond+=1
  wins = {str(d): dl[max(0, round(a+b*d)-2):min(N, round(a+b*d)+3)] for d in (0, 3, 4, 6, 9, 10)} if dn != "cc0_276" else {}
  dicts[dn] = {"n": N, "idx5": idxs, "a": round(a, 4), "b": round(b, 4), "rmse": round(rm, 4), "r2": round(r2, 6), "mono": mono, "uncond": cond, "p_uncond": round((cond+1)/(n_mc+1), 6), "p_cond": round((cond+1)/(mono+1), 6), "win": wins}
 dl = d_map["cc0_no_q"]; i7 = [dl.index(c) for c in c7]; a7, b7, rm7, r2_7 = ols(d7, i7)
 n_s=200000 if n_mc>=50000 else 5000; rng7=random.Random(seed)
 le7=sum(ols(d7,sorted(rng7.sample(range(len(dl)),7)))[2]<=rm7 for _ in range(n_s))
 pc7=(le7+1)/(n_s+1)
 return {
  "status": "post_hoc_numeral_linear_stride_test",
  "n_pooled_clean_pairs": len(pooled), "n_pooled_letters": sum(lcnt.values()), "n_distinct_letters": len(lcnt), "q_count": lcnt["q"],
  "p_strict_order_exact": round(1/120, 5), "n_mc": n_mc, "dictionaries": dicts,
  "fit7_cc0_no_q": {"status": "conditional_on_oy_3_ra_4", "idx7": i7, "a": round(a7, 4), "b": round(b7, 4), "rmse": round(rm7, 4), "r2": round(r2_7, 6), "n_sorted_mc": n_s, "le_obs": le7, "p_cond": round(pc7, 7), "p_order": round(1/5040, 7), "p_uncond_ub": float(f"{pc7/5040:.3e}"), "oos_b941_oy_ra_p": round(2*(5/262)*(5/261), 6)},
  "b941_an_od_shared": any(p10_pairs[i:i+2] == ["an", "od"] for i in range(len(p10_pairs)-1)),
  "candidate_clusters": {"p10_R7C1": "tu(6?)-ut(8)-ra(4?): 84? or 684?; tu at p11#102", "sydney_1916": "oy(3?)-ra(4?)-on(2)-on(2)-ut(8)"},
 }
def yardley_1919_cross_edition_test(p10_pairs,p11_pairs,n_perm=400,seed=7140):
 """Compare Yardley's 15 Sept 1919 intercept (55x10L + 1x8L) against 1918 Ja via cyclic shift max-null."""
 p19=[g[i:i+2] for g in Y1919_G if len(g)==10 for i in range(0,10,2)]
 cc19=[p for p in p19 if p[0] not in VOWELS_6 and p[1] not in VOWELS_6]
 l19=collections.Counter(ch for g in Y1919_G for ch in g)
 p18 = p10_pairs + [p for p in p11_pairs if "?" not in p]
 anq = [c for c in ALPHA if c != "q"]; res = {}
 for dn, dl in [("cc0_no_q", sorted(a+b for a in anq for b in anq if (a in VOWELS_6) or (b in VOWELS_6))), ("cv_vc_no_q", sorted(a+b for a in anq for b in anq if (a in VOWELS_6) != (b in VOWELS_6)))]:
  N=len(dl); ix={c:i for i,c in enumerate(dl)}; v18=[0.0]*N; v19=[0.0]*N
  for p in p18:
   if p in ix:v18[ix[p]]+=1.0
  for p in p19:
   if p in ix:v19[ix[p]]+=1.0
  den=(math.sqrt(sum(x*x for x in v18))*math.sqrt(sum(x*x for x in v19))) or 1.0
  def mcos(bv):
   b=(-1.0,0)
   for sh in range(N):
    c=sum(v18[i]*bv[(i+sh)%N] for i in range(N))/den
    if c>b[0]:b=(c,sh)
   return b
  obs_c,obs_sh=mcos(v19); c0=sum(v18[i]*v19[i] for i in range(N))/den
  rng=random.Random(seed); ge=0
  for _ in range(n_perm):
   pv=v19[:]; rng.shuffle(pv)
   if mcos(pv)[0]>=obs_c:ge+=1
  res[dn] = {"N": N, "cos_sh0": round(c0, 4), "best_sh": obs_sh, "best_cos": round(obs_c, 4), "mc_p_max": round((ge+1)/(n_perm+1), 4)}
 return {"n_intact_10l": sum(len(g)==10 for g in Y1919_G), "n_pairs": len(p19), "n_distinct_pairs": len(set(p19)), "n_distinct_letters": len(l19), "q_count": l19["q"], "cc_pairs": cc19, "n_perm": n_perm, "shifts": res}
def shenbao_crib_screen(p94):
 """Screen May 1918 Shenbao Group B/A names, headcounts, cities, and dates against anchored #7140 pairs."""
 return {
  "on_eq_2_count": p94.count("on"),
  "wy_count": p94.count("wy"),
  "ko_count": p94.count("ko"),
  "od_si_15_positions": [i for i in range(len(p94) - 1) if p94[i:i+2] == ["od", "si"]],
  "od_od_si_go_115ken": any(p94[i:i+4] == ["od", "od", "si", "go"] for i in range(len(p94) - 3)),
  "od_si_uj_157": any(p94[i:i+3] == ["od", "si", "uj"] for i in range(len(p94) - 2)),
  "hamada_ij_wy_hit": any(p94[i:i+2] == ["ij", "wy"] for i in range(len(p94) - 1)),
  "x_ax_il_positions": [i for i in range(len(p94) - 2) if p94[i+1:i+3] == ["ax", "il"]],
  "group_b_dates": "Mukden 22 May -> Tientsin 24 May -> Peking 25 May -> Hankou 29 May -> Jinan 10 Jun",
 }
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--verify", action="store_true")
 ap.add_argument("--full", action="store_true")
 ap.add_argument("--out-json", default=None)
 args=ap.parse_args()
 here=pathlib.Path(__file__).resolve().parent
 parsed=parse_transcription_grid(here)
 p11_pairs=load_p11_pair_slots(here)
 payload=load_payload()
 p11_10=[g.lower() for g in P11_GROUPS if len(g)==10]
 joint_10 = parsed["all_10"] + p11_10
 p10_80 = [g[i:i+2] for g in parsed["all_10"] for i in range(0, 10, 2)]
 out={
  "target": "goto1918",
  "catalogue_id": "7140",
  "groups_visible_total": len(parsed["visible_all"]),
  "q_marks_in_transcription": parsed["q_stripped_count"],
  "doubtful_tokens_count": len(DOUBTFUL_TOKENS),
  "S_strict_clean": structural_analysis(parsed["strict_clean_10"], "S_strict_clean", seed=7140),
  "S_all_10letter": structural_analysis(parsed["all_10"], "S_all_10letter", seed=7140),
  "S_p11_10letter": structural_analysis(p11_10, "S_p11_10letter", seed=7140),
  "S_joint_p10_p11_10letter": structural_analysis(joint_10, "S_joint_p10_p11_10letter", seed=7140),
  "S_b13080295100_4": structural_analysis(B13080295100_4, "S_b13080295100_4", seed=7140),
  "S_satoru8": structural_analysis(SATORU_8, "S_satoru8", seed=7140),
  "structural_5plus5_p10": structural_5plus5(parsed["all_10"], "p10_all_10"),
  "structural_5plus5_joint": structural_5plus5(joint_10, "joint_p10_p11_10"),
  "fixed_ja_rowwise": fixed_skeleton(parsed["pairs_rowwise_garble_aware"]),
  "fixed_ja_colwise": fixed_skeleton(parsed["pairs_colwise_garble_aware"]),
  "dual_tier_p10_projection": dual_tier_projection(parsed["pairs_rowwise_garble_aware"], p11_pairs),
  "odd_group_edit_invariance": odd_group_edit_invariance(),
  "crib_lock_r2c2_r2c3": crib_lock_r2c2_r2c3(parsed["pairs_rowwise_garble_aware"], p10_80, n_perm=10000, seed=7140),
  "shenbao_crib_screen": shenbao_crib_screen(parsed["pairs_rowwise_garble_aware"]),
  "out_of_sample_tier2_bigram_validation": out_of_sample_tier2_bigram_validation(parsed, payload["mixed_lm"], n_perm=5000, seed=7140),
  "numeral_stride_and_2d_chart_test": numeral_stride_and_2d_chart_test(parsed["pairs_rowwise_garble_aware"], p11_pairs, n_mc=50000, seed=7140),
  "yardley_1919_cross_edition_test": yardley_1919_cross_edition_test(parsed["pairs_rowwise_garble_aware"], p11_pairs, n_perm=400, seed=7140),
  "sibling_p11_p28_alignment": sibling_alignment_stats(p11_pairs, run_null=args.full, n_null=300, seed=7140),
  "codebook_ordering_test": codebook_ordering_test(n_perm=1000, seed=7140),
  "relay_clause_overlap": {
   "p11_closing_101_111": p11_pairs[101:112],
   "p10_R1C2_R1C3_open": ["si","an","od","oj","us","fe","aj","ub","eg","ol"],
   "p10_R7C2_close": ["mi","ye","sa","zi","en"],
   "shared_closing_pairs_in_p10": sorted(set(p11_pairs[101:112]) & set(parsed["pairs_rowwise_garble_aware"])),
  },
  "numeral_polysemy_check": {
   "p11_285_flanks": [p11_pairs[2], p11_pairs[3:6], p11_pairs[6]],
   "p11_117_1_flanks": [p11_pairs[29], p11_pairs[30:33], p11_pairs[33]],
   "p11_117_2_flanks": [p11_pairs[69], p11_pairs[70:73], p11_pairs[73]],
   "shared_shift_pair": len({p11_pairs[2], p11_pairs[29], p11_pairs[69]}) == 1,
   "shared_unshift_pair": len({p11_pairs[6], p11_pairs[33], p11_pairs[73]}) == 1,
   "interpretation": "No explicit figure-shift/unshift delimiter flanks 285 and 117x2; supports dual numeral/prose assignments (or context-determined digit mode) within a single table.",
  },
 }
 if args.full:
  out["controls_n20"] = run_full_battery(parsed, payload, n_ctrl=20, seed=7140)
 txt=json.dumps(out,indent=2,ensure_ascii=False)
 if args.out_json:
  pathlib.Path(args.out_json).write_text(txt + "\n", encoding="utf-8", newline="\n")
 sys.stdout.buffer.write((txt + "\n").encode("utf-8"))
 sys.stdout.buffer.flush()
if __name__ == "__main__":
 main()
