# A. Pelissier → Pierre Jeannin, Burgos, 13 September 1592 — **read in part, open avenues** (87.2% of cipher words by the strict count of 20 Dec 2026: 3,713 words, 476 holes; key from the sibling letters nos. 45/46 and their decipherment)

Status: read in part, open avenues (20 Dec 2026; strict recount and pass 5, see below)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

BnF fr. 3982 no. 22, ff. 46r–50r, nine pages; address leaf f. 50v. Gallica ark `btv1b9060543f`; canvases 100–108.
The letter is mostly cipher, with clear-text passages and a few scattered interlinear glosses by a contemporary
decipherer ("non clair" in one margin is the decipherer's own note).

Status before this work: Tomokiyo (cryptiana `league.htm`) calls it "mostly in cipher, only partially deciphered".
He reconstructed Pelissier's key for nos. 45 and 46 (ff. 111, 113; Madrid, 27 Oct 1592), which have a clean
decipherment on f. 115. His key image is `league2_key.png`, with zoomed crops in `crops/k0-k3.png`. A web search
(2026-09-18) found no published decipherment of no. 22.

## Pass 5 and strict recount (20 Dec 2026)

- **Images.** The local scans had gone; canvases 100-108 were fetched again from `openapi.bnf.fr` IIIF (curl, no browser
  needed) into `img/` (git-ignored). Crops of this pass are `crops/p5_*.jpg`.
- **Pass 5.** Two image agents (ff. 46r-47v, ff. 48r-50r) re-checked the doubtful (?) words and the words with supplied
  letters sign by sign on enlarged crops, firming a word only when every sign as seen gives it under GLYPHS.md. Firmed:
  briefueté and du tout (46r), loin and et (46v), vies (47r), seruir (47v), Ele veult (48v, for "S'il le veult (?)"),
  volunte (49v), premiere (50r). On f. 50r the two "celuy (?)" are the code group `z 6 z` (+ luy in C2); C31 now reads
  "je reprendray (?) ma premiere resolution" (was "je prendray ma derniere (?) resolution"; a blot before "re").
  Clear text: d'Iceulx (?) on 48r (was `d[e] [?] ("Jcombe"?)`), prenant on 48v. Every change is listed under
  "## Pass 5 (20 Dec 2026)" in `reading_<folio>.md` and as `# p5:` comments in `t<folio>.txt`; READING.md and
  READING_en.md carry them. f. 47v was only partly re-checked.
- **Strict recount.** `count_strict.py` counts the cipher words inside {braces} only, and counts as holes every [?], every
  (?) word, every word with a supplied letter or a supplied word ([x]), every bracketed letter run (one word each, extent
  unknown), every unvalued code and every … . Result: **3,713 words, 476 holes, 87.2%** (164 [?], 160 supplied, 100 doubtful,
  26 ellipses, 21 letter runs, 5 codes; the two [z6z] of f. 50r counted as codes, corrected 20 Dec 2026). Per page: 46r 95.3%, 46v 88.6%, 47r 81.9%, 47v 78.6%, 48r 90.9%, 48v 86.2%,
  49r 89.5%, 49v 88.0%, 50r 82.8%. The earlier 90.9% (5 Oct) and 92.2% (24 Oct) counted supplied letters as read and the
  letters of each run as words; they are withdrawn. To reach 95% the letter would need at most 185 holes.
- **Print and siblings.** Tomokiyo's league.htm (re-read 20 Dec 2026) lists Pelissier only in fr. 3982 nos. 22, 45 and 46
  and cites no edition; a web search found no printed text of no. 22.

## Pass 3 (2026-09-18/19): key calibrated against nos. 45/46, whole letter re-read

- **Calibration.** Pelissier's letters nos. 45 and 46 (ff. 111r, 113r-v; Madrid, 27 Oct 1592) were aligned sign by sign
  with their clear-text decipherment on f. 115r-v: 1,764 signs (`cal/align_111.txt`, `cal/align_113.txt`, tables in
  `cal/table_*.txt`, exemplar crops in `cal/atlas/`). This confirms Tomokiyo's key and splits the look-alike glyph families
  that pass 1-2 had merged. The result is `GLYPHS.md`. Main corrections: plain 4 is n (or m), never t (t is the hooked z4 / 4y);
  T with a tail is s (and the hooked τ is g); plain 56 = y, flourished s6 = c; the barred 8 = q; + = h and II = l, never e;
  π = i, never s (ϖ = s); 7 = b (or h).
- **Diagnostic.** Before re-reading, a decode that let every token take any letter at a penalty (`diag.py`) showed the merged
  tokens directly (4 → t 355 times, + → e, II → e, o → r/c, T → p/g), matching what the calibration found.
- **Re-reading.** All nine pages were re-read row by row against the scans with the split tokens (`PASS3.md`; `# p3:`
  comments in `t*.txt`; pass-2 states frozen as `t*_p2.txt`, `reading_*_p2.md`).
- **Coverage.** Counting words inside the deciphered {…} stretches: pass 2 read 3,342 words with 413 [?] gaps (89%, 82%
  firm); pass 3 reads 3,734 words with 256 gaps (94%, 90% firm; (?) doubtful words fell from 278 to 158). The remaining gaps
  are single hard glyphs, holes in the paper (f. 50r C13), and a few names.
- **Code groups.** 315 = the Béarnais (again confirmed: "appeler [315] (comme par miracle) a la succession de ceste
  dignite"). 310 (f. 50r) = probably the Duke of Savoy: "ne correspondront pas a ce que pretend [310], et l'ambassadeur a
  esté renvoyé sans aultre esclaircissement sur ses demandes", next to the governor of Milan. 441 (f. 49v) = probably
  France: "non seulement en [441] mais en toutes aultres regions de la Chrestiente". 310 occurs once; 441 occurs twice, on f. 49v (C13, C44); context only.
- **Newly read, for example:** the 500-ducat grant "qui valent enuiron quatre cens cinquante escus, ou plus", payable at
  Madrid "ou Je me pouuois retirer auec les ambassadeurs et aultres estans par deça de la part de princes estrangiers" (46r);
  Corbie and Amiens among the Picardy places at risk (46v); the need "que l'on mist sus deux armées" (47r); someone unread ([?])
  who, since the time of the cardinal de Bourbon, had pressed for the forces to be committed "pour sa deliurance" (47v); a war "si sanglante … ne pardonnant a aage ni sexe" (48r);
  "un corps de sept ou huit mil Alemans … Espaignolz et Wallons" (48v); Chartres, Noyon, "les forces d'Allemaigne et
  Angleterre iointes au [315]", Caudebec, Chasteau Thierry (49r); Philip as "liberateur de la Chrestienté" (49v);
  "ilz luy diminuent le credit … l'abaisser le plus qu'ilz pourront. Dieu veulle que je me trompe" and Pelissier's plan to
  take his leave if not provided for within the month (50r).
- **Still open.** The confessor's name on f. 50r reads c-o-r-n-e | n-t-(u/e) ("Cornente"?), doubtful; about 250 [?] words,
  listed per page under "Rows still unresolved" in `reading_<folio>.md`.

## Result (pass 2)

- **The key.** Tomokiyo's key reads this letter. It is a homophonic alphabet: 2–7 signs per letter, some two-digit
  number signs (24/26/28/30/33/36/44/56/60/80), `vv` = et, a few doubled-letter signs (rr, ss, uu) and several nulls.
  A three-digit code group **315 = the Béarnais (Henri IV)** fits every context: "le [315] ayant incontinant tourné
  la teste et s'estant campé pres l'armée catholique", and "les forces d'Allemaigne … iointes au [315]". **310**
  (f. 50r) is a second code group; it is not read.
- **Transcription.** 377 cipher runs, about 18,400 signs, were transcribed sign by sign (`t46r.txt` … `t50r.txt`) and
  decoded with a quadgram beam search over each sign's possible letters (`beam.py`, `cands.txt`).
- **Coverage.** About half to two-thirds of the ciphered text now reads as continuous French. The rest is marked
  [?] in `READING.md`, and every page's `reading_<folio>.md` lists its open rows with their tokens. The clear text
  is read in full.
- **Glosses.** They agree with the key wherever they can be checked: "de", "auisa", "meschans", "roy", "Les tirer",
  "Noyon", "a la main qu", "nauoit", "en atendant", "quar la bataille", "mais le retour", "de crainte", "langaiges",
  "Valentia", "a gens matez des", "(quay)ant pleu a dieu", and others. One gloss ("os a orc" over "nos forces")
  shows the glosser applying the ϙ = a cell literally where the sense needs f.

## What the key really looks like (lessons from the transcription)

The first-pass token set (`TOKENS.md`) merged several look-alike signs that the key keeps apart. Most residual
errors come from these merges, not from the key.

- `56`: the flourished s6 is **c** and the plain 56 is **y**. Both are cells in the key, and the gloss "roy"
  confirms y.
- δ: the plain δ is **o**. The δ with a long curling hook is **c** (c column, cell 1). The closed-loop ∂ with a
  curled top is **r** (r column, cell 2).
- T: the flat-topped ⊤ is **a**. The hooked τ is **p** (p column, cell 1). The small curled "Tz" is **g** (the 12
  cell).
- I: the plain Ɨ is **l**. The bold-footed Ɨ is ⊥, **o**. The double-barred one is **Ƒ, o**.
- `vv`: **et**, and also **ff** (affection, difficulté, deffence, souffert, suffisantes).
- ϙ: **a** in the key, but **f** in many words (faire, fortifier, fidélité). This is probably the key's `9` f cell.
- ℋ is q. ℋ with a lead-in stroke is **h** (Chartres, empesché). `3` is **b**, not a null (subiectes, bons).
- The small plain r is **f** (fin, fruict, fascheux). `∞`/`oo` is m, and once "et" (gloss).
- The scribe sometimes repeats the tail of a line at the start of the next line after restarting. Each repeated
  run is transcribed once.

`cands.txt` gives each token the key letter first, with these alternatives at small penalties, so the decoder can
arbitrate. Do not try to re-derive the key by letter-frequency hill-climbing. Two attempts here (`solve.py`,
`refine2.py`) collapsed to the all-e attractor on noisy transcriptions. The key is right, and the remaining errors
are in the glyph reading.

## Content (summary)

Pelissier was the League's (Mayenne's) agent at Philip II's court. He writes to Jeannin, Mayenne's councillor.

1. **f. 46r.** Pelissier reached Valladolid as the court was leaving. Don Juan de Idiáquez put business off to
   Palencia. In cipher he says his credit has run out (he cannot repay loans made in Madrid), takes the King's
   silence as a refusal, and asks leave to return to France. The answer is that the King has his own ministers in
   France, and Pelissier may go or stay. Idiáquez has seen Mayenne's circular letters calling the Estates. The King
   grants Pelissier **500 ducats (≈450 écus)** payable in Madrid, so that he can wait for news.
2. **f. 46v.** At Burgos, Don Juan gives him a private hour. Pelissier argues that a state's reputation is
   everything, and illustrates this with Parma's army of 1592. While it flourished, the royalist Catholic nobility
   went home and towns began to treat. If it had wintered in France, [315] would have been ruined and the Germans
   would not have dared come. Its return to the Low Countries undid all this; La Fère, Soissons and Picardy are in
   danger.
3. **ff. 47r–47v.** The French do willingly what they are asked, never under force, as the revolt against "the
   last king" (Henri III) showed; mildness and benefits will win them. Don Juan questions him: does he speak on
   Mayenne's orders? Pelissier has had no word from Mayenne since the armies faced each other at Caudebec, and
   speaks from his friends' reports. The Spanish reply is that no king has ever given such help, and any failure is
   the fault of those who received it. Pelissier's reasons for delaying the Estates are taken as a trick. The
   minister admits that the League's French would take it very badly if Spain delayed "la nomination d'un roy
   legitime pour l'opposer a l'heretique et tyran". "Ilz ont les oreilles delicates."
4. **f. 48r.** New counsels are needed, a "third means". This is the wrong time to hold the Estates, because the
   people, clergy and nobility are exhausted and would sooner accept an accord that makes a king against "celuy qui
   se pretend". The war may end only in the extermination of one of the two royal lines. He backs the plan of **two
   armies**: one to push the enemy from the Seine to the Loire, one to take the Seine towns and free Paris and Rouen.
   The cost would be nearly **300,000 écus a month**, but only for a few months.
5. **f. 48v.** The army should be mostly French, stiffened by Germans, Spaniards and Walloons. A victory would ruin
   the enemy; a defeat could be absorbed by Philip's own nations. The current piecemeal aid only ruins the
   provinces. If Philip showed "quelque affection particuliere en la nomination du roy", everyone would follow him.
6. **f. 49r.** A narrative of the 1591–92 campaigns: Chartres, Noyon, the Prince of Ascoli's relief, Caudebec,
   Henri's offer of battle, the League army's retreat towards Château-Thierry, and Henri master of the countryside
   at Châlons. Parma is blamed for letting chances to fight go by. Rumours spread that Philip defends the cause only
   to keep the French busy while he subdues his Low Countries rebels.
7. **f. 49v.** Men say Philip wants France kept in balance so he can take his share of a divided crown. The
   case made for recognising Navarre is set out: God called him "comme par miracle"; he is poor and worn out from
   his youth, will want peace, and the Catholics would be released from their oath if he turned on them. War-weary
   people listen. Philip alone can cure this and become "liberateur de la Chrestienté".
8. **f. 50r.** "They" are undermining Mayenne's authority (finances, command, credit). A figure at court "a la
   pulce en l'oreille" (learned from his Jacobin confessor). An ambassador has been sent back without an answer. A
   plea for union. Pelissier stays at court to press for the **50,000 écus** the Idiáquez keep promising, and will
   wait out the month. Signed "Vre bien humble et obeissant serviteur Pelissier", Burgos, xiij septembre 1592,
   marked "Tripta" (triplicate). The postscript concerns someone sent to Palencia and honoured by the King, down to
   horses sent for his audiences.

## Files

- `t<folio>.txt`: token transcription per page, with `#` comments recording pass-2 corrections.
- `reading_<folio>.md`: reading, summary, gloss table and open rows per page.
- `READING.md`: the nine readings in sequence.
- `beam.py` and `cands.txt`: the decoder. Run `python beam.py t46r.txt`. `dec_<folio>.txt` holds the raw decoder
  output.
- `TOKENS.md`: the token vocabulary and glyph descriptions.
- `PASS2.md`: the second-pass brief. `agent_reports.md` holds the first-pass reports.
- `crop.py` and `bands3.py`: crop helpers. `img/` holds the full-res scans; it is not committed.

## Next steps

- A third pass on the open rows, splitting the merged tokens above in the transcriptions themselves (not only as
  decoder alternatives).
- Read code group 310, and the confessor's name on f. 50r.
- Nos. 45 and 46 (ff. 111, 113, with the clean text on f. 115) are the calibration letters. Checking their
  sign-to-letter pairs row by row would settle the remaining homophone doubts.

## Remaining gaps

- code groups 310 (f. 50r, probably Savoy), 441 (f. 49v, probably France), the recurring group z 6 z (ff. 46r-50r) and the confessor's name on f. 50r - blocker: no-key-material; not in Tomokiyo's key or the f. 115 decipherment; 310 occurs once, 441 twice (f. 49v C13, C44); context only
- blots and holes in the paper (f. 50r C13 and C31, f. 47v C16, f. 46r C9) - blocker: illegible; signs lost; no other copy of no. 22
- about 450 hole words: [?] words with legible signs, supplied letters (160), doubtful words (100), letter runs (21), ellipses - blocker: workable; passes 4 and 5 re-checked them on enlarged crops and the signs as written mostly do not give the word under the key (writer's slips, odd sign forms); open avenues: finish the f. 47v check, a per-sign doubt sheet for the odd forms, the 23 doubtful words of f. 49r

## Escalation

- [x] siblings: nos. 45/46 (ff. 111, 113) aligned with their decipherment on f. 115; Tomokiyo lists no other Pelissier letter (re-checked 20 Dec 2026)
- [x] clear-pages: f. 115 clear decipherment used for calibration; interlinear glosses checked
- [x] known-keys: Tomokiyo's Pelissier key applied and confirmed
- [x] print: Tomokiyo league.htm (no edition cited); web searches 18 Sept and 20 Dec 2026 found no printed decipherment of no. 22
- [x] key-rebuild: key calibrated on 1,764 aligned signs, look-alike classes split (GLYPHS.md)
- [x] retry: pass 4 (5 Oct 2026, every [?] re-cropped) and pass 5 (20 Dec 2026, doubtful and supplied words re-checked; 11 words firmed)

## Transcription doubts

- ⌶ with bars at top and foot (f. 46v C1 row end, "Po-nteaudomer") - read: between II = l and Ib = o, word kept (?); checked: image, decode; not settled
- hooked τ (f. 46v C1, "a repos") - read: no fitting value; checked: image, decode; word kept (?)
- 24 for t (f. 46r C7, "J'estois") - read: 24 = o under the key where t is needed; checked: image, decode; word kept (?)
- pound-shaped L (f. 46r C27, "ou plus") - read: u, not a p-sign; checked: image, decode; word kept (?)
- barred + (f. 47r C1, before "François") - read: h, no f-sign; checked: image, decode; word kept (?)
- flat-topped 6 in z 6 z (f. 50r C2) - read: the code group, with (?); checked: image, decode; whether 6^ and 6 are one group here is open
- blotted sign before "re" (f. 50r C31, "reprendray") - read: unknown; checked: image, decode; word kept (?)
- trailing small cross after "Ils" (f. 48v C39) - read: null or e; checked: image, decode; word kept (?)
- first sign of "Beauce" (f. 49r C4) - read: barred φ (i), so the signs give "ieauce"; checked: image, decode; word kept (?)

## Maintainer decisions, 20 Dec 2026

- Recounted strictly (README Conventions, 19 Nov 2026): supplied letters and words, letter runs (one word each) and ellipses
  inside the cipher stretches are holes. The figure falls from the 0.909 recorded on 5 Oct to 0.872; the lower figure stands.
- A word firmed in pass 5 only when every sign, as seen on the enlarged crop, gives it under GLYPHS.md; a reading that merely
  fits stays a hole. "Ele veult" is kept as the signs give it (the cipher's spelling of elle), not emended.
- The two "celuy (?)" on f. 50r are counted as the unvalued code group z 6 z (holes), not as words.
- The "illegible" blocker is kept only for blots and lost paper. Legible signs that do not give a word were relabelled
  `workable`, which puts the letter in the "read in part, open avenues" tier (87.2% ≥ 80%, key evidence from the sibling
  letters and f. 115); the class stays read in part.
- Nothing from print or a sibling was found that would supply the open words; no word was filled from context.
- Claims review of the page (20 Dec 2026), applied to the page and to these notes: the two [z6z] of f. 50r are now tagged
  as codes in `count_strict.py` (the split moves to 160 supplied, 5 codes; the 476 holes and 87.2% are unchanged); 441
  occurs twice on f. 49v (C13, C44), not once; [315] is on five pages; the key was reconstructed for nos. 45 and 46
  (ff. 111, 113), not "ff. 111 and 50"; the minister questioning Pelissier on f. 47r is Don Juan de Idiáquez, not the
  King; the two-armies line on f. 47r is Mayenne's judgement as Pelissier reports it; the f. 47v pressing "pour sa
  deliurance" is by an unread [?], not named as Mayenne. z 6 z is given as "most likely Mayenne (context only; the King
  is not excluded)". The page's 310 gloss (Savoy as Philip's son-in-law, Lorraine as alternative) and "four months
  before the Estates of 1593" were cut as not in these sources. The 2026-12-20 recount step in profile.json is kept as
  recorded and corrected by a later step.
