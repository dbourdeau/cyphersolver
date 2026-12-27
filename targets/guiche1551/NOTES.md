# La Guiche (Rome) to Montmorency, 22 Nov 1551: catalogue no. 10 (part)

Status: read (25 Dec 2026: 166 of 169 cipher words, 98.2%, strict count, `houtrouw/reading.md`; an independent re-solution, George Lasry solved the letter in 2022)

## 25 Dec 2026: the whole letter, and George Lasry's solution of 2022 (issue #3753)

This section wins over everything older below.

- **Earlier solution.** George Lasry solved this letter in 2022. Cryptiana says so (`code/henryii.htm`, BnF fr. 3138 f. 59) and shows pictures of the decipherment of ff. 59r, 59v and 60v (`code/GL.htm`). Our target said "no decipherment"; that was wrong. The key here was broken without it, so the method stays ciphertext-only, as an independent re-solution. The review compared the pictures with the reading below: they agree, and the four-dot sign is open there too.
- **The cipher is not all on f. 60v.** The letter begins on f. 59r: seven lines of cipher at the foot of that page and a line and a half on f. 59v. Jacob Houtrouw (TheLightningCount), with Claude, transcribed and read them and copied f. 60v again. Files in `houtrouw/` (CC BY 4.0).
- **Six signs told apart:** three separate slanted strokes on a base = g (was filed as the l sign), g with its tail swept left = u/v, three uprights and two bars = ll, one upright and two bars = mm, two crossing loops = h (one word), trident = x (one word). The values were fixed from ff. 59r and 59v before f. 60v was opened again.
- **Count** (measure_text, cipher words only): f. 59r 56 of 57, f. 59v 12 of 13, f. 60v 98 of 99, together 166 of 169. Holes: c[h]oses, deu[x], the four-dot sign.
- **Clear words corrected:** "[?Mignet]" is Niquet; "de la Seance" is "et que sçavez"; "Car ledict personnage" is "J'ay dict au personnaige".
- No other letter in this cipher in fr. 3138 (all 102 views looked through by the contributor).
- Replay: `python houtrouw/replay.py` gives `houtrouw/decryption.txt`.

Catalogue entry 10 ("La Guiche (Rome), Noailles (Venice), Seure (Lisbon)", class C) grouped three ambassadors'
letters in two BnF recueils. Worked 2026-09-21 (one session, Claude Opus 5). Split on 14 Oct 2026 from the joint
entry under the one-key rule: Noailles 1558 (`../noailles1558/`) and Seure 1558 (`../seure1558/`) are different
ciphers, each with its own page; see section 2.

Outcome (20 Dec 2026): **La Guiche read in part, open avenues (key recovered ciphertext-only)**: 92 of 99 cipher
words read by the strict count (`dec20/reading.md`); the struck-through opening now reads as sentences. Earlier:
429 of 431 tokens have a value (measured, 14 Oct 2026); the struck-through opening read only in fragments.

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): the audit graded the letter
C; read through line by line here, **L2-L12 read** as French sentences (350 of 431 tokens, one open code sign `::`);
the "…" in `texts/laguiche1551_decryption.md` are clear words not copied, not cipher holes. Only the two struck-through
lines L0-L1 (81 tokens) read in fragments (blocker: the writer's deletion). Reading figure 81.2% of tokens; 99.5% was
tokens with a value.

## 1. La Guiche → Montmorency, Rome, 22 Nov 1551 (fr. 3138 no. 22)

Gallica btv1b90601662, view 65 (f. 60v–61r; the cipher is all on f. 60v, signature "Claude de la Guiche e. de
Mirepois" on f. 61r). About 13 lines of cipher set inside clear text. The first two lines are struck through by
the writer. No decipherment on the leaf, the next leaf or in the margin.

- Transcription: `guiche_ct.txt`, 406 signs, 22 distinct (sign codes in the file header). Made from full-resolution
  crops of each line.
- System: a simple substitution, one sign per letter, no word division. 22 signs map onto the 22-letter alphabet
  of the period. `3`=e is 16% of the text.
- Attack: `solve1.py` (permutation annealing with swap moves, `fr-1530-despatches` 5-gram, no spaces, 16 restarts)
  gave "le conte sainctefiore est mal satisfaict" on its best restart. The first free many-to-one annealer
  (`solve.py`) collapsed onto i/x and failed. `refine.py` then fixed the confirmed signs and re-annealed the others.
  Corrections were made by hand from context: F=qu ("que facilement"), 8=p ("party pour", "pourroit"), P=y ("avec
  moy", "roy"), A=v ("vous", "service").
- Key: 3=e t=r #=i e=u Q=t B=s r=a f=d d=n 4=o o=o (second o) p=c W=l (also g in "Diego") F=q D=m P=y A=v g=f
  8=p X=g; c and 5 (1–2 occurrences) are unassigned.
- Reading (`reading_raw.txt`, then the text below with the clear words around it). Normalised, [?] = unsure:

  > [struck: Dom Diego (a faict) constituer prisonnier en ce(ste ville) … un Siennois … croy que … est au dit …]
  > le procès duquel j'ay trouvé moien de veoir, *affin de informer led. Sr cardinal du contenu en icelluy pour
  > selon cela mettre tel fondement qu'il advisera* : … l'am[bass]adeur de Senes qui estoit icy, lequel est party
  > pour s'en retorner a Senes avec Dom Diego. … Le conte [de] Sainte Fiore est mal satisfaict de […], et que
  > facilement se reduiroit au service du roy … *[clear: de la Seance]* … le service … *Car ledict personnage qui
  > estoit icy tractant* avec moy la faire du sieur +arna+e a dorne[?] *la responce qu'a…* … vous informer du …
  > que le roy pourroit avoir du dict sieur +arna+e et aux [?] … des conditions qu'il demanderoit.

- The subjects are the Sienese envoy leaving Rome with Dom Diego (Diego Hurtado de Mendoza, imperial ambassador and
  master of Siena, a few months before the Sienese rising of July 1552), and the Count of Santa Fiora (a Sforza,
  the pope's relation) being discontented and ready to come over to the king's service, on conditions. This is the
  Parma war winter.
- Open: the name "sieur +arna+e" (signs `t r t d r t 3`; the `t` there may be a plain + distinct from the barred
  sign read r); signs c and 5; the struck-through first two lines, which read only in part. Grade: key C (secure
  for the 15 signs above), text M where marked.
- Prior art: web search found no edition of this letter; no decipherment in the volume.

## 2. Noailles 1558 and Seure 1558: split off

Split on 14 Oct 2026 under the one-key rule (George Lasry, 14 Oct 2026). Catalogue item 10 grouped three letters in
three different ciphers. Noailles's Venice letter of 13 Nov 1558 (fr. 3151 no. 33, another symbol alphabet, with a
marginal decipherment of the time) is now `../noailles1558/`; Seure's six Lisbon letters of Dec 1558 (fr. 3151 nos.
39-44, homophonic with numeral codes) are `../seure1558/`. Each is a different cipher with its own page. This entry
is La Guiche's letter only.

## Blind shape plate guiche1551-2911 (Brice Dudout, 29 Nov 2026; files in `dudout/plate_2911/`)

The transcription is "llm from images" with no human review. Ten signs where one look-alike blocks or bends a word were
put on a blind shape plate (shapes only, no value shown), with three hidden controls. The selection rule and the
integration criteria (`dudout/plate_2911/REGLE-SELECTION.md`, sha256 ec0d32aa..., 29 Nov 2026) were hashed before any
thumbnail was cut and before the answers; one amendment tightened five boxes before the answers. Answers: 3/3 controls.

- Recoded, key unchanged, in recoded copies `dudout/guiche_ct.txt` (transcription), `dudout/reading_raw.txt` (decode) and
  `dudout/reading.md` (reading); `guiche_ct.txt`, `reading_raw.txt` and `texts/laguiche1551_reading.md` are left as they
  were. L0 9th sign Q -> g, "fit" (the frozen rule calls it the 8th sign, a miscount: erratum in `dudout/plate_2911/RESULTAT.md`); a pale e
  after "cest", "ceste"; L1 "5" is a 3 (e), the word stays obscure; L4 F -> f, "Dom"; L6 X -> W, "facilement";
  L6 4 -> Q, "reduiroit"; L6 last 8 -> P, "roy"; L10 p -> g, "informer". The "slips" of section 1 for incormer and
  facigement were reading errors of the first pass, not the writer's.
- Open: L1 "croy q?e" and L10 "ser?ice" were answered "none / other" with the remark "a 9 or a g": the same tailed 9
  at both places, perhaps a u/v homophone outside the key (not applied; "serfice" is still read "service").
- Read share: `texts/laguiche1551_reading.md` 0.887 (165 words read, 21 holes); `dudout/reading.md` 0.898 (168, 19). Still read in part.

## 20 Dec 2026: print, struck lines, strict count (Claude Opus 5.5)

- **Print (Ribier 1666).** Vol. 2 of Ribier's *Lettres et memoires d'estat* is on archive.org as a Google scan,
  `bub_gb_qWTswSr32NYC` (OCR text `.../bub_gb_qWTswSr32NYC_djvu.txt`, fetched by curl; the other two archive.org copies,
  `bub_gb_Tbs9UbObcPUC` and `bub_gb_bOnmNv2ZLVoC`, are vol. 1). Grepped for Guiche, Mirepoix, Fiore/Flore, Sforza,
  Adorne, Diego and the Rome letters of Nov 1551. La Guiche's letter of 22 Nov 1551 is not printed and no
  decipherment is. Two passages bear on its content:
  - Cardinal du Bellay to the King, Rome, 21 Jan. (margin year M.D.XLIX; the OCR prints the year as 1545), pp. 189-191:
    a friar, for years confessor of "le Seigneur Barnabo Adorne", brings his proposal to take Genoa for the King, with
    the recompense he asks for himself and his sons if it fails. This is the Genoese "sieur Barnabe Adorne" of the
    cipher, whose "conditions qu'il demanderoit" La Guiche promises to report.
  - A letter to the Constable from Rome, Nov. 1551, pp. 355-356 (signed "De la Croix" in the OCR; it follows Boucher's
    letter of 20 Nov and speaks of the fourteen cardinals just made): "Dom Diego et l'autre Ambassadeur Dom Jean se sont
    departis d'icy". The cipher has the Sienese envoy "party pour s'en retorner a Senes avec Dom Diego".
  These are outside evidence for names and events the ciphertext-only key gives (`outcome.key_evidence`).
- **Struck lines.** On the view 65 image the second, eighth and thirteenth signs of L0 have the descending-stem o shape
  that the transcription gives as 4 in L2 "trouve" and at the end of L4 "dielo", not the closed-head t sign (Q) of L0
  signs 11, 16, 18 and of L2x "pratique". Recoded in `dec20/guiche_ct.txt` (a copy of `dudout/guiche_ct.txt`, which is
  left as it was), the struck lines decode as "domdielofitconstituerprisonnierencesteuile /
  vnlsenoismoieiecroyqfeauresesteaduertyle": *Dom Die[g]o fit constituer prisonnier en ceste vile vn[g] Senois,
  [?moie] ie croy q[u]e aures esté adverty. Le procès duquel i'ay trouvé moien de veoir ...* The writer struck the
  lines but they are legible; the gap "illegible" is withdrawn.
- **L7.** The run "le servi" goes on at the head of the next line with two signs, p 3 (c e), before the clear
  "qu'il peut faire": "le service" (the p has a stroke across it; read as the barred p it gives "servise", the same word).
- **Strict count** (`research/reading_audit/v10_relabel.py` `measure_text`, cipher words only, `cipher_markup` ⟨⟩):
  before, `dudout/reading.md` 87 of 105 (0.829; six of its holes were bare `[…]` marks for clear words between the
  cipher spans, so 87 of 99 without them); after, `dec20/reading.md` 92 of 99 (0.929). Holes: Die[g]o x2, vn[g], q[u]e, ser[v]ice, [?moie], [::].

## Transcription doubts

- Q or 4 (L0 signs 2, 8, 13) - read: 4 (o); checked: image, decode; the descending-stem o shape transcribed 4 in L2 "trouve" and at the end of L4 "dielo", not the closed-head t (Q) of L0 signs 11, 16, 18; gives "dom", "dielo", "constituer". No independent transcription.
- p 3 (head of L8, the p crossed by a stroke) - read: c e or s e ("service" or "servise"); checked: image, decode; the word is the same either way. No independent transcription.
- W (L0 sign 7, L1 sign 3, L4 sign 37, where g is wanted) - read: l by the key, g by the sense, marked as holes; checked: image, decode; a III shape at the Gallica full resolution, not told apart from the l sign of L3 "lambassadeur". No independent transcription.

## Maintainer decisions, 20 Dec 2026

- The three W where the sense wants g (Diego twice, "ung") are holes, not read: the key gives l, and a second value
  for a sign is marked under the decryption rule (README Conventions, 16 Nov 2026), even though the key file has noted
  "also g in Diego" since September.
- The tailed 9/g sign in "q?e" and "ser?ice" stays unvalued (two occurrences, plate 2911 "none / other"): 2 holes.
- "le service" (L7-L8) counts as read: the word is the same whether the stroked p is c or s (the rule for a sign that
  cannot be told apart, applied by analogy with the one-digit rule's "the word counts as read either way").
- "vile", "aures", "Senes", "Senois" are read as the key gives them (spellings of the time); no letter supplied.
- The new reading is a new set of files in `dec20/` (transcription, decryption, reading, translation); the first-pass
  files and Brice Dudout's recoded copies are left as they were. `outcome.texts` now has one entry for the letter, the
  `dec20/` one, so that the letter is counted once (two entries summed it twice, "179 of 204 words"). The first-pass
  entry and Brice Dudout's entry (his recoded copy, reviewed by him 29 Nov 2026, B; 0.898 with the clear words, 87 of
  105 cipher words, 0.829) are folded into its note; their files stay in the folder and the entries are in the git
  history. His credit (`outcome.credits`) and his plate (`outcome.sign_check`) are unchanged.
- The stale by-eye `fraction_coherent` (0.87) is dropped; `fraction_read` is now the strict word share, 0.929.
- Class: read in part, open avenues (92.9% of cipher words read, at least 80%; key evidence from Ribier; siblings,
  clear pages, known keys and print done). Two gaps are `workable` (l-for-g sign, "moie").
- No `decode_updates/queue.json` entry: the notes name no DECODE record for this letter, and DECODE was not searched
  for one this session.
- The page was rewritten in its head, glance box, sections 02 and 04 and Sources, with a new Open avenues section; it
  needs the claims review and `--reviewed` (left to the coordinator).
- Clear words not transcribed are written `…` without brackets in `dec20/reading.md`, so that the cipher-only count
  does not take them for unread cipher words.
- Claims review of the page (20 Dec 2026): the siblings step counts as done on the scope it covered (the leaf, the next
  leaf, the margin and Morvilliers' 1549 letter, fr. 3138 view 70). The rest of fr. 3138 was not searched for another
  letter of La Guiche in this cipher; conservatively it stays an open avenue (below), and the open-avenues tier stands.
- "du dict sieur" (L11): the decryption has "dudidictsieur", the syllable "di" written twice (a dittography of the
  writer). `dec20/reading.md` and the page now give it as the cipher has it, "du didict sieur", with a note; a mark
  inside the word (di‹di›ct and the like) splits it into three words for the counter, so the word is left whole. It
  counts as read, as before: re-measured 92 of 99, unchanged. "l'affaire" (L8, decryption "lafaire") is now "l'afaire",
  the spelling the key gives; count unchanged.
- Correction to the 20 Dec strict-count note: six, not four, of the holes in `dudout/reading.md` were bare `[…]` marks
  for clear words (87 of 105 with them, 87 of 99 without).

## Files

- `guiche_ct.txt`: La Guiche transcription. `reading_raw.txt`: decryption per line with the key above.
- `solve.py` (failed free annealer), `solve1.py` (permutation annealer), `refine.py`.
- `dec20/`: the 20 Dec 2026 transcription (`guiche_ct.txt`), decryption (`reading_raw.txt`), reading (`reading.md`) and
  translation (`en.md`); the key as applied is in `texts/key.md` (20 Dec block).
- Images: `research/gallica_sweep/btv1b90601662/`, `research/gallica_sweep/btv1b9059865k/`, `research/gallica_sweep/hi/` (git-ignored).

## Remaining gaps

Measured 25 Dec 2026 (`houtrouw/reading.md`, cipher words only): 166 of 169 read, 3 holes.

- f. 60v: the four-dot code sign (::) after 'mal satisfaict de' - blocker: open-codes; one occurrence, open in George Lasry's decipherment too; conjecture 'l'Empereur' (grade I)
- f. 59r c[h]oses and f. 59v deu[x] - blocker: too-short; each sign stands in this one word only, the words are not in doubt

## Escalation

- [x] siblings: checked the leaf (f. 60v-61r), the next leaf and the margin of La Guiche's letter, and Morvilliers' 1549 letter in the same volume (fr. 3138 view 70, with its decipherment, a different key); the rest of fr. 3138 was looked through on 24 Dec 2026 by Jacob Houtrouw (102 views, no other letter in this cipher; before that see Maintainer decisions, 20 Dec 2026, and Open avenues)
- [x] clear-pages: La Guiche has no decipherment on the leaf, the next leaf or the margin
- [x] known-keys: 20 Dec 2026, the repository searched for keys of French correspondence from Rome c. 1551, of La Guiche and of fr. 3138: only Morvilliers's 1549 despatch (fr. 3138 no. 24, f. 70, another alphabet); none values the code sign or the tailed 9
- [x] print: 20 Dec 2026, Ribier, Lettres et memoires d'estat (1666), vol. 2, OCR text of archive.org `bub_gb_qWTswSr32NYC` grepped: no copy of this letter, no decipherment; Barnabo Adorne (pp. 189-191) and Dom Diego's departure from Rome in Nov 1551 (pp. 355-356) are there (see the 20 Dec section). A web search (20 Dec) found no edition either
- [x] key-rebuild: permutation anneal (solve1.py) plus refine.py with fixed signs; qu, p, y, v fixed by context
- [x] retry (20 Dec 2026): the struck lines re-read on the image; three o signs of L0 recoded and two signs added to L7, so L0-L1 read as sentences (`dec20/`); the l-for-g sign and 'moie' stay open
- [x] retry: the second pass of 30 Sept 2026 re-read every doubtful sign on the image with the extended key (+ = b, ff c = ss, the L2x run, X -> B in 'service'), see Corrections

## Corrections

- **30 Sept 2026 (reported while quotations were pulled for Lasry's list; checked on `guiche_ct.txt`,
  `reading_raw.txt`, the key above and the view 65 image, main checkout `gallica_sweep/hi/g65full.jpg`).**
  (a) The site's portrait strip named the recipient as Henry II. The letter is to Montmorency: the close on f. 61r is
  "Monseigneur, je prie Dieu vous donner ...", and the king is in the third person ("au service du roy"). The
  guiche1551 recipient in `docs/_portraits.json` is now Anne de Montmorency (`portrait_anne-de-montmorency.jpg`, the
  file already used for gramont1529, raince, rome1536), and the strip on `docs/guiche1551.html` was regenerated to match.
  (b) The reading had "la m… de ceux de Sienes qui estoit icy". L3 `W r D t r F c r f 3 e t f 3 B 3 d 3 B` gives
  "lamraq?adeur de senes", with no "ceux": the text is "l'am[bass]adeur de Senes qui estoit icy", the Sienese envoy
  that "lequel" then refers to. The bracketed signs `t r F c` give r a q and an unassigned sign with the key; "bass"
  is inferred from context (grade I). The clear line just above this run ends "... les propos que Mignet[?] a tenus a",
  which fits. Both "Sienes" of the sentence are now "Senes", as deciphered.
  (c) The page had "mal satisfaict, et que"; L5 ends `f 3 3 Q` "de et", so it now reads "mal satisfaict de …, et que",
  as here. On the image a four-dot sign (::), not in `guiche_ct.txt`, stands between "de" and "et"; not deciphered,
  perhaps a code for a name.
  Leads seen while checking, not acted on (the key, counts and grades are unchanged): (1) after "qu'il advisera" the
  image has a cipher run of 24 signs that is not in `guiche_ct.txt`; in the file's codes `r W r 8 t r Q # F e 3 F e r e
  3 B 3 d Q 3 d f e`, it gives "a la pratique qu'aves entendu". (2) The sign transcribed `t` at the fourth place of L3
  and in "+arna+e" (L9, L11) is a plain cross, distinct from the barred cross that is r: read as b it gives
  "l'ambassadeur" and "du sieur Barnabe Adorne" (L9 "... a dorne"), perhaps Barnaba Adorno. (3) `F c` stands for "ss"
  in both places it occurs: "l'am[bass]adeur" (L3) and L12 `r e F c #` "au?i", i.e. "aussi" where the page has "aux [?]".
  These need a re-transcription pass.

- **30 Sept 2026, second entry (filling the gaps in the quotation for Lasry's list; image `gallica_sweep/hi/g65full.jpg`,
  line crops at full resolution).** The three leads above were checked and applied.
  (1) The 24-sign run after the clear "qu'il advisera" is now `L2x` in `guiche_ct.txt`
  (`r W r 8 t r Q # F e 3 F e r e 3 B 3 d Q 3 d f e`); with the key unchanged it reads "a la pratique qu'aves
  entendu" (grade H key / C reading: every sign has its established value).
  (2) The plain cross (no bar), new code `+`, is b: L3 "l'ambassadeur" (`W r D + r F c r f 3 e t`), L9 and L11
  "Barnabe" (`+ r t d r + 3`, the barred cross in the middle is r, as in "sieur" just before and "Adorne" just after).
  The name is "le sieur Barnabe Adorne", presumably a Genoese of the Adorno family, not identified (grade M).
  (3) `F c` = ss in both places (L3 ambassadeur, L12 "aussi"); c is no longer unassigned.
  (4) L10: the image has the barred p (s) where the transcription had X, so "du service" (the v of service is written
  with the sign read f elsewhere, and "informer" has the c-sign for f: look-alike slips, read by context, grade M).
  (5) The four-dot sign after "mal satisfaict de" is in the transcription as `:`. It occurs once, so it cannot be
  deciphered; it is a code for a person or power. Context gives a conjecture: "et que facilement se reduiroit au
  service du roy" means the count was then in someone else's service, and Sforza Sforza, count of Santa Fiora, had
  gone back into Charles V's service after Paul III's death (Treccani, Dizionario Biografico, "Sforza, Sforza").
  The page reads "mal satisfaict de [l'Empereur?]" (grade I); the Pope is the alternative.
  (6) The clear lines between the runs were read from the image: "... qu'il advisera [cipher] Et aussi pour dire aud.
  Sr cardinal les propos que Mignet[?] a tenus a [cipher: l'ambassadeur ... Dom Diego] Et pour ce que ledict Sr
  cardinal a commancé a vous escripre de ceste affaire, je m'en remettray a ce qu'il vous en escripra. J'entendz que
  [cipher: le conte Sainte Fiore ...]". The reading on the page now runs continuously from the Sienese envoy to
  Santa Fiora.
