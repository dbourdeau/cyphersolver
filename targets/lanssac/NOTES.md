# Lanssac to Charles IX, Warsaw, 26 April 1573 — BnF fr. 4735 no. 51, f. 124 — NOTES

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Verdict (16 Nov 2026): read in part.** Counted by cipher words, sure words only (section "Read share over cipher words only"), f. 124 is 22 of 24 (0.917), the letter to Anjou 162 of 171 (0.947), the letter to Catherine 220 of 249 (0.884), and only the May letters ff. 160-174 meet the bar (106 of 108, 0.981). The sign figures below are unchanged.

**Verdict before 16 Nov 2026: read. Every cipher letter of Lanssac's in fr. 4735 is over the read bar, measured per letter in signs (session 3, section 9): f. 124 96 %, to Anjou 24 Apr (ff. 154r-v) 97.5 %, to Catherine 24 Apr (ff. 156r-v) 95.8 %, f. 160 100 %, f. 164 98.1 %, f. 174 100 %; the 65 open tokens are gutter-cut, single signs or one unkeyed word sign. Key: recovered (key.tsv), one word sign open. The 9 May letters ff. 182-189 are in clear.** Both cipher passages of the letter are recovered, 96 of the 100 signs. The key is a homophonic
letter cipher with two or three signs per common letter, a dozen syllable and word signs (*et, nt, st, de, ou,
car, Allemagne, pour, ns*), and the Court decipherer's marginal gloss, cut by the gutter on the microfilm, gives
fragments of both passages. Lanssac writes that, after the dangers French travellers now meet in Germany, the
obstacles in Thuringia, Meissen and the Mark of Brandenburg delayed him so much that he reached Poland
(Międzyrzecz) only on 25 February, and that without the escort of the King's pensioners Alexander von Miltitz and
Georg L(u)e(l)z he would "at the least have been detained or prevented from passing on". The rest of the letter
is in clear and refers to the *recueil* on the state of Polish affairs that follows it in the volume (no. 52,
ff. 126–127, "Deschiffrement du memoire"), which is why the catalogue lists a decipherment for the mémoire and
none for the letter.

Session 2026-09-17. Catalogue item 3 (class A). The catalogue entry gave f. 126; the BnF notice puts the folio
before the item number: no. 51 is f. 124 (canvas 242 of the Gallica scan btv1b9060724s), no. 52 (the mémoire in
clear, "Estat des affaires de Pollongne selon que le Sr de Lanssac y a peu aprendre") is ff. 126–127 (canvases
244–247). Confirmed on the images.

## 1. Prior art

- S. Tomokiyo, "French Ciphers during the Reigns of Charles IX and Henry III" (cryptiana, henryiii.htm), section
  "Ciphers of Monluc and Lansac, Sent to Poland (1573)": lists Lansac's cipher letters at ff. 124, 132, 138, 154,
  160, 164 and 331 and prints a reconstructed table (henryiii_Lansac.png, 689 × 285 px) with no transcription or
  reading of any letter. He notes that "a pair of symbols" seems "to delete symbols in-between" (ff. 154, 156).
  The letter is not on his unsolved page. His table is right for most of the first row and for the syllable
  signs, but its first row is **shifted by one letter from *m* onward** (his *ſ = m, L = n, ʒ = o, б = p, ⊨ = q,
  9 = r, ʓ = s, o+ = t* read here *ſ = n, L = o, б = qu, ⊨ = r, 9 = s, ʓ = t, o+ = u*), his row-3 *Γ = i* is *e*,
  his *‡ = h* is *d*, and his *pour* sign is the letter *h* in one of its two shapes. The differences are in
  key.tsv, column "Tomokiyo".
- Noailles, *Henri de Valois et la Pologne en 1572* (1867), vol. III (archive.org henridevaloisetl03noaiuoft):
  prints Monluc's and Lanssac's Polish correspondence selectively; the 26 April letter is not in it (OCR
  searched for "Lanssac", "26 avril", "Varsovie"). Monluc to Lanssac of 31 March 1573 and the "Avis de Varsovie"
  of 9 April are.
- DECODE: fr. 4735 does not appear in the French records harvested on 17 Sept 2026 (research/gallica_sweep/decode_France.html).

## 2. The documents

Gallica IIIF, `https://gallica.bnf.fr/iiif/ark:/12148/btv1b9060724s/f<N>/full/full/0/native.jpg`, 4417 × 6483 px
microfilm scans, all canvases labelled NP; canvas ≈ 1.76 × folio (rectos, and versos only when written). Fetched
with fetch_range.py one page at a time; Gallica answers 429 after some 25 requests and the script backs off.

| folio | canvas | item |
|---|---|---|
| 121 | 238 | no. 49 (Latin arrêt against Coligny) |
| 124 | 242 | **no. 51, Lanssac to Charles IX, 26 April 1573** — 4½ lines in cipher, gloss in the left margin |
| 126–127 | 244–247 | no. 52, "Deschiffrement du memoire … Estat des affaires de Pollongne", clear |
| 152 | 292 | no. 58, Noailles to the King |
| 154, 154v | 294 (dup. 296), 297 | no. 60, Lanssac to Anjou, 24 April — 20 + 17 lines of cipher, marginal decipherment |
| 156–157 | 300–303 | no. 61, Lanssac to Catherine, 24 April — cipher blocks, marginal decipherment |
| 160, 164 | c. 307, 314 | nos. 63, 65, Lanssac to the King and to Anjou, 1 May (fetched, not used) |

The "déchiffrement" the catalogue notes for the siblings is not a separate leaf but a **decipherment written in
the outer margin**, line by line beside the cipher; the microfilm cuts it at the gutter so only the ends of its
lines survive (img/f154_margin*.png, img/f154v_margin*.png). f. 124 has the same kind of gloss beside its two
passages: "…es dangier", "…d'Allemagne", "…qui passent" beside ll. 1–3 and "moins esté retenu", "…ou oultre"
beside ll. 9–10.

## 3. The cipher

Signs are separate graphic symbols (crosses, bars, figures, letter-like forms), written continuously with commas,
points and short bars as word separators. Frequencies over the 741 tokens transcribed (f. 124, f. 154 block 1,
f. 156 block 1, f. 154v l. 1): e-signs 131 (17.6 %), r 65, a 54, s 50, n 49, u 44, t about 40, o 34 — a French
letter profile once the homophones are merged. Design, from the 47 signs met:

- **Letters:** a ⊤ π H · c 7 ⋔ · d ‡ · e ✕ ✱ Γ Δ · f o- · g ∞ · h + · i ⊢ ϙ · l 3 ⊥ · m 8 ᥙ · n ſ o-o · o ꞔ L ·
  p y N · qu ꞗ · r ϕ ⊨ · s 9 Lo IIII ттт · t ʓ ттт · u/v o+ ff o+o. (b, x, y, z not met with certainty; three
  signs — 4, ⊓, ʒ — occur 4–11 times in the siblings and are unread.)
- **Syllables and words:** *et* ♁ (a second form of it is *nt*; the transcription does not separate them), *nt* ꝸ,
  *st* 8 with a dot, *de* ᒐ and ꝛ, *ou* ᛏ, *ns* Λ, *car* Z, *Allemagne* Z with a lower curl, *pour* †.
- No nulls found in f. 124. The "deleting pair" Tomokiyo saw on f. 154 was not needed: the pairs of bars enclose
  single signs that read as letters (|ϕ| = *r* in *retenu*).

## 4. How the key was recovered

1. **Crib from the glossed sibling.** f. 154v l. 1 reads, beside the gloss "Car je n'ay pas cinquante escuz":
   Z ⊢✕ | ſπϙ | y⊤9 | 7⊢ſꞗπſʓ✕ = *car ie nai pas cinquante*. That fixed Z = car, ⊢ = i, ✕ = e, ſ = n, π ⊤ = a,
   ϙ = i, y = p, 9 = s, 7 = c, ꞗ = qu, ʓ = t, and showed that Tomokiyo's first row is off by one from *m*.
2. **Passage 2 of f. 124 by hand** against its gloss: † ⊥ ✕ . 8 ꞔ ⊢ o-o 9 . ✱ 8̣ Γ . ϕ ✕ ʓ ✱ ſ o+ = *pour le moins
   esté retenu* gave 8 = m, ꞔ = o, o-o = n, ✱ = e, 8̣ = st, Γ = e, ϕ = r, o+ = u; then ᛏ Γ ᥙ y ✕ 9 7 + ✱ . ᒐ =
   *ou empesché de*, y π 9 Lo ✕ ϕ ꞔ ff 3 ттт ⊨ Γ = *passer oultre*, ᥙ . π ꟿ Lo = *mais*.
3. **Annealer over the whole transcription** (solve.py: French 5-gram model targets/sp53/fr5.npy, 24-letter alphabet,
   symbol → letter or short code, the crib letters pinned). Seeds agree on the free signs to within 2–8 rare ones
   and return ‡ = d, Lo = s, ⊥ = l, L = o, ᥙ = m, 3 = l, ттт = t, which read gloss words never used as cribs in
   the siblings: *les dangiers*, *l'autre* (gloss "causé l'autre"), *causé*, *beaucoup*, *grant seigniur*
   (gloss "grand seigneur"), *du monde* (gloss "que du monde"), *changement*, *sur la teste* (gloss "sur la
   teste"), *recommandé*, *doubte ou vous mettre*. The transcription of the siblings (tokens.txt) is a first pass
   with known glyph conflations (plain 3 vs hooked ʓ, three vs four strokes, the two cross forms, the two *et*
   forms) and is not offered as a reading of ff. 154–156.
4. **Lattice decode of f. 124** (lattice.py): each sign given its candidate values, beam search on the 5-gram
   score; the two passages come out as in reading.txt, with the choices listed there sign by sign.
5. **Controls** (controls.py, controls.log, 741 tokens). Pinned run, real order: −2193 to −2198 over three seeds.
   Pinned run on three shufflings of the same tokens: −2924, −2973, −3009. Blind run (nothing pinned): one seed
   reaches −2033, a *better* score than the pinned key, but recovers only 6 of the 21 crib letters; the other two
   seeds recover 0 and 4. So the language model alone does not find this key from a transcription this noisy;
   the cribs and the glosses do, and the model then fills the remaining signs consistently with words the cribs
   never touched.

## 5. Reading

reading.txt has the full letter with the clear text. The two passages:

> Sire, [despuis? les dangiers qu'encontrent en Allemagne les françois qui passent, et vostre ser{o r h e}] Les
> empeschementz et les plus grandes causes qui ayent esté depuis deux {ans} … toute la Turinge, Misnie et Marche
> de Brandebourg m'ont tellement retardé que je n'arrivay en Polongne à Mezeritz que le vingt-cinquiesme de
> febvrier. Et sans la faveur que j'ay receue d'aulcuns des serviteurs et pensionnaires de vostre Majesté,
> principalement des Sieurs Alexandre de Militiz et George Luelz(?), qui me y ont accompagné avec bonne et forte
> troupe de leurs amis et assisté de leurs moyens, j'eusse sans doubte [pour le moins esté retenu ou empesché de
> passer oultre. Mais], la grace à Dieu, je me suis rendu il y a desjà long temps avec Monsieur de Valence …

The Miltitz were Saxon nobles in French pay; Mezeritz (Międzyrzecz) is the first Polish town on the road from
Frankfurt an der Oder to Poznań. The "dangers" are the hostility to Frenchmen in Protestant Germany after
St Bartholomew's Day, which is why this passage is in cipher and the itinerary is not. Lanssac reached Monluc
in Warsaw in time for the election Diet (opened 5 April); Anjou was elected on 11 May.

## 6. What remains uncertain

- Passage 1, first word: ꝛ 9 N ff ϙ IIII is read *despuis* (ꝛ = *de* and N = *p* on this one occurrence each);
  the gloss end "…es dangier" is compatible with "…uis les dangiers" but the gutter takes the start.
- *françois*: o- ⊨ ⊤ ſ ⋔ ꞔ ϕ 9 gives *fran-c-o-r-s*; the seventh sign must be the *i* sign ϙ (P with a loop),
  which this hand writes close to the *r* sign ϕ, or the word is not *françois*. *qui* rests on the gloss; the
  cipher has ꟿ Γ, and ꟿ reads *i* in *mais*.
- Passage 1, end: *et vostre ser* + four signs ꞔ ϕ + ✱ (*o r h e* under the key), probably *service* with a
  misread sign; left in braces.
- The two forms of the *et* sign (*et* / *nt*) and of the cross (*h* / *pour*) are told apart by context here,
  not by the transcription.
- Passage 2 is read in full and agrees with both gloss fragments.
- Not done: reading ff. 154–164 in full (they carry their own decipherments in the margin, so nothing new is
  locked in them), and the f. 331 letter Tomokiyo lists in the same cipher, which has no decipherment noted.

## 8. The other Lanssac letters, read with the same key (second session, 17 Sept 2026)

The "déchiffrement" the catalogue credits to nos. 60, 61, 63, 65 and 70 is the gutter-cut marginal gloss, so their
cipher passages had never been readable from the scan. With the key the three letters that matter for the election
read in substance (reading_siblings.txt; tokens in f160_tokens.txt, f164_tokens.txt, f174_tokens.txt):

- **f. 160, to the King, 1 May** (canvas 307): *Car je veoy que ceste nation est autant vénale et sujette à se laisser
  gaigner par argent comme sont les Allemans leurs voisins.* Every word but "et" and "par" is sign-by-sign; the gloss
  has "autant", "gaigner", "comme son[t]", "[voi]sins".
- **f. 164, to Anjou, 1 May** (canvas 313): the opposing party *a despendu … ensemble … en ceste négotiation;
  l'Empereur en y a despendu plus de trois cens mil …, si faict … riens qu'il vaille …; seulement il le trouble …,
  faisant le pis qu'il peult contre vous.* Firm words: despendu (twice), ensemble, ceste négotiation, plus de trois
  cens mil, faict, riens qu'il vaille, seulement, trouble, desseing, faisant, le pis qu'il peult, contre vous. Four
  runs of 3–7 signs unread; the sign o- is the letter f in *faict* and *faisant* and the word-sign *l'Empereur* before
  *en y a despendu* (two signs conflated, or a variant).
- **f. 174, to the King, Płock, 9 May** (canvas 329), the letter announcing the election: *… qui est reüssy tant
  heureusement [contre la volunté et menées du Grand Seigneur, de l'Empereur, des princes de l'Empire, du Roy
  d'Espaigne, du Moscovite et du Roy de Suède, qui tous estoient bandez contre vostre Majesté].* Firm: contre la
  volunté et, seigneur, des princes, du Roy d'Espaigne, Moscovite, et du Roy de Suède, bandez, contre. From the gloss
  and sign count: Grand, de l'Empire, estoient, vostre. The gloss beside it has "la volunté et", "du Grand", "de
  l'Empereur", "de l'Empire", "de Spaigne", "et du", "Suède, qui tout", "bandez contr[e]", "Majesté", and it puts
  "l'Empereur" beside the o- sign, which is what fixes that word-sign.

New sign values from these leaves: 4 = b (*bandez*, *trouble*, Tomokiyo's value); three strokes = z (*bandez*) as well
as t (*oultre*) and s; the tailed 4 (Tomokiyo's Ꝝ) = p (*Empire*); Λ = ns (*riens*, *cens*); the C with hook = qu
(*qu'il*, twice); the 6-like sign = o (*trouble*, *volunté*); Δ = g (*seigneur*, *gaigner*, *négotiation*, *desseing*);
the plain cross with curl = t in *négotiation* and h in *empesché* (two forms not separated); the o with cross below =
et (*volunté et*, *et du Roy*), which makes f. 124's *retenu ou empesché* rather *retenu et empesché*.

Controls for this session: none beyond the glosses. The joint annealer over all six leaves (1,140 tokens, pins as
before) keeps every pinned value and agrees across three seeds on the frequent free signs (Γ = e, ✱ = e, ꟿ = i,
2 = l) but not on the rare ones (4, the 6-like sign, ⊓, o-, ff-with-bar differ or come out as vowels), so those rest
on the words above. Not done in session 2 (done in session 3, section 9): ff. 156v–157 (rest of the letter to Catherine), f. 154 in full, the 9 May letters to
Anjou, Catherine, Brulart and Lanssac père (ff. 182 ff.). Still not done (outside this target's letters): Monluc's cipher, which is another system. Tomokiyo's
"f. 331" is not a Lanssac item in the BnF notice (f. 330 is Crosne, 1587; f. 334 Brulart, 1586).

## 9. Session 3 (2 Oct 2026): ff. 154, 156-157 and the 9 May letters

Per-letter status (tokens read as sense / cipher tokens, `python measure.py ct_<folio>.txt`, measure.log):

| letter | file | read (pass 3, 3 Oct) | status |
|---|---|---|---|
| f. 124, to Charles IX, 26 Apr | reading.txt | 96 / 100 = 96 % (session 1) | read |
| f. 154r, to Anjou, 24 Apr | ct_f154.txt, read_f154.md | 439 / 454 = 96.7 % | read (15 tokens open, gutter) |
| f. 154v, same letter | ct_f154v.txt, read_f154.md | 221 / 223 = 99.1 % | read (2 tokens at the gutter) |
| **letter to Anjou, ff. 154r-v** | | **660 / 677 = 97.5 %** | **read** |
| f. 156r, to Catherine, 24 Apr | ct_f156.txt, read_f156.md | 307 / 316 = 97.2 % | read (9 tokens, gutter) |
| f. 156v, same letter | ct_f156v.txt, read_f156.md | 614 / 645 = 95.2 % | read (31 tokens in 12 groups) |
| **letter to Catherine, ff. 156r-v** | | **921 / 961 = 95.8 %** | **read** |
| f. 157r, same letter | — | clear | no cipher |
| f. 160, to Charles IX, 1 May | ct_f160.txt, read_f160_f174.md | 91 / 91 = 100 % | read |
| f. 164, to Anjou, 1 May | ct_f164.txt, read_f160_f174.md | 203 / 207 = 98.1 % | read (word sign Mc + 3 tokens) |
| f. 174, to Charles IX, 9 May | ct_f174.txt, read_f160_f174.md | 123 / 123 = 100 % | read |
| ff. 182, 184, 186, 188 (9 May, to Anjou, Catherine, Brulart, Lanssac père) | read_f182.md | — | **no cipher, no gloss**: all four are in clear |

All pages ff. 154-174: 1,998 / 2,059 = 97.0 % (`python measure.py --letters`); with f. 124, 2,094 / 2,159 = 97.0 %.
ff. 160, 164, 174 were word-aligned and re-read at full scale in pass 3 (3 Oct): f. 164's first cipher line had been
skipped in session 2 and its four open runs read *en toutes sortes pour venir à vostre desir*, *car si jusques cy … a
despendu trente mil escus*, *et n'y faict toutefois riens qui vaille pour soy; mais seulement*, *vostre desseing*.
The four pages of 24 April: 1,581 / 1,638 = 96.5 %. History: pass 1 (2 Oct, reduced scale) 154r 92.5,
154v 92.0, 156r 97.2, 156v 67.2 %; pass 2 (full-scale 156v, first retry) 96.7 / 92.0 / 97.2 / 88.2 %; pass 3 (3 Oct, below)
96.7 / 99.1 / 97.2 / 95.2 %. Pass 1 of f. 156v is kept as ct_f156v_pass1.txt.

**Pass 3 (3 Oct 2026).** (a) Other images: Gallica holds one digitisation of fr. 4735 (SRU `dc.source all "Français 4735"`
returns only btv1b9060724s, microfilm); no colour scan. Tomokiyo's page (cryptiana henryiii.htm, read 3 Oct) shows no image
of the leaves, only his table, which is now unshifted and gives *st* = stacked 8, *il* = barred N, *nous* = barred Γ,
*par* = looped c, *q* = 6 and plain N, *t* row 2 = footed Π. (b) With those values and 2x crops of every open group:
f. 154v l. 7, where the gloss stops at "vaincre", reads "le[s] nostre si inferieur"; the gutter signs of ll. 1-2 and 5 are
the *e* of *escus* and the *s* of *longtemps* (one "sign" of pass 1 was not a sign). f. 156v l. 10-11: the sign pass 2
took as *f* ("mon frere") is the stacked-8 *st*: the cipher reads "se monstrent estre en[ne]mis jurez de … France et
specialement de Monseigneur, et lesquelz [so]nt extremement marrys" — the decipherer's "si monsieur estoit ennemy" is a
misreading of "se monstrent estre ennemis"; the clover sign is *-ment/-nt*. l. 25 "à faire estat que" (footed Π = t);
l. 30-31 "il n'y en a que quatre con[tr]e nous" (Γ = nous); l. 32 "et nommement veule[nt]"; l. 24 the feminine
"empeschée" and "ca[r]" (gloss "Car ilz halteront"). (c) Barred N: the barred N proper is *il* everywhere it occurs
(ff. 154, 156r, 156v); f. 124's *despuis* sign has a loop above the bar and *il* gives "desiluis", so it stays *p* (C);
f. 160's "N = a" in *autant* was a misread tall T (re-read on img/c307.jpg; f160_tokens.txt and reading_siblings.txt
corrected). f. 160 and f. 124 are now consistent with ff. 154-156.

The session-1 tokens of ff. 154/156 (tokens.txt) were redone from the full-size scans (img/c294, c297, c300, c301,
deskewed with strips.py) with word groups aligned to the plaintext, so that each group can be scored read or unread.
Content: Lanssac tells Anjou the Lithuanian lords have promised him their vote, which with his party in the kingdom makes
the crown sure unless the Sultan's recommendation, made "avec ruse" through the voivode of Wallachia, brings a change;
he has not fifty écus left and has borrowed 1,500; and expects all of them soon to be Anjou's subjects. He tells
Catherine that by Monday next she will be "mere des deux plus grans roys du monde", advises sending someone to the King
of Denmark (not to ask passage, but to tell him what the Imperialists are doing), fears the Emperor and Denmark at the
Sound, rules out the Italian road as too long and costly, and asks for money and galleys so the Polish embassy that
brings the crown is not kept waiting.

Key changes (key.tsv, session-3 rows): Gf = *me / nous* (a pronoun sign: "qui me donne", "qui me trouble", "m'ont",
"que nous avons", "Dieu nous esperons", "ne nous donnast"); Ng = *qu* (qui, quelque, quinze); Nb = *il* ("laquelle il a
faicte", "il me semble", "ilz seront", "il n'y en a"); obul = *bien*; Pi2 = *x/y* (ceulx, imperiaulx, celuy); Co (6-like)
= *o*; vo = *l'Empereur* (second form of o-); 4 = *b* confirmed (eleven words); 5 = *n*; Mx (footed n-shape), sq = *x*
(deux, chefz, ceulx); Mu (plain n-shape) = *u / qu* (vers, vous, que; Tomokiyo's *u*); 6 = *qu*; Ne (barred N with a
loop) = *est* (d'estroit); Gq = *qu* (embarquement); qq = *par* (par terre); clov = *-ment/-nt*; Mt (footed Π) = *t*; Bf = *f* of pass 2 withdrawn in pass 3 (the sign is the stacked-8 *st*);
sm8 = *m* (recommandation, ameine). Pass 3 on ff. 160-174 added Xp = *pour* and pq = *par* (Tomokiyo), Ef = *l'Empereur* (third form), dT = *d*, ffq = *qu*,
hhx = *o* (one each); Mc, a word sign on f. 164, stays unread. Pass 2 also shows the hand writes "mectre", "ameine", "neaumoins", "nommé".

Recheck of *despuis* (f. 124, first word): re-read on img/c242.jpg. The third sign is a barred N with a loop above, not
the plain barred N that reads *il* on ff. 154-156. Read *il* the word gives *de-s-il-u-i-s*, no French; read *p* it gives
*despuis*, which fits the gloss end "…es dangier" (… les dangiers). *despuis* stands. The barred-N signs are at least
three graphic forms (Nb *il*, Ne *est*, the f. 124 looped form *p*); pass 3 separated them on every page. f. 160's
*autant* (N = a) was a misread tall T (pass 3).

The ff. 182 ff. letters were expected (section 8, catalogue) to be in the same key with a marginal decipherment. The
images (canvases 341-353) show four letters entirely in clear, with addresses on 183v, 185v, 187v, 189v.

Controls: control3.py scores the raw first-value decode of each new letter (no hand choices) under
`fr-1600-letters` without spaces: −2.25 (f. 154r), −2.20 (154v), −1.93 (156r), −2.49 (156v, pass 3; −3.00 in pass 1)
per char, against −4.4 to −4.7 for three shufflings of the same tokens. The hand readings score −1.50 to −1.61 per char with spaces, in the range of real French.

## Read share over cipher words only (16 Nov 2026)

README Conventions (16 Nov 2026): the read share counts the words written in cipher only, sure words only. The
readings mark the clear: in `reading.txt` (f. 124) the cipher is the two passages in [brackets]; in `read_f154.md` and
`read_f156.md` the cipher is the `>` blockquotes, with the clear in `[clear: ...]` (and, on f. 156v, in standalone
brackets); in `read_f160_f174.md` the clear is in brackets. Holes: each unread group `{n signs}`, `{1}`, `{…}` is one
word (the least the decode shows); a word with a `(?)` or `?`; every word inside braces (on f. 156v the braces hold
words the gloss supplies over unread signs); a word with a supplied letter or a supplied word (`e[sc]us`, `[par]`,
`le[s]`, `[so]nt` ...: README, supplied `[word]`s are holes). A stray sign (`{c}` on f. 164) is not a word.

| entry | before (v10, whole letter) | cipher words | sure | share | class |
|---|---|---|---|---|---|
| f. 124 | 0.987 | 24 | 22 | **0.917** | read -> **read in part** |
| ff. 154r-v (to Anjou) | 0.988 | 171 | 162 | **0.947** | read -> **read in part** |
| ff. 156r-v (to Catherine) | 0.986 | 249 (77 + 172) | 220 (73 + 147) | **0.884** | read -> **read in part** |
| ff. 160, 164, 174 | 1.0 | 108 (23 + 54 + 31) | 106 | **0.981** | read |

Target: **read -> read in part**. Softer counts, for the record: with the gutter restorations the cut gloss attests
(`e[sc]us`, `[par]`) as read, ff. 154r-v is 164/171 = 0.959; with the gloss-supplied words in braces as read, ff.
156r-v is 233/249 = 0.936. The sign counts (2,094 of 2,159 cipher signs give sense, 97.0%) are unchanged; they are a
token measure, not the read share. A gap line for the doubtful and supplied words is added under Remaining gaps; the
Escalation steps already cover them (pass 3 re-read every open group at 2x; one microfilm only).

## Second look at the scan (issue 2356, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all model work internal; he reports having reviewed the check himself, so it is an AI-assisted check, not counted as a second human reader) compared both cipher blocks on f. 124 (canvas 242, native 4417 x 6483; 106 positions) with `f124_tokens.txt`, `key.tsv`, `ct_f124.txt` and `reading.txt`. He agrees with the reading of the second passage (*pour le moins este retenu ou empesche de passer oultre. Mais*) and finds some support for the i suggested in *francois* and *service* after *vostre*. **None of his shape readings was checked against the scan here**; the token file, the key, the reading and the read share are unchanged and what follows is a set of proposals he asks to keep provisional.

- **Two forms under `phi`.** Four signs on the leaf are an oval with a stem projecting above (L2.2, L3.10, L10.12, L11.6: r in *qu'encontrent*, *ser...*, *retenu*, *passer*); three are two adjoining loops on a stem (L2.17, L2.21, L3.12: i? in *francois*, before *passent*, *ser...*). His first transcription gave the last three a separate name; he would now group them provisionally and test i for them.
- **L2.11-18** `of F T s cross c phi g` with the two-loop sign as i gives `f r a n c o i s`, the strongest case; at L2.19-21 (tall arch, angular sign, two loops) the gloss supports *qui passent*, but assigning i at 21 leaves the first two signs to explain, and `G` usually gives e.
- **L3.8-14** `Lo G phi c phi cross ast` gives `s e r o i? c? e` with cross = c and i for the loops; the fourth sign still gives o where *service* needs v, so the word stays open. The penultimate sign (x 1980, y 925) has a curled horizontal arm like L2.15; the token file calls both L3.13 and L10.25 `cross` (two straight bars at L10.25) and the reading uses h at both: he asks that the curled cross of L3 and the double bar of L10 be distinguished.
- **Start of L3.** The linked circles with a central cross (x 1010, y 955) were counted as one `o+o` (`u2` in the key); a crossed stroke (x 890, y 975) overlaps the end of the gloss *passent*; `et u2` cannot be settled by counting circles.
- **L11.15 (x 2145, y 1710).** A looped sign with a long return like the endings of *rencontrent* and *passent* (L2.4, L2.27), unlike the arch at L2.19. The token file has `et`, the reading has `qq` in *mais*, the early `qq` row of the key gives i / qui, a later row gives *par* on other leaves: he asks that the `et` and `qq` labels be clarified. Three short ticks on L2 are left unvalued; labels vary elsewhere (the reading uses `Zc` for *Allemagne*, the token file `Z`).

## Remaining gaps

65 tokens are open over all the cipher pages (61 on ff. 154-174, 4 on f. 124); each was retried at 2x with the extended key and Tomokiyo's table.

- f. 154r l. 1-2 (6 tokens after "desquelz"; gloss cut to "…que nous") - blocker: illegible; the inner-margin decipherment is lost in the microfilm gutter and the signs give no word.
- f. 154r l. 15 (5 tokens before "ameine") and l. 18 (4 tokens after "l'aide") - blocker: illegible; gutter-cut gloss ("…nament", "…qui nous") does not reach them.
- f. 154v l. 7 end (2 tokens after "inferieur") - blocker: illegible; half the signs are in the gutter.
- f. 156r (9 tokens: opening group with a struck sign, one sign before "inopinée", two at a line end, one after "quelqu'ung") - blocker: too-short; single signs at gutter-cut line ends, no gloss left for them.
- f. 156v (31 tokens in 12 groups: "[cepen]dant" written as d-a-nt only, "le" before roy, "de la[rge]", one sign before "des fortz", one after "ceulx", one after "de", the 6-sign group after "J'estime que", "[ble af]in", "à [Monseigneur]", "[le]urs", and the "de ceste nation [servi]teurs" run) - blocker: illegible; each sits at a gutter-cut line end or under the decipherer's overwriting, and the gloss paraphrases at these points; one microfilm digitisation only (Gallica SRU, 3 Oct 2026), no colour scan.
- f. 164 l. 4 (1 token: the word sign Mc, subject of "a despendu trente mil escus") - blocker: no-key-material; a nomenclator word sign met once, not in Tomokiyo's table, and the inner-margin gloss beside it is cut by the gutter.
- f. 164 ll. 1, 8 (3 tokens: a stray *c* between "pour" and "venir"; the two signs of "l[e]" in "il l[e] trouble", which give "li") - blocker: too-short; single signs, the sense is clear but no value fits them.
- Doubtful and supplied words at the gutter (f. 124 despuis?; f. 154r qui(?), est(?); f. 154v e[sc]us, [par], le[s]; f. 156v querez(?), [so]nt, Ca[r], con[tr]e, l[e], veule[nt Monseigneur]) - blocker: illegible; letters lost in the microfilm gutter or under the decipherer's overwriting, supplied from the sense or the cut gloss; they count as holes since 16 Nov 2026 (not sure words), and with them three of the four entries fall under 95%.
- f. 124 l. 3 (4 tokens: "ser{o r h e}", probably *service* with a misread sign; session 1) - blocker: illegible; the gloss at this line is cut by the gutter.

## Escalation

- [x] siblings - every Lanssac letter of 24 Apr-9 May 1573 in fr. 4735 opened (ff. 124, 154, 156-157, 160, 164, 174, 182, 184, 186, 188); the four 9 May letters ff. 182-189 are in clear, no key material.
- [x] clear-pages - f. 157r (postscript) and the clear leaves ff. 126-127, 182-189 checked; the verso glosses of ff. 154v and 156v are the decipherment and were used as cribs.
- [x] known-keys - key.tsv of sessions 1-2 applied first; Tomokiyo's current table (henryiii_Lansac.png, 3 Oct 2026) compared sign by sign: st, il, nous, par, q, t agree and were adopted.
- [x] print - Noailles 1867 vol. III searched in session 1 (prints neither 24 April letter nor the 9 May ones); Tomokiyo's cryptiana page gives no reading or image of the leaves; Gallica has no second digitisation of fr. 4735.
- [x] key-rebuild - key extended from context and the glosses (Gf, Ng, Nb, Ne, Mu, Mx, Mt, Gq, clov, obul, Pi2, vo, qq; section 9); pass 2's Bf = f withdrawn; LM control (control3.py) against shuffles.
- [x] retry - pass 2 (2 Oct) and pass 3 (3 Oct): every open group of ff. 154r, 154v, 156r, 156v, 160, 164, 174 re-read at 2x and retried; f. 164 ~80 -> 98.1 %, ff. 160 and 174 to 100 %; 154v 92.0 -> 99.1 %, 156v 88.2 -> 95.2 %; f. 124 *despuis* and f. 160 *autant* rechecked on the images.

## 7. Files

fetch_range.py (Gallica IIIF fetch with back-off) · strips.py (deskew a block, cut one strip per line) ·
tokens.txt (741 tokens: f. 124, f. 154, f. 154v l. 1, f. 156) · f124_tokens.txt · solve.py (annealer) ·
lattice.py (candidate-set beam decode) · controls.py, controls.log · key.tsv · reading.txt ·
session 3: ct_f154.txt, ct_f154v.txt, ct_f156.txt, ct_f156v.txt (word-aligned transcriptions; ct_f156v_pass1.txt = first pass) and their token-only copies f154_tokens3.txt etc. · measure.py, measure.log ·
control3.py · dec.py · read_f154.md, read_f156.md, read_f182.md ·
Tomokiyo’s table at cryptiana.web.fc2.com/code/henryiii_Lansac.png (not copied here). Page images and crops (img/, 177 MB) are not committed;
docs/lanssac_f124.jpg is the cipher block of f. 124.
