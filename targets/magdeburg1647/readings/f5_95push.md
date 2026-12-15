# f.5 (Nr. 530 frame 8), "1647 ad Diarium No. 31": image-verified 95%-push reading (2026-12-14)

By William L. L. Williams V (with Google Gemini and Claude), building on Malcolm McBratney's R5/SP2 work (3-4 Dec 2026). **Leave promotion to `"read"` and `reading_review` to maintainers.**

Inputs:
- Frozen key `key.tsv` (unchanged, 12/12 reciprocal pairs).
- Native-resolution LASA open-archive scan `Nr. 530 frame 0008` (`2500x2322`, `https://recherche.landesarchiv.sachsen-anhalt.de/images/A_1/Nr_530/max/A_1__Nr_530__0008.jpg`) and clear draft `Nr. 529 frame 0875` (`2500x2211`, `https://recherche.landesarchiv.sachsen-anhalt.de/images/A_1/Nr_529/max/A_1__Nr_529__0875.jpg`).
- Image-verified fixes in `transcription_fixes_image_only.tsv` (File A); unapplied candidates quarantined in `candidate_fixes_unapplied.tsv` (File B).

Measure (exact baseline denominators preserved):
- Cipher words alone: baseline `51/54 = 0.9444` -> post-fix **`53/54 = 0.9815`** (bar `ceil(0.95 x 54) = 52`, +1 word to spare).
- With the 4 valued Catalogus name signs as units: baseline `55/58 = 0.9483` -> post-fix **`57/58 = 0.9828`** (bar `ceil(0.95 x 58) = 56`, +1 unit to spare).
- Resolved holes (+2 sure words): `fhnel` -> `:/ hnel` = **undt** (leading glyph is the chancery `:/` opening bracket, paired with closing `/:` on the very same line); `erdnfd` -> `trdnfd` = **lieffe** (initial crossed `t` = `l`, corroborated by clear interlinear `lieffe` in Nr. 529 frame 875).
- Still open (1 word, quarantined in File B): `bre` (`[?sie]`, draft has `die`).

## Reading

{(alpha) ... Discoursen} die iungst uberschickte beyde Schreiben <sign: Graf Trautmansdorff> an <sign: Kays. Mayt.> undt Pater
Mulmans an dero Beichtvater, undt dieses zwar in originali communiciret, {mit vermelden, das} dieselben ohngefehr bey Eger
intercipiret worden. {So were} etwas contra praeliminaria lieffe {undt die ... wegen} dessen nicht gern Wort haben wolten.
{Nichts destoweniger aber ... were, das man} [?sie] bekomen hette undt die Intention daraus erkennen {mochte: Gestalt dann auch
noch andere} privat Schreiben undt insonderheit eines von <sign: Secretarius> Schrödern, welches fast noch schlimmer als des
<sign: Cammer-Secretarius> darbey {gewesen ...}.

## Image-verified fixes (File A)

| baseline (R5) | fixed | decode | native crop `(x,y,w,h)` | glyph `(x,y,w,h)` | evidence |
|---|---|---|---|---|---|
| `fhnel` | `:/ hnel` | `ufdt` (`undt`) | `(1750,920,250,85)` | `(1800,920,22,46)` | Two stacked vertical dots + straight diagonal slash with zero top hook/crossbar/bottom hook; paired with closing `/:` on same line `(2245,910,21,50)` and distinct from same-line `f` in `rf`/`girorfztr`; Nr. 529 fr. 875R margin opens `+ :/` before `undt` |
| `erdnfd` | `trdnfd` | `liefne` (`lieffe`) | `(1580,1020,250,75)` | `(1602,1058,16,15)` | Crossed horizontal bar at `y=1062` across upright stem (`t` = `l`, not open `e` = `d`); corroborated by interlinear `lieffe` at `(1980,852,70,23)` in Nr. 529 fr. 875R |

**Content not first** (Nr. 529 frame 875 has it in clear). f.5 was a key training text.
