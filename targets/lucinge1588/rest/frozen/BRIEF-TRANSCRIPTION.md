# Sign-by-sign transcription, French letter of 1588 (BnF Italien 2242)

You are a transcriber. You write down SHAPES, never letters or words. Do not try to decode, do not look for a key, do not open any other file of the project than those named here, do not open the web.

Sign chart (neutral labels): <sign chart, private: cut from the BnF images> — read it first.
Images, 7 overlapping horizontal bands per page (band y step 720 px, height 950 px, so the bottom lines of one band are at the top of the next): <local folder>/<page>_<1..7>.jpg . They are still being downloaded: wait (Bash sleep up to 100 s, repeat) until the bands you need exist and are non-empty.
Zoom when needed (region x,y,w,h in native pixels; w and h small; ONE request at a time, sleep 2 between requests, stop at any 403/429):
curl -s -o OUT.jpg "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b100387843/f<VIEW>/<x>,<y>,<w>,<h>/1500,/0/default.jpg"
Band <s> of a page covers x0 .. x0+3700, y 800+720*(s-1) .. +950, shown at 1500 px wide (1 image px = 2.467 native px). VIEW and x0 per page:
126r 116 4950 | 126v 117 1000 | 127r 117 4650 | 127v 118 950 | 128r 118 5000 | 128v 119 1080 | 129r 119 4750 | 129v 120 1050 | 130r 120 4900 | 134r 124 5200 | 135r 125 5120 | 135v 126 1020 | 136r 126 4580 | 136v 127 950 | 137r 127 5080 | 137v 128 1080 | 138r 128 4700 | 138v 129 850 | 139r 129 5050 | 139v 130 1200
Put zooms in a new sub-directory of <scratch folder>/ . Half-line zooms (w 1850, h 950) are recommended for dense pages: they show the shapes at twice the size.

Easily confused, look twice:
- M (triangle standing on its base) / S1 (triangle pointing down) ; Q1 (box with a tail at its right, open under) / S1 ; B1 (closed box) / B2 (box with a gap or a side stroke) / D2 (box with a stick on top) / E2 / E1 (E1 has a long overbar) ;
- C1 (three sides, open below, angular) / C2 (round arch) / U (round cup) / N (script n with two legs and exit stroke) / B3 (angular cup) ;
- A1 (I shape with two bars and a foot) / A2 (upright crossed by two bars) / I (plain capital I) / P (plain cross) / H (#) / K (x crossed by a bar) ;
- D1 (stick with round loop at its foot) / D3 (delta, hook to the right, sometimes a long bar over the next signs) ;
- X1 (x) / X2 (w-like or "ur" shape) / W (omega) ; L (lambda) / V (v) ; J (small hook open to the left) / 3 / 2 / Y2 (2 with a horizontal tail) ; F1 (small loop on a stem) / R1 (narrow A with a tail) ; T1 (upside-down T) ; h ; Z ; Y1 (alpha) ; G1 ; G2 ; O (theta) ; R2 ; 0 (bold D shape).

Output: one UTF-8 text file per page, name <page>.txt. One manuscript line = one output line: `L01: ` then the labels separated by single spaces. Rules:
- numbers written as Arabic figures (e.g. 42, 93): n42, n93 (keep a dot: n26.). Beware: the sign 2 and the sign 3 also occur alone as signs; two figures close together forming a number, usually bigger and round, are n##.
- clear text (ordinary French handwriting): <clear words as you read them> between < >.
- doubtful sign: best label followed by ? ; illegible: ?? ; struck-out: [x]; a sign that is not on the chart: *a short shape note without spaces, e.g. *y-with-dot.
- brackets ( ) and marginal or interlinear notes: ( and ) as tokens; a line starting `M:` for margin lines, placed at the end.
- Do not skip, do not regularise, do not count on the sense. Never leave out a line: if two bands show the same line, write it once.
After each page, compare the first and last 5 signs of each line with the image again and count the lines.
Write each page file as soon as it is done. No rm, no overwriting of files that are not yours. Final report: at most 10 lines (pages done, number of lines per page, places in doubt).
