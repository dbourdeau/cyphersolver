# Settled transcription (T1 and blind T2 compared, differences settled on the image, 9 Dec 2026).
# Tokens: groups; ',' ';' are written separators (word breaks as the clerk wrote them); dots omitted.
# Sign names as blind2/T2_signs.md ([QSIGN] of T1 = [BOXHASH] of T2).
# For 4298: G1 = pencil letter over each group as read by T1, G2 = as aligned by T2 ('-' none, '?' not alignable).
CIPHER = {
'4298': [
 ("L01","lb fm oo , 55 df db nl , 14 7 lr , 9 HASH 18 x LOOP 12"),
 ("L02","rx RSTROKE , zz 8 DASHC , nl or zl 4 gr DASHC hr 6 lr , WAVE 4 , dl"),
 ("L03","x 44 CARET xx 7 , 44 DASH HASH dx 18 rx or RSTROKE , XBAR v 4 ,"),
 ("L04","BOXHASH 6 44 , PLUS 12 PHI DASH xx 11 , rx 4 lr hl 4 nl DASH 9"),
 ("L05","RSTROKE rx , WAVE or , 1 DASHC LOOP 6 9 zl xz dl x DASH lr 7 HASH"),
 ("L06","dx ; or 5 , PHI 4 xz , zz nx 4 1 , 44 DASHC nl , x gb hl"),
 ("L07","4 PHI rx nr HASH nl , WAVE 6 , gr 1 DASH lr 12 dl ; 2 8 DASHC , 6"),
 ("L08","BOXHASH HASH 44 RSTROKE xx , 7 HOOK xx , SECT DASH 44 lr or , DASH , RSTROKE 4 nl ,"),
 ("L09","PHI or db DASHC hr bz 4 ; zz 8 4 , lr or , nr DASHC RSTROKE lz PHI ux"),
 ("L10","7 , DASH zl 6 9 lr 18 x PLUS 8 xz lr DASHC HASH dx ; 4 , zz v"),
 ("L11","DASHC 6 CARET 1 rx 44 12 LBAR , 18 6 gb or , DASH lr x , 55 DASHC 18"),
 ("L12","DASH 22 or , WAVE rx , nr x rl 12 WAVE 7 , hl 8 19 5 xz LOOP"),
 ("L13","nr DASHC , SECT 6 PHI PLUS v CUP 7 dl ; 4 , 55 lb x HOOK , 32 HASH 1"),
 ("L14","lz 8 45 rx 5 , XBAR nx or 1 , db nx 4 PHI nl 7 , or , 6 gr"),
 ("L15","nl DASH lr xz 5 , dl pl or , COMB 7 PHI DASH , rx , rl xx 9"),
 ("L16","PLUS 7 WAVE or , 51 , 55 pl 22 , on 15 hl"),
],
'4316': [
 ("L01","LOOP HASH 9 bz 7 gb 6 lr , ur 4 , PHI 6 55 hl or nl , DASH"),
 ("L02","gb rx BOXHASH pl DASH HOOK , 7 , hr 4 db xx zl CROSSY rx lr 7 HASH"),
 ("L03","dx"),
],
'4296': [
 ("L01","DASH 44 , SECT 6 bz 4 BOXHASH LOOP CROSSY 7 lr ,"),
 ("L02","WAVE xx , zl 6 hr 18 xz 9 or hr PLUS 4 , or 44 bz rx 6 dx , gb"),
 ("L03","nx CROSSY , LOOP 12 HASH lr 7 44 , ur DASH , db PHI DASH 9 , WAVE 4 , CROSSY hr COMB"),
 ("L04","5 8 or BOXHASH 3 xz 7 , zz ux or , DASH , CROSSY BOXHASH CUP dl 7 18 or"),
 ("L05","nl PHI rx , rl 7 CROSSY , PLUS 4 nl , 9 rx , 7 gb 4 PHI 12 LOOP rx ;"),
 ("L06","4 , pl or , hl 6 nl , 12 lr 44 xx , 2 8 or , ur 4 lr or"),
 ("L07","zb 7 6 dx , DASH 45 xx PHI 7 , rx , 7 gb CROSSY lr DASH 22 or ,"),
 ("L08","WAVE 6 , BOXHASH HASH lr 44 xx , DASH 55 xx , 20"),
],
'4297': [
 ("A1","bz 7"),
 ("A2","PLUS xz lr LOOP pl 4 lb COMB ,"),
 ("B1","LOOP HASH gb , 6 , SECT PHI CROSSY BOXHASH 3 xz hl or , 22 DASHC , dl CROSSY"),
 ("B2","or rl 4 hr"),
],
}
# Pencil over 4298 groups (separators excluded), one char per group. 'X' = pencil cross, '-' = none, '?' = not alignable.
G1 = {  # T1 reading
 "L01":"XXXXXgr-asnotici", "L02":"asquerecebemosdel", "L03":"isboasao-taesque",
 "L04":"nostirao-aesperan", "L05":"cadereconciliasao", "L06":"-elreiquerserimp",
 "L07":"eradordobrasilqueo", "L08":"nossoamopasseaser", "L09":"regentequesedestru",
 "L10":"aaconstituisao-equ", "L11":"eobrasiltomeasimet", "L12":"adedadividapublic",
 "L13":"deportugalemfimpor", "L14":"tugalquerguerraeob", "L15":"rasillhefaraavon",
 "L16":"tade-------",
}
G2 = {  # T2 alignment (blind2/T2_transcription.txt A-lines), same normalisation
 "L01":"XX---gr-asnotici", "L02":"asquerecebemosdel", "L03":"lsboasao-taesque",
 "L04":"nostirao-desperan", "L05":"caderecomendiasao", "L06":"-elheiquerdarrmp",
 "L07":"iradordobrasilqueo", "L08":"nossoamopa???????", "L09":"regenteque-sdel???",
 "L10":"aaconstituisao-eam", "L11":"?obrasiltomea?emet", "L12":"adedadini????????",
 "L13":"deporteg?eem???por", "L14":"tugalquerqueriaepo", "L15":"????????????????",
 "L16":"tade-------",
}
