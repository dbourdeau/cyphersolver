# Michelozzi to Lorenzo, 4 Nov 1483 (MAP LI 270): cipher runs and glosses, A0714 and A0715

Method: Python/PIL crops. Each strip was background-normalised (grey minus an 8-px Gaussian background, percentile stretch, 0.5 px blur), then upscaled 2-6x. Crops are in this folder.

**Limit, stated once.** The scans are 1272 px wide and heavily JPEG-compressed, with 8x8 blocks clearly visible. The text x-height is about 8-10 px. Above about 4x, upscaling only magnifies the blocks, so the best readings came from 3-4x. At this resolution:

- 9 vs g cannot be told apart.
- + vs ‡ can be told apart only where the dots are large.
- The faint interlinear glosses can be read only where the ink is dark (A0715 y≈930 and y≈1475).

The A0714 last-line gloss is not legible. All x/y values are image pixels, ±5 px.

Full scan: both pages were tiled at 2x (640x300 tiles) and every line was inspected. Each cipher-like spot was then cropped at 3-5x.

---

## RUN 1: A0714, last line (baseline y≈1745; ink y≈1728-1760)

(The brief's y≈1690-1720 is the line above, which is clear text. The run is on the very last line, just above the lower edge.)

**(1) Context.** The line opens with the clear word "La" (x 92-115). The run follows directly. It ends with a full stop at x≈817. After it comes "–", then a large G/Q-like letter with a superscript "r" (x≈835-875), then clear text (approximately "...tempo(?) a vo[...]", not certain) to x≈1100. The line above is clear text (y≈1700-1715) and has no cipher.

**(2) Signs** (x range in px):

| # | sign | x |
|---|------|---|
| 1 | [9/g] | 138-146 |
| 2 | [‡/π] (an x-like cross with a horizontal bar; dots not visible) | 150-166 |
| 3 | ÷ (bar with a dot) | 180-195 |
| 4 | [l/ſ] (tall slanted stroke) | 204-212 |
| 5 | π (top bar on two legs) | 214-232 |
| 6 | φ (c+ɔ crossed by a long vertical) | 238-256 |
| 7 | – (long bar; possibly the tail of 6) | 256-272 |
| 8 | [11/u/ll] | 274-286 |
| 9 | [‡/ħ] (a 5/ʒ-like body with a cross above) | 298-310 |
| 10 | [σ/barred o] (o with a top flourish) | 314-328 |
| 11 | [h/ħ/ç] | 340-352 |
| 12 | – | 354-362 |
| 13 | [τ/7/π] | 366-378 |
| 14 | [c/ε] | 380-388 |
| 15 | [g/8/9] | 390-404 |
| 16 | ÷ (bar with dots; dots mainly below) | 418-436 |
| 17 | 7 | 446-456 |
| 18 | + | 462-478 |
| 19 | ÷ | 486-503 |
| 20 | [≈/~] (long bar with a hump) | 513-547 |
| 21 | b (clear, heavy) | 553-567 |
| 22 | barred a (a crossed by a horizontal bar running into the neighbours) | 575-605 |
| 23 | n | 610-627 |
| 24 | + | 637-655 |
| 25 | [σ] (small curl with a long flat top stroke) | 668-697 |
| 26 | [11/u] | 700-710 |
| 27 | 6 | 717-728 |
| 28 | [6/b] (heavy loop on top) | 730-745 |
| 29 | [c/e] | 747-760 |
| 30 | φ (long vertical from above the line to below it) | 770-787 |
| 31 | [9/q] | 792-807 |
| 32 | . | 817 |

The whole run: `[9/g] [‡/π] ÷ [l/ſ] π φ – [11/u] [‡/ħ] [σ] [h/ħ/ç] – [τ/7] [c] [g/8] ÷ 7 + ÷ [≈/~] b ā n + [σ] [11/u] 6 [6/b] [c/e] φ [9/q] .`

Signs 26-28 may be the numerals "1166" or "166". 26 cannot be told apart from u/11.

**(3) Gloss.** No gloss above the run (the interlinear space above holds only descenders from the line above). There is a very faint line of small writing **below** the run, at y≈1757-1772, between the run and the paper edge. It may be the decipherment or show-through. It is not legible. Only scattered minim letters show, with a possible "a" near x≈120 and x≈300, and no word can be made out. Gloss letters: `? ? ? ...` (illegible).

**(4) Gloss extent.** The faint lower writing runs from x≈100 to x≈525. Its start lies under signs 1-2 (after "La") and its end under sign 20 [≈/~]. Nothing visible lies under signs 21-31.

**(5) Superscripts and numerals.** There are no superscripts on the signs. The possible numerals are 7 (sign 17) and "11 6 6" (signs 26-28), as noted. In the clear text after the run, the G/Q-like letter carries a superscript "r".

---

## RUN 2: A0714, y≈1290 (a single code group with a gloss)

**(1) Context.** The line reads approximately "...[i]ntentione(?) [...] e[t]/ef ." (the clear text is uncertain), then the group, then ":" and "la m[...]" (clear). The line above ends "...remunerate(?)", y≈1240.

**(2) Signs:** `9 9` (x 320-350; both have descenders, 9 vs g undecidable), followed by ":" at x 361. Just before them, at x 275-295, is "ef." or "e g." This may be clear text "e[t]" or a third sign [g]; it is uncertain.

**(3) Gloss:** `d e l  s .  R ᵉ`, i.e. "del s. Re" (the e is raised, as an abbreviation). It is small and fairly clear, at y≈1268-1278.

**(4) Gloss extent.** The gloss runs from x≈315 to x≈395. The first letter "d" stands over the first 9. The last letters "Rᵉ" (x≈375-395) stand past the second 9, over the ":" (x 361) and the start of "la".

**(5) Superscripts and numerals.** None on the group. The group itself looks like the numeral pair "99".

---

## Other spots on A0714 (checked, not cipher)

- **y≈1185.** "...potria venire 4000(?) duc[ati]..." (x≈300-420). A numeral in clear text, followed by "duc.", with no gloss.
- **y≈1330.** "...una cosa. Io. ef(?) ic, ser[...]". The letters look Latin and cursive, and probably belong to the clear text. There is no gloss.
- **y≈920.** "e a gli [inostri/lucesi?] ..." is underlined from x≈360 to x≈437. There are no cipher signs and no gloss.
- **y≈20 (top line 2).** "...di L. 6.200..." (x≈1210-1260). A sum in clear text.
- No other cipher signs were found on A0714.

---

## RUN 3: A0715, y≈947 (baseline; ink y≈932-962). The "980" run

**(1) Context.** Before the run: "Nella causa della ...nestra(?) ma detto che" (x≈430-565). Next comes "Bo" (x 588-612), which may be a clear abbreviation or the first two signs. After the run: the long dash "—" (x≈862-905), then clear text "o che no(n) c'e nero(?) ..." (approximately).

**(2) Signs** (x range in px):

| # | sign | x |
|---|------|---|
| 0 | [B o] (may be clear text) | 588-612 |
| – | a superscript-like "ᵛ/√" mark, above the line | 617-632 |
| 1 | x (or χ) | 637-647 |
| 2 | o | 647-652 |
| 3 | [g/9] (open descender) | 655-663 |
| 4 | 7 | 668-677 |
| 5 | [a/barred a/đ] (a whose stem rises up-right; may be crossed) | 688-700 |
| 6 | m | 710-726 |
| 7 | [i/ı] (minim, possibly the end of m) | 729-733 |
| 8 | [tt-barred/lt] (a tall l-like stroke plus t, i.e. a "tt" ligature) | 738-748 |
| 9 | o | 750-756 |
| 10 | [#/barred tt/‡] (two short verticals crossed by a horizontal) | 764-775 |
| 11 | 2 (with a long hooked top) | 785-800 |
| 12 | o (possibly σ with a flat top; not certain) | 805-815 |
| 13 | [f/ſ] (long descender with a crossbar) | 824-836 |
| 14 | 9 | 840-852 |
| 15 | 8 | 854-868 |
| 16 | 0 (o vs 0: written like the earlier "o"s but grouped with 9 8, so read as the numeral 0) | 874-886 |
| – | — dash (line filler or end mark) | 888-905 |

The whole run: `[Bo] ᵛ x o [g/9] 7 [a/ā] m [ı] [tt] o [#] 2 o [f/ſ] 9 8 0 —`

**(3) Gloss A.** Small, darker brown, above signs 1-9, at y≈925-935. Letter by letter: `m i l l e   [d/b/f] u [c/g] [a/o] [t?] [i/d]`. "mille" is clear. The second word starts with a letter whose stroke falls below the line (a looped d, or b/f). Then "u". Then a letter with a descender ([c/g]). Then [a/o], then a final letter with a rising stroke ([ti/d]). This fits "ducati" but does not prove it.

**(3') Gloss B: "la ambr", underlined.** At y≈905-915, x≈775-890, there are the dark letters `l a   a m b [r/a]`, followed by a "~" stroke. They are underlined (underline at y≈928, x≈776-895). The underline runs directly over signs 10-16 (# 2 o f 9 8 0).

Note: "la ambr" stands at the baseline level of the line above, at its end ("...Io no(n) ho may sentito a lui [faint word] la ambr~"). Its ink looks like the main hand. So it may be the end of that clear line, underlined, rather than an interlinear gloss.

Between "a lui" and "la ambr", at x≈675-770, y≈905, there is a faint, lighter word. It may read q[ue]sta / q[ue]lla / sopra..., but it is illegible.

**(4) Gloss extent.**

- Gloss A runs from x≈640 to x≈755. The first letter "m" stands over sign 1 (x). The last letter stands over sign 9 (o), just before sign 10 (#).
- Gloss B and its underline (x≈775-895) stand over signs 10-16.
- Nothing stands over "Bo" and the ᵛ mark.

**(5) Superscripts and numerals.**

- The ᵛ/√ mark at x 617-632 is raised to about x-height-plus, between "Bo" and sign 1. It may be a superscript on "Bo" or a code mark.
- The numerals are "980" (signs 14-16), "2" (sign 11) and "7" (sign 4).

---

## RUN 4: A0715, y≈1505 (baseline; ink y≈1490-1515)

**(1) Context.** Before the run: "Ser Giovanni Bentivogli minaccia" (x≈40-470). Then comes a faint, lighter word (x≈525-610) that looks roughly like "ħg[?]ple" / "ngnle". It may be a deleted clear word or faded signs, and it is illegible. A long flourish runs into the run. After the run: "...Sbozz[...](?) ... molto(?) ... che [...]" (clear).

**(2) Signs:** `m (647-660) [ı] (660-665) [σ/barred o/θ] (665-677; a dark filled o with a bar) – (680-688) [ç/3/z] (690-705; 3/z with a tail) : (708-712)`. Then, after a gap, `[ꝗ/&/δ] (745-765; a curl-headed sign)`, which may belong to the run or be the start of the clear text.

The whole run: `m ı [σ] – ç : [ꝗ?]`

**(3) Gloss:** `i n [n/u] [y/q/i] [a/o] [c/t] [t?] e`, with a large final "e" and a flourish. It reads like "innyate" / "inuiate", and the brief's "innocte" is also possible. It sits at y≈1470-1480.

**(4) Gloss extent.** The gloss runs from x≈555 to x≈643. Its first letter stands over the faint word (x≈555), not over the signs. Its last letter "e" (x≈630-643) ends just before sign 1 "m" (x 647). So the gloss lies over the faint word, not over "mı[σ]–ç:".

**(5) Superscripts and numerals.** None.

---

## RUN 5: A0715, last line (baseline y≈1752)

**(1) Context.** Before the run: "...legame(?) a Venezia(?) che p[er]ve[n]tu[ra](?)" (x≈60-505). After the run: "[le/&] me^o vie(?) a[...] nel [...] di novembre(?) 1483." (x≈730-1250). There is a superscript "o" on "me".

**(2) Signs:** `— (510-550) + (562-583) [n/ıı] (592-603) – (608-622) [a/barred a/∆] (625-642) – (643-650) [đ/ꝺ] (652-665; d with a looped or barred ascender) — (672-700) – (705-725)`

The whole run: `— + n – [ā] – đ — –`. The dashes may be separators or filler.

**(3) Gloss:** none seen.

**(4)** Not applicable.

**(5) Superscripts and numerals.** None on the signs. The clear dateline ends in the numeral 1483.

---

## Possible single signs on A0715 (low confidence)

- **y≈1285, x≈877-894.** One sign that looks like ꝛ, σ or n, in the text "...che fa(?) madre [X] y questo solo, havendo che vuole...". Above it, at y≈1262-1270, x≈865-902, is a very faint small group, roughly "[?]q[y]i" (perhaps "dixe"?). It is illegible, and both may be show-through. A curved stroke under it may also be show-through.
- **y≈1180, x≈532-545.** "...del Card.le Ascanio(?) [T]home g. Io intesi(?)...". A lone "g/q" after "Thome", with no gloss. It is probably clear text.
- **y≈1620.** The line begins "~ . W[u/in] ch[e] m[e] q[ue]sto ..." (x 60-300). Later comes a "ġ" (g with a dot above) at x≈617-640, before "uno questo pezzo.". There is no gloss and no run of cipher signs; this is probably all clear text. "che me" is at x≈176-240 and is followed by ordinary script, not signs.

## Other spots on A0715 (checked, not cipher)

- **y≈100.** "la n[ost]ra Ill.ma S." (x 480-560): the "S." looks like y.
- **y≈135.** "con v. ʒo." (x≈400-440). This is a ʒ with a superscript mark. It is probably an abbreviation in the clear text, but ʒ/ç is also in the sign list, so it is flagged here.
- **y≈650.** "una altra dieta /o/ a termine /o/" (x≈922-950 and x≈1105-1132). These are slash-o-slash marks around "o" ("or"). They are probably punctuation, not signs.
- **y≈1045.** "...S.or Virginio ... che sono Zappar[i](?)". "Zappar" carries an overline. No cipher.
- **y≈1650.** "...hoggi che V. S. Lʳᵉ p[er] ..." (x≈315-480). This is clear text: "V. S." = Vostra Signoria, and the "L" has a superscript.
- No cipher was found at y≈1050-1100 or y≈1350-1400 other than the items above. The nearest are RUN 4 at y≈1505 and the y≈1285 spot.
