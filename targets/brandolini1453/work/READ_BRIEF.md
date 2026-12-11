# Family C (catalogue 2630): line-by-line reading against the image

Goal: a reading of one letter, line by line, checked on the image, in which every cipher line is either read as
Italian words or has its unread letters marked. The key was recovered from the ciphertext alone and is confirmed out of
sample. What holds the decryptions back is the transcription: look-alike signs typed as one token, signs misread at
the 1,750-px scan size. Read each line on its crop, fix the tokens the image contradicts, then read it.

## Files (all under <repo>/targets/sforza1598/famC/)
- `<PAGE>.jpg`: the full page (DECODE scan).
- `crops/<PAGE>/Lnn.png`: one image per physical line found on the page (nn from the top; clear lines and the
  address/signature lines are included). Each image is the line cut into 4-6 pieces at 3x, **stacked top to bottom, to be
  read left to right**; neighbouring pieces overlap by about 50 px, so a sign or two at a cut appears twice: do not
  count it twice. Line finding is automatic: a crop can miss a line or catch half of the next one; if so, crop it yourself from
  the page jpg (PIL, 3x, LANCZOS) into your scratch folder, not into `crops/`.
- `hand/<tokens>.txt`: the current token transcription, one line per cipher line of the letter, clear passages left out
  (the line count therefore does not match the physical lines one for one; align by content).
- `hand/key_h5.json`: the key (token -> letter). `python hand/d.py "tok tok tok"` prints the decryption.

## Token legend (symbols used in the transcriptions)
`+` cross (a); `T` bracket/T sign (a); `D1` bracket sign with a lead stroke (a, possibly "la"); `o` plain o (a);
`O` o with a right tail or top stroke (v/u); `2` (e); `d` (e); `f` (e); `-` dash (e); `1` (c); `u` square cup (c); `M` (c);
`v` (d); `5` (d); `3` (g); `4` (i); `X` crossed x (i); `w` o-dot-o / barbell o-o (i); `P` p with a raised o (i); `c` the ct
ligature sign (i); `q` q with straight descender (i); `p` p plain (l) [p with a stroke through the descender was also
typed p: keep it apart as `pp` when you see it]; `h` hooked h / turned y (m); `m` (m); `S` long s with a bar (n); `Q` (n);
`k` (n); `l` lambda/inverted v (n); `6` (o); `t` (o); `a` (o); `#` long crossed stroke (p); `7` (q); `L` inverted T (r);
`8` (s); `R` (s); `b` (t); `e` plain barred o / theta (t; but f in "februarii"); `E` long-barred o, bar out both sides (f);
`y` open reversed 9 (v/u); `r` (b); `z` (f); `n` (x).
Known doubts: o is a in most words but u in some ("qvesto"); + vs t; plain vs long-barred o (t vs f); p vs crossed p.
Signs with mostly unread contexts so far: c (ct), q, P, u, l, w, Q, D1, m: look hard at these.

## Findings from the first two letters read this way (R5518, R5514): check each on your letter
- `+` vs `t`: a t-cross with a short or missing left arm (= o) was often typed `+` (= a): about 45 times in R5514.
- `E` (long-barred o) = f, plain barred `e` = t: tell the shapes apart on the image.
- `6 6` pair: often a small b joined to the long s, not two 6s.
- Clear words typed as cipher: che (`c -`), ch, et, benche, a big "L" of "La": remove clear words from the tokens.
- The ct sign's t stroke was sometimes typed as a separate `+`; "c +" is one sign.
- `o o` joined by a stroke is one barbell sign `w`. A different o-loop-o sign (call it `olo`) also exists.
- `P` (p with raised o) never gives i inside a read word: perhaps a null or syllable sign. `m` (crossed xn) reads as
  nothing in most places. `SS` (long double s with a loop) fits "et". Record where each of these stands.
- `p` reads u/v in some words (volere, scrivere, febr-uarii) and l in others; note both.
- One hooked 4 was split by context into `4` (i) and `h` (m); check the shapes.
- From R5517 (strong evidence, apply): `SS` (double long s with a flourish) = "che" (six sure places); `l` (lambda) = "con"
  (con loro, con munitione, commodamente); `P` = null everywhere it can be checked; `q` = e/"et" where readable; crossed p
  (stroke through the descender, token `pp`) = u/v, plain p = l; barbell `w` never reads i: a word sign, value unknown;
  `h` is sometimes written like a 4 (m in "mio", "impresa"). Several lines end in a crossed `m`, probably a filler.
- From R5503 (signed in cipher "servitor ... Tiberto Brandolinus": the writer is the condottiere Tiberto Brandolini):
  `Q` (q crossed twice) = n, distinct from plain `q` = e/et ("et similiter", "e destructione"); `A` (lambda with a dot or bar
  inside) = con/com ("condvta", "conpagnia", "contra"); `r` has two shapes: Gamma-shaped = b, tau/T-shaped = the T sign = a;
  plain inverted T without dots = h ("heri", "havvto"), dotted inverted T = r; `t` reads i in some words ("grandisima",
  "milia") and o in others; the joined group "b y 3" (`BYG`) is a null; the clear word "quando" can stand inside a cipher
  word as a null ("sig-{quando}-noria"); ct, k, m, D1 often nulls. The signature lines at the foot are cipher: read them.
- From R5502: SS = che and lambda = con confirmed again; P = null; the ct sign `c` is mostly a null too (often paired with P),
  but a ct shaped like a clear "et" at the head of a line is the clear word et; nearly every p carries the crossed
  descender, so crossed vs plain p does not separate u from l: read both and mark the u words; a large looped angle `<` is
  a different sign from lambda (unread); `olo` (small o + l + o, then a slash) is unread; crossed m at line ends = filler.
- From R5506: the automatic crops can run one line ahead (L01 = top margin): check the first crop against the page.
  `A` = con/com confirmed (13 places); `Q` = n; `q` = e/et; `H` (plain inverted T) = h and `1` also = h in "c'havere";
  the square cup `u` is a null ("q[u]vatrocento"); new sign `B6` (6 with a stroke from the upper left, then a divide sign) has
  no letter value; `t` reads o, i and sometimes a; `E` mostly f, but t in "soto", "tutti". Earlier token files left out whole
  runs of cipher lines (R5506 lines 24-35): compare the page with the token file line by line.
- Cipher lines at the foot of the page (signature, a last line) were often left out of the token file: transcribe them.

## Method, per cipher line
1. View the crop. Align the token line with the signs on the image (the decryption helps you find your place).
2. Where the image plainly shows a different sign than the token, correct the token. Use a new token name for a shape
   not in the legend and describe it once. Do **not** change a token only because another letter would make a word:
   a change needs the image. Where context suggests a word but the image does not settle the sign, keep the token and
   mark the word as a conjecture (below).
3. Decrypt the corrected line and divide it into words.

## Output: `hand/read_<RECORD>.md`, written incrementally (append after every 3-4 lines, so nothing is lost)
Per cipher line:
```
L07 (crop L09)
tok: <corrected tokens>
dec: <decryption>
read: <word-divided Italian>
chg: <token changes made, each "pos old->new (what the image shows)", or none>
```
In `read:` use the decryption's letters as they come out (chancery spelling, u/v as v is fine); square brackets for
letters you cannot read as part of a word: `[qmb]`; a word you take from context against the letters on the page goes
in angle brackets with the decrypted letters: `<fatto: fafo>`. Clear (uncipherd) words go in braces `{quando}`.
Untranscribed lines (see below): transcribe from the crop first, the same way.
At the end of the file:
- `## Text`: the whole letter as running Italian with punctuation (clear and cipher together), brackets kept.
- `## English`: a close translation.
- `## Sign notes`: every observation about a sign's value or shape that differs from the legend, with the places
  (e.g. "e = f in 'februarii' L11, 'fornire' L8; = t in 'scrito' L..."), and any sign that looks like a word sign or a null.
- `## Count`: letters inside read words, letters in [ ] and < >, as numbers (a short script is fine).

## Rules
- Report what the image and the key give; mark doubt rather than smooth it over. A reading with honest gaps is worth
  more than a fluent one. Names (persons, places) can stay as decrypted.
- Do not edit any file except your `hand/read_<RECORD>.md` and files in your own scratch folder. Do not touch git.
- Do not re-run solvers. No web access is needed.
