# fol. 6v (the slip labelled "f.7"; Nr. 530 frame 11 left), second page of "1647 ad Diarium No. 32": image-verified 95%-push reading (2026-12-14)

By William L. L. Williams V (with Google Gemini and Claude), building on Malcolm McBratney's R3/SP2 work (3-4 Dec 2026). **Leave promotion to `"read"` and `reading_review` to maintainers.**

Inputs:
- Frozen key `key.tsv` (unchanged, 12/12 reciprocal pairs).
- Native-resolution LASA open-archive scan `Nr. 530 frame 0011` (`2500x2348`, `https://recherche.landesarchiv.sachsen-anhalt.de/images/A_1/Nr_530/max/A_1__Nr_530__0011.jpg`) and clear draft `Nr. 529 frame 0882` (`2500x2165`, `https://recherche.landesarchiv.sachsen-anhalt.de/images/A_1/Nr_529/max/A_1__Nr_529__0882.jpg`).
- Image-verified fixes in `transcription_fixes_image_only.tsv` (File A); unapplied candidates quarantined in `candidate_fixes_unapplied.tsv` (File B).

Measure (exact baseline denominators preserved):
- Cipher words alone: baseline `77/82 = 0.9390` -> post-fix **`79/82 = 0.9634`** (bar `ceil(0.95 x 82) = 78`, +1 word to spare).
- With the 10 valued Catalogus name signs as units: baseline `87/92 = 0.9457` -> post-fix **`89/92 = 0.9674`** (bar `ceil(0.95 x 92) = 88`, +1 unit to spare).
- Resolved holes (+2 sure words, zero emendation on either): `ugf` -> `ugif` = **Horn** (`Gustaf Horn`, scribe self-correction after struck `ugf`, corroborated by `Horn` at the start of the next line in Nr. 529 frame 882); `fotdrqu` -> `:/ otdrqu` = **gleich** (leading glyph is the 17th-century chancery `:/` opening bracket, not `f`).
- Still open (3 words, quarantined in File B): `apdefd` (`[?zweene]`), `cerltd` (`[?dritte]`), `ygfdn` (`[?cönen]`).

## Reading

[continues the recto] Obstination nie dazu gelangen können, undt also die Schuldt nicht an ihme {gewesen. Darumb, er hette} sowol
exemplo der Portugesischen undt <sign: Frankreich> <sign: legati>schaft als ihm eignem {befunden, das es} nicht allzeit gut sey,
wan [?zweene], praesertim in pari autoritate constituti, <sign: legati> {waren: Dahero er wunschen mochte, das} ihrer entweder
nur einer, oder noch der [?dritte] darbey sein mochte, der die wiedrigen Humeurs gleich <sign: Longueville> (Longe uille)
zwischen <sign: Conte d'Avaux> <sign: Servien> temperiren [?cönen]. {Wie dann, ob schon derjenige, was dieser tagen, als wann}
<sign: Oxenstierna> nach <sign: Schweden> gehen undt an dessen Stat Gustaf Horn heraus komen wurde, {mir} <sign: Salvius>
{privat discoursweise: hette er doch} nicht allein dessen Verstandt undt Qualitaten, sondern auch moderationem animi geruhmet,
{undt darfur gehalten, das} derselbe sich zu <sign: Salvius> nicht ubel schicken {wurde}.

## Image-verified fixes (File A)

| baseline (R3) | fixed | decode | native crop `(x,y,w,h)` | glyph `(x,y,w,h)` | evidence |
|---|---|---|---|---|---|
| `ugf` | `ugif` | `horn` (`Horn`) | `(720,1170,360,85)` | `(955,1203,8,17)` | Scribe struck `ugf` at `(850,1192,55,51)` and rewrote `ugif` inserting `i` (`r`) identical to `i` in `udizhb` at `(1027,1203,9,17)`; Nr. 529 fr. 882L has `Horn` at `(760,1455,70,35)` |
| `fotdrqu` | `:/ otdrqu` | `gleich` | `(1120,995,280,85)` | `(1252,978,26,47)` | Two stacked vertical dots + straight diagonal slash with zero top hook/crossbar/bottom hook (contrasting with `f` in `frd`/`fgqu`); matches `:/ ... /:` brackets in Nr. 529 fr. 882L margin and Nr. 530 fr. 8 L3 |
| `apdefl` | `apdefd` | `zwedne` (open) | `(560,840,260,80)` | `(714,862,17,34)` | Final glyph is closed-bowl ascender `d` matching pos 3 `d` `(675,862,13,34)`; pos 4 stays `e` (File B) |
| `qgfdn` (2nd) | `ygfdn` | `konef` (open) | `(550,1085,250,80)` | `(655,1112,15,30)` | Initial glyph is open-V `y` (`k`) matching `y` in `bqurqydn` `(1265,1365,20,33)`; pos 5 stays `n` (File B) |

**Content not first** (Nr. 529 frame 882 has it in clear).
