# gonzaga1439 — Gianfrancesco Gonzaga to Cosimo de' Medici, "Sablo", 24 Jan 1439 (cat. 2946)

Status: read (key rebuilt from the contemporary interlinear decipherment of the sibling MAP XI 691-693 and applied to c. 215; 106 of 111 cipher words read as sure, measured, 95.5%; three doubtful words, one illegible word and code 66 open; written up 18 Dec 2026, raised from read in part by the fifth pass the same day)

- Target: ASF, Mediceo avanti il Principato, filza XI, c. 215 (MAP viewer image 432). 18 manuscript lines of clear
  Italian with about 420 cipher signs (31 distinct, measured on `cipher_tokens.txt`); signed "Johannes Franciscus
  Marchio Mantue"; dated "Ex Sablo die xxiiij Januarii 1439". No gloss on the leaf; neighbours 431 and 433 not
  decipherments (431 is the preceding letter, 433 the address/cover side at contact-sheet scale; not re-checked at 4x).
- Key source: sibling MAP XI cc. 346ff (images 691-694, lead 2947), Gonzaga to Cosimo, "Ex sito felici die ultimo
  decembris 1439", same sign set, with a contemporary interlinear decipherment in a small hand over some cipher runs.
- Earlier attempt: Jacob Houtrouw (issue #542, Nov 2026), sealed-plan letter-key rebuild from 691-694 applied to 432,
  failed the Italian score; he could count only 185 of 1,005 places at 1,272 px. Brice Dudout's claim (1-15 Dec 2026)
  has lapsed; nothing from him seen in the repo.
- Earlier decipherment, reported in PR #2612 (opened 17 Dec 2026, the day before this work began; taken into account on 22 Dec 2026): Jonathan Shobrook, working paper with transcription,
  key, raw decode and controls, Zenodo, 21 Nov 2026, CC BY 4.0 (doi 10.5281/zenodo.24426552). It rebuilds the key from the
  same glossed letter of 31 Dec 1439 and reads about four fifths of c. 215, one word in eight doubtful, seven groups
  unread. It is the first decipherment of this letter; the key and reading here were made without it. Brice Dudout
  compared it with his own key from the glosses: no conflict on a well-attested sign over 42 cipher words. The
  paper reads code 66 as men-at-arms; not checked here against the glosses.
- Prior art: web search 18 Dec 2026 found no edition or study of either letter; the catalogue vetting (15 Nov 2026)
  found nothing in DECODE, Tomokiyo, Lasry, the MAP inventory.

## Method and log (18 Dec 2026)

1. Images. archiviodistatofirenze.cultura.gov.it timed out on every request (connect timeout, four tries over about
   15 minutes, IIIF info.json and home page alike). Worked from the 900-px copies of images 431-433 and 690-695
   downloaded by the pucci1438 contact-sheet scan (`targets/pucci1438/img/f11/`), copied to `img/` with 2.4x strips
   (`s691_*`, ..., `s432_*`) and 4x crops (`z1-z3`, `c691_*`, `c432_*`). `img/` is NOT git-ignored: needs a rule.
2. Sign legend `LEGEND.md` (ASCII names, about 45 signs incl. numerals).
3. Transcription by Sonnet subagents: `transcription.txt` (c. 215, all 18 lines, uncertain list at the end) and
   `sibling_transcription.txt` (691-694, about 160 lines, with gloss attempts). Spot check of 215.1 and 215.4 against
   crop `c432_0.png` by the main agent: signs agree except small slips (215.1 an extra `T`); acceptable as a first pass.
   The sibling glosses in `sibling_transcription.txt` are mostly guesses (`?`) and must not be used without the image.
4. System (superseded below: it is a letter substitution). The glosses I could read myself at 4x on 691 lines 10 and 12 (crops z1, z3) sit over short groups:
   "quella" over one boxed sign, "comunita" over the group `E H W o D l : u ^ T`, "da milano" over four signs
   `l D o H`, "el Conte fr[ancesco]" over `X L H 3z`, "et del duca" near `Y # X 19`. Words take far fewer signs than
   letters, and Arabic code numbers (3z, 19, 46, 66, 68) stand for persons. So the system is a nomenclator with
   word/syllable signs and code numbers, not a letter substitution with homophones. This explains why a
   one-sign-one-letter rebuild (Houtrouw) could not score as Italian.
5. Match with c. 215. 215.1 has `X f u . M . E H W o D l : u ^ +`, the same sequence as 691.10 ("quella M[agnifica]
   comunita", i.e. Florence); the comunita group recurs in 215.5 and in 691.20, 23, 26. Code 19 occurs three times in
   c. 215 ("19 ogni di meglio", "chel 19", "19 ... rc"); in 691.12 it sits under the gloss "del duca", so 19 = the
   Duke of Milan is a candidate, unverified.
6. Clear text read (translation-en.txt): Pietro Cotta sent; Francesco da Landriano sent to the Count (Sforza); every
   day condottieri dispatched to be paid; the Magnificent Count Aluise (Luigi dal Verme?) back from Milan with money.

## Second pass, 18 Dec 2026 (ASF server back)

- Fetched 431-433 and 690-695 at native 1,272 px (IIIF full) and 432, 691-694 again with FIF `WID=1272&QLT=100`
  (`img/Q*.jpg`; info.json: native width 1,272, no larger level). Crops at 2.6x in `img/g/`.
- Sonnet re-read c. 215 at native size: `transcription_v2.txt` (about 13 changes on 9 lines).
- Sonnet gloss pass on 691 (+ 692 lines 1-7): `gloss_pairs.tsv`, 119 rows (12 high, 75 medium, 31 low). One gloss
  on 691.42 is spaced letter by letter ("o b s t a n t o n e" over `H o Y : u P g H D +`).
- Turning point: the letter-by-letter gloss gives H=o, :=t, u=a, D=n, +=e; applied to the groups glossed
  "comunita" (`E H W o D l : u`) and "conte" (`E H D : +`) it reads c-o-m-u-n-i-t-a and c-o-n-t-e letter for letter,
  three independent cribs agreeing. So the system is a letter substitution with homophones (P and D = n, : and g = t);
  the "one sign per syllable" impression (Houtrouw, and the gloss pass) comes from the small gloss hand being
  written loosely over the wider signs, not from a syllabary.

- Key built (`KEY.tsv`): 18 signs with a value from glosses and context (H o, D/P n, u a, : t, + e, E c, l/# i, W m,
  o u/v, Y r, ^ d, f s, L l, T e, g t/con, % r); OFF, q, X, O, C, w, B, |, X1 open or doubtful. Annealing
  (`work/solve.py`, `work/solve2.py`, it-cinquecento 4-gram, anchors from the glosses) over the sibling (5,600 signs,
  900-px pass) plus c. 215 agreed with the gloss values and proposed T e, OFF t, g t, % r. Unanchored runs settle on
  degenerate keys (too many i): the anchors are needed.
- Applied to c. 215 (`work/declines.py` -> `decryption_mech.txt`): 400 of 448 cipher signs get a value. Read words:
  quella M[agnifica] comunita (Florence), consideratione, [in]anci ... venna a la conclusione [de]l accordo [cum]
  veneciani, lo 19 ogni di meglio disposto?, tutto quello che vi era dato a d'intendere, volese mandare, a li vostri
  danni sono, vedemo che el, ce la volia dare. About 150 signs (a third) stand in words read as Italian
  (`decryption.txt`, `translation-en.txt`); 40 of them doubtful.
- The sibling decrypt (`python work/dec.py`) reads "el conte francesco dala mirandula" (691.14, with 19 = the code
  before it), "comunita", "facevano", "piacere", "intendemo", "alcuna", so the key holds on the sibling too.

## Third pass, 18 Dec 2026

- Sonnet gloss pass on 692-693 at native size: 123 more rows in `gloss_pairs.tsv` (rows 120-243). Values: OFF = p
  (about 25 words), X = que (9), w = de (6), # = che (4), B = che (3), C = da/de (5), ~ = o (6), 8 = tt (4),
  q = a (4) / v (2, a q with a cross below), I = a (6), ticked Pi = g (7), % = f (6), two-bar stroke = h (5);
  19 = duca (5 times); XXI| = danari.
- Main agent re-read c. 215 on the 1,272-px crops, lines 1-5, 7-9, 13-17 (crops 432_00L/R, 01L/R, 02L, 04L/R), with
  the key in hand. Corrections to the Sonnet transcription: `o‡‡` (p) and `‡‡` (che) are two signs; the ringed cross
  is the con- sign (Sonnet: f or ?); the barred Y is r; the ticked Pi is g; a barred -θ- (t) stands beside the plain
  -o- (u/v/b); the dashed -c- is r.
- The re-anneal of the open signs was not needed: the gloss values and the context fixed them (the anneal's % = r
  was wrong; the glosses give f, which reads "prefata", "far").
- Reading (`decryption.txt`, `translation-en.txt`): about 355 of 448 cipher signs (79%) in Italian words, 30 of them
  doubtful. Sentences: "e confortare quella M. comunita ... che vaglia havere bona consideratione inanci che venna a
  la conclusione de l'acordo con veneciani"; "nui trovemo lo [duca] ogni di meglio disposto"; "che'l [duca] volese
  mandare 66 a i vostri danni, sono frasche e busie"; "piu caldo e intento a proseguer questa impresa"; "no bisogna
  punto de cio haviati dubio"; "ce poresti far cosa piu grata ne de magiore obligatione".
- Codes: 19 = the Duke of Milan (glosses); 3z = Count Francesco Sforza (gloss 691.10 and 215.6 "al prefato Conte");
  66 unknown (Piccinino the candidate: the Duke's captain, sent against Florence's allies in 1439-40).

## Fourth pass, 18 Dec 2026

- Main agent re-read the remaining lines (215.9-12, 215.15-18) on new 3x crops of the 1,272-px image (img/r_aL,
  r_aR, r_bL, r_bR) with the full key. New readings: "vedemo el 19 ... piu caldo e intento a proseguer questa
  impresa anque"; "no bisogna puncto che de cio haviati dubio"; "che se non ce havese data quella gratia risposta che
  aspectemo, ce la voglia dare e non mancarne a questo nostro bisogno, che non ce poresti far cosa piu grata ne de
  magiore obligatione". The single double cross is "non" here (three times); "a questo nostro bisogno" fixes -o- = b
  again.
- The recurring "[curl] rc" after 19 and at clause ends is the plain "etc." (Tironian et + c), not cipher.
- Line-break word "CIR|CA" (215.13-14) read by correcting a plain L to the looped l (i).
- Codes 66 and 46: no gloss over either anywhere in 691-693 (gloss_pairs.tsv; the sibling's 46 at 693.24 and 47 at
  693.25 unglossed). The first digit of 215.8's code is 6 or 4. Context: 1438-39 Florence-Venice league against
  Visconti, Gonzaga on the Duke's side; Niccolo Piccinino, the Duke's captain-general, is the natural candidate for
  the man the Duke "would send to your harm". Unverified.
- Measure (`python work/measure.py` on decryption.txt): 111 cipher words; 95 read, 4 identified codes (19 x3, 3z),
  10 doubtful, 1 unread, 1 code open. Firm share 89.2%; with the doubtful words 98.2%. The 95% bar is met only if the
  doubtful words count.

## Key state

Complete enough for c. 215 (KEY.tsv): about 30 signs with values, including abbreviation signs (con, che, que, de,
non). A few signs have two readings that are probably two shapes merged in the transcription (3-like curl t/con/r;
q a/o/v; single double cross i/non; double stroke h/p). Codes: 19 = Duke of Milan, 3z = Count Francesco Sforza,
68 = Milano? (sibling), 66/46 open.

## Reading

c. 215 deciphered: 95.5% of its cipher words firm (106 of 111), 98.2% with the three doubtful ones (`decryption.txt`, `translation-en.txt`).
Gist: Gonzaga urges Florence to weigh matters before the accord with the Venetians is concluded; the Duke of Milan is
better disposed every day to Florence and to Count Francesco Sforza (Pietro Cotta and Francesco da Landriano sent);
the report that the Duke would send 66 against Florence is "frasche e busie": the Duke is intent on the enterprise
and paying his condottieri; Count Aluise is back from Milan with money; Gonzaga presses Cosimo for the favour and
answer he awaits.

## Transcription doubts

Checked by the solving agent on the 1,272-px image at 3-4x without overlay, against the decode under KEY.tsv
(`decryption_key.txt`, the key applied mechanically to `transcription_v2.txt`) and against the reading; lines 1, 4,
5 and 8 checked again for the write-up on new crops of image 432 (scratch crops, not kept). There is no independent
second transcription of c. 215 apart from the two Sonnet passes (`transcription.txt`, `transcription_v2.txt`).
- con-sign + % H Y -θ- u C + (215.1) - read: CONFORTARE (settled, fifth pass); checked: image (4x), decode, transcription; the signs are the 3-like curl, ÷, H, barred Ψ, barred θ, u, -c, +: ?-f-o-r-t-a-r-e; of the curl's three key values (t, con, r) only con- gives a word, and the same curl stands for con- in [con]clusione (215.3), where t and r also give no word
- E D u P E l (215.3 start) - read: INANCI (settled, fifth pass); checked: image (6x, contrast), decode, transcription; the first sign is the looped £ (l = i), with the descender of the p of "p[er]" in line 2 running through it; the c-curve to its left is the swash of that p, joined to the stroke through its descender, not a cipher sign; i-n-a-n-c-i; the claims reviewer (separate agent, 18 Dec) agreed but noted the stem coincides with the descender, so the l/E choice also rests on the sense (E gives "cnanci")
- B Y + o + Y u (215.4) - read: CHE RE VERA (settled, fifth pass); checked: image (3x), decode; che-r-e-v-e-r-a sign for sign, with -o- = v; the word division is the scribe's: a clear space between Ψ+ and -o-+Ψu on the image, so nothing is supplied
- + Y g + H (215.4 end / 215.5 start) - read: VERSO (doubtful); checked: image (5x), decode; the v is the last -o- of 215.4 (after disposto, whose barred θ = t is clear); the third sign is a ɔ-curl joined to the cross (one sign, written ɔ+), which the key does not value; the same joined ɔ+ stands where RISPOSTA needs s (215.15); s fits both, but the value rests on these two words only, so both stay doubtful
- : q o H X O (215.7) - read: TUTO QUELLO (settled, fifth pass); checked: image (4x), decode, transcription; the first q has the crossbar on its stem, the key's v (= u), and the third sign is the barred -θ- (t), not the plain -o-; t-u-t-o; the plain q after O is the o of quello (q = a/o in KEY.tsv)
- u Y # (215.8) - read: A I (i doubtful); checked: image (3x), decode; the middle sign is not Y but a hooked λ-like sign, unvalued in the key (a similar sign stands under the gloss "del" in 691.12, alignment unclear); "a li vostri" is possible; # (single double cross) here read i, elsewhere non
- E (215.10, first sign of CALDO) - read: c (settled, fifth pass); checked: image (7x), decode; set beside the E of 215.3: the same comb shape, not f; c-a-l-d-o
- Y0 (215.10, after CALDO) - read: ET (settled, fifth pass; was E, doubtful); checked: image (7x), sibling (8x), decode; a Y with no bar across its stem, unlike the barred r-sign; the same uncrossed Y carries the gloss "et" in 691.12 ("da milano et del duca"); now Y0 in the transcription and KEY.tsv
- E L Y | E u (215.13-14) - read: CIRCA (settled, fifth pass); checked: image (6x, contrast), decode, transcription; the L at the end of 215.13 has a hooked loop at the top (the looped l = i, as in 215.3), so c-i-r | c-a
- X1 Y l f ? (215.15) - read: RISPOSTA (doubtful); checked: image (6x), decode, transcription; r-i-s-[o‡‡ = p]-o-[ɔ+]-t-a: the bowl at the foot of the descender of "pregemo" is the o of o‡‡; the ɔ+ sign is unvalued (see VERSO)
- code 66 (215.8) - read: 66 (not 46; the two digits are alike on the 1,272-px crop); checked: image, decode, transcription; no value in the key; Sonnet v2 wrote 46

## Remaining gaps
- VERSO (215.5) and RISPOSTA (215.15), both on the joined ɔ+ sign - blocker: no-key-material; the sign has no gloss in 691-694, the only decipherment, and no key gives it; s fits both words
- I in A I (215.8), the hooked λ-like sign - blocker: no-key-material; unvalued in the key, no certain gloss in 691-694
- one cipher word in 215.14 after "la richesta nostra" (2-3 signs, a ticked Pi and a double stroke) - blocker: illegible; shape unclear at 1,272 px, the largest image the archive has
- code 66 in 215.8 - blocker: open-codes; no gloss over 66 anywhere in 691-693; Niccolo Piccinino is a context guess only

## Escalation
- [x] siblings: MAP XI 691-694 (the 31 Dec 1439 letter, same sign set) transcribed with its glosses (242 gloss pairs); neighbours 431 and 433 of c. 215 fetched, no decipherment slip
- [x] clear-pages: c. 215 has no gloss; 433 is the address side; no clear copy in filza XI
- [x] known-keys: Jacob Houtrouw's one-sign-one-letter rebuild from 691-694 (issue #542) failed the Italian score; the rebuilt key here supersedes it; Gabbrielli's Dieci di Balia alphabets (DECODE R5691-R5698) are private and not seen
- [x] print: catalogue vetting (15 Nov 2026: DECODE, Tomokiyo, Lasry GL.htm, MAP inventory) and web search 18 Dec 2026 found nothing; they missed J. Shobrook's working paper on c. 215 (Zenodo, 21 Nov 2026), reported in PR #2612
- [x] key-rebuild: key extended from the glosses (letter-by-letter "obstantone" 691.42, comunita, conte, and 242 word glosses) and anchored annealing (work/solve.py, solve2.py)
- [x] retry: every cipher line of c. 215 re-read at 3-4x with the full key (fourth pass); the ten doubtful words re-read at 3-8x with contrast and against the sibling (fifth pass): seven settled, three left (Transcription doubts)
- [ ] not tried: Archivio Gonzaga (Mantua), copialettere of January 1439, for a register copy (would settle the three doubtful words and code 66); web search 18 Dec 2026 found no digitized copy (ASMn inventories on inventari-san.cultura.gov.it, ASMn list of holdings 2023), so it needs the reading room
- [ ] stopped by the owner at 95.5% (18 Dec 2026): a search of 691-694 for glossed occurrences of the ɔ+ and λ signs was begun and stopped before any result

## Write-up (18 Dec 2026)

Written up as read in part, open avenues: 99 of 111 cipher words read as sure (89.2%, measured by
`work/measure.py`: 95 read, 4 identified codes, 10 doubtful, 1 unread, 1 code open; the read bar counts the doubtful
words as holes, so 12 holes). With the doubtful words the reading covers 109 of 111. The mechanical decode under the final key is `decryption_key.txt`; the reading
(`decryption.txt`) chooses among the values of multi-valued signs (-o- u/v/b, q a/v, the 3-like curl t/con/r) and
corrects transcription slips found on re-reading the image. No replay file yet.

## Fifth pass, 18 Dec 2026: the doubtful words

Each of the ten doubtful words re-read on the native 1,272-px image (img/Q432.jpg) at 3-8x with autocontrast, signs
compared with the same sign elsewhere on c. 215 and, for one, with the glossed sibling 691 (img/Q691.jpg). A word was
moved to read only where the image fixes every sign and the key (KEY.tsv) then gives the word with nothing supplied.
Settled: CONFORTARE, INANCI, RE, VERA, TUTO, CIRCA (image), ET (a separate uncrossed Y, glossed "et" in 691.12; added
to KEY.tsv as Y0, transcription_v2.txt 215.10 and work/decode_v3.py changed, decryption_key.txt regenerated). Left:
VERSO and RISPOSTA (the unvalued ɔ+ sign; s would fit both, but nothing outside these two words supports it), and the
I of A I (an unvalued hooked λ-like sign). Not changed: the illegible word in 215.14 and code 66.
Measured by work/measure.py: 111 cipher words, 102 read, 4 identified codes, 3 doubtful, 1 unread, 1 code open: 106 of
111 = 95.5% read, which meets the read bar (95%); the class goes from read in part to read. The scratch crops are not
kept (scratchpad).
