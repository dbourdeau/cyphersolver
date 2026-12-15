# Family C (catalogue 2630), third pass: image check of every unread run

Context: nine cipher letters of the condottiere Tiberto Brandolini to Francesco Sforza, written from Fosa (Fossa) near the
Mirandola, January-February 1453, after he left Venetian service (Dec 1452). Two passes have read 67 % of letters as
words (78 % with conjectures). The second-pass readers often skipped the image check on lines with long unread runs.
This pass does only that: every unread run gets looked at on the image.

## Inputs (<repo>/targets/sforza1598/famC/)
- `hand/read2_<REC>.md`: the second-pass reading, per line `tok:` / `read:` / `chg:`; the conventions at its top.
- `hand/fix2_<REC>.txt`: final tokens of pass 2.
- `hand/lat2_fix2_<REC>.txt`: lattice decryption of those tokens with key `hand/key_h8.json` (look-alike sets now
  include + = a/o/i; nulls w, star, Eb, od, X8, Xd, olo, phi, B6, BYG; SB = che; Pd = c; Z = z; < = como).
- `python hand/d.py "tokens" hand/key_h8.json` for a plain decryption.
- Page images `<PAGE>.jpg`. Do not trust `crops/` (often offset); cut your own sloped strips at 4-6x.

## Sign values established across the nine letters (use them)
Letters: + T D1 o = a (+ also o, i); 1 u M = c (1 also h); v 5 = d; 2 d f - q = e (q also i, m); E z = f (E also t);
3 = g (also m); L = r, H = h (L also h: the dots are lost at this scan size); 4 X P? = i; p = l (and u/v: the crossed
stroke is on almost every p); h m = m; S Q k = n; 6 t a = o (t also i, a); # = p; 7 = q; 8 R = s; b c e = t (e also f);
O y = u/v (7-shaped y = v); r = b (tau-shaped r is T = a); Z = z/cc. A tall-stemmed b was often typed 6: "8 6" may be "st".
Word signs: SS, SB = che; l, A = con/com; < = como; B6 = a party noun (the Venetians? la Signoria?), unproven; Q alone = non?
Nulls: P, ct, u (cup), crossed m, k, BYG, od, Eb, star (st), w (barbell), the "2 o" group, Xd (also an opening mark after
the clear salutation and before "servitor"), the clear word "quando" inside a cipher word.
Unassigned: olo (opens a clause: io? et? al?), phi (between words, before nouns: e? el?).

## Third-pass findings so far (R5504, R5505)
- dotted d = f (token `Df`: "referito", "offeriscono", "offendere"); Z with a looped tail typed 2 = z ("San Zovane",
  "credenzia"); "c u c" and "a n c" are null groups; ct ligature (c joined to a crossed t) stands inside words: null;
  the six-armed star was often typed X (and read as i): look for it; barred o (E) was typed O, phi typed E or q;
  typing slips: doubled groups, signs dropped at line ends, b for a round 6, S for an overwritten 8.
- Check EVERY line with an unread run on the image; the second pass skipped many. Say so in `img:` if you could not.

## Task
For every line of `read2_<REC>.md` whose `read:` still has a [ ] run of 4+ letters or a < > word: cut the line from the
page image, compare sign by sign with the tokens, correct what the image contradicts (record each change with what the
image shows), and re-read the line. Then also look for: signs skipped or doubled at line ends; a clear word (abbreviation,
"per", "che", "quando", "et") typed as cipher; two signs read as one. A token change needs the image; a word needing a
change the image does not show stays < >. Lines without unread runs: copy from read2 unchanged.

## Output: `hand/read3_<REC>.md` (append as you go) and `hand/fix3_<REC>.txt`
Same per-line format as read2, plus `img:` on every line you checked (what you saw). End with `## Text`, `## English`,
`## Sign notes`, `## Count` (script over `read:` lines; same conventions as read2, so the two counts compare), and
`## Still unread`: each remaining run with its reason (illegible: stain / hole / fold / faint; sign shape unknown;
look-alike not separable; reads as letters but no word).
Write only those two files and your scratch folder. No git, no web.
