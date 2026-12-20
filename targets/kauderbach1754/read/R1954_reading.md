<!-- Reading of R1954 (round 30, 20 Dec 2026): the French cipher text of Kauderbach's despatch of March 1756 (with N. 21 of 16 March 1756), written word by word from read/machine_R1954_r30.txt, which is key.json applied to trans/R1954_r30.txt (the digits of trans/R1954_b29.txt with seven group boundaries marked "|", see Notes, Parse). Marks: letters in [ ] are letters the key does not give for the figures as transcribed (a letter or word supplied or corrected); [?word] = a word the figures carry only in part; […] = unread, [… n] = about n unread words (sizes estimated from the length of the decoded letters); [S./.], [Q./.] ... = the clear sigla of the copy (see Notes, Sigla). Not marked: u/v and i/j by position (the code has no v and no j), accents, apostrophes, capitals and word division, a doubled consonant (come printed comme), and letters of the decode that are a scribal repetition (satisfaccction, et et, ce ces, the false start refulpasecoutre), which are left out and listed in the Notes. Clear passages of the copy are in ⟨ ⟩ and are not counted. -->

# R1954, Kauderbach (The Hague) to Dresden, March 1756, with N. 21 of 16 March 1756

## Reading

<!-- measure: clear_markup=⟨⟩ -->

[…s] six mille hommes, ce qui est demander l'inpossible; quoiqu'il en soit, tres aparent et [?la] [?de] plus que probable que [C./.] se contentera sans cela de ce secours. Il est certain que le colonel Yorcke travaille de son cote a obtenir de sa [T./.] tout [ce] qu'il peut tendre a la satisfaction et tranquilite de [U./.] dans la situation embarrassante et tres delicate ou elle se trouve a tous egards, comme l'am[b]r y attend [au]jourdhui la reponse et les [ins]tructions de sa [C./.] sur les rep[re]s[e]ntations raportees ci dessu[s].

⟨Le Ministre de Hesse a reçu avant hier un Courier, on ne sait pas encore rien des depeches qu'il a apportées. Mais on croit que c'est pour demander le passage des Troupes hessoises par ce païs ci.⟩

⟨N. 21. Dat. 16 Mars 1756. R. Quoique les Etats de Holl. continuent leur assemblée ordinaire, ils n'ont cependant deliberé, jusqu'à ce moment ni sur la Requisition du Colonel York, ni sur le Memoire du Comte d'Affry dat. 1?.:⟩

Et il est tres certain que la deliberation sur ces deux objets restera en suspens jusqu'a ce [que] [Q./.] se soit expliquee sur les representations vives et pressantes que [W./.] a faites au comte d'Afry [… 2] sa [T./.] a entrer dans la situation qui s[…] [S./.], afin de la tirer de [… 5] entre ladite [T./.] et [P./.].

Il s'agit de faire consentir [Q./.] au secours des six mille hommes seulement que [S./.] reclame. Les [?motifs] don[t] [on] apuie cette demande sont que [S./.] ne peut refuser ce secours sans rompre [en] visiere a [B./.], qui prendra ce refus pour une infraction des [U./.]z, et s'en [?vengera] sur son commerce; que les [S./.] courront meme les plus grands risques en ce cas relativement a l'[inte]ret [co]nsiderable qu'ils ont dans les fonds de [C./.]; que si la [Q./.] [?veut] tenir absolument rigueur sur cet article, le parti de [la] neutralite succombera totalement, le peuple s'animera pour [C./.] et l'etat sera entraine malgre lui dans la querelle des [C./.]; et a faire son dernier effort, que si au contraire on donne ledit [?secours], le p[e]uple reflechira avec plus de sang froid sur se[s] propres [inte]rets; que l'une des deux, de [B./.] ou de [Q./.], doit tirer cet etat de [s]on [embarras]; que c'est le moment inportant pour [Q./.] pour gagne[r] [B./.] de vitesse a cet egard et la confiance de [S./.], au l[ie]u que sa [?repugnance] aux susdits secours et son refus pour la neutralite des Pais Bas ne peut qu'allarmer et re[veill]er la defiance sur ces dessein[s] contre les memes [?provinces]; enfin que tous ceux qui sont bien [inten]tionnes pour cimenter la [b]onne [inte]lligence et la paix n'en seront plus les maitres, et que [S./.] reduit a l'e[x]tremite [se]ra obligé de prendre le parti de se [jetter] [en]tre les bras de la premiere puissance qui sera a meme de la proteger, quelque cont[rai]re que l'autre [… 1] d'ailleurs ce parti a son [… 1] et a ses [inte]rets a d'autres egards.

Le comte d'A[…] a paru entrer en quelque facon dans ces rai[s]ons, et il semble qu'on est asse[z] [… 1] de sa bonne [?volonte]; cependant on s'[a]percoit a ses [… 2] que ses craintes et celles de sa [C./.] sont que le parti que les [Q./.] apellent abusivement republicain ne soit pas le maitre de borner le secours aux six mille hommes, ni d'empec[h]er que ce premier n'entraine d['au]tres demandes, et a la fin l'engagement de [… 1] viribus. Il donne pour [?raison] que ce meme parti n'a pas ete assez fort pour empecher seulement que la clause [… 2] etats generau[x] [… 1] retranchee; il exige d'ailleurs trop de l'etat [… 2] de l'etat en pre[te]ndant qu'on doive [… 1] sur une declar[a]tion formelle de la part du [E. C./.] que ce monarque n'exigera de [S./.] que […]

## Notes

- **Source.** Four DECODE images (not on disk in this session; DECODE login expired, 20 Dec 2026). The copy is in a
  different hand from the other nine letters. Transcription `trans/R1954.txt` (19 Sept 2026), its 314 uncertain digits
  resolved in `trans/R1954_b29.txt` (23 Oct 2026; seven places checked on the images then), parsed in
  `trans/R1954_r30.txt` (this reading). The letter starts and ends in mid-sentence (`[…s]`, `que […]`): the pages
  before and after are not in this record.
- **Parse (round 30).** The stream has no separators; where a piece has an odd number of digits, `decode.py` puts the
  stray digit where the pair frequencies prefer, which seven times broke a word that the other placement gives whole.
  The boundary is marked `|` in `trans/R1954_r30.txt`; no digit is changed: *jusqu'a ce* (14 63 24 | 33 19 21 | 6, not
  … 24 3 | 31 92 16 *ius-b-r-e*), *des six mille* (02 | 2 | 24 36 97, not 02 22 43 69 *de pas c l*), *ce refus* (21 | 1 |
  03 47, not 19 2 11 03 *a p re*), *confiance de* (21 02 | 4), *on s'[a]percoit* (24 | 9 | 49 43 01 29, *s per c oi t*, not
  24 94 94 30 *s m m an*), *declar[a]tion* (43 41 92 | 4 | 29 14 44), *cimenter la [b]onne* (41 | 3 | 44 09, not 41 3 *la*
  … *as y on*).
- **Key.** `key.json` with 49 = *per* (changed 20 Dec 2026 from *sa*; see NOTES item 10). Here 49 gives *s'[a]percoit*.
- **Scribal repetitions left out (not holes):** *satisfac-c-c-tion*; *et et l'etat*; *dans ce ces raisons*; the false
  start *ne peut refu-l-pas-e-cou-tre-* before *refuser ce secours*; *l'aut-et-re*; *le* before *[au]jourdhui*; *ci
  dess-s-u*.
- **Code 21 where *inte* is wanted (four times, this copy only):** *l'[inte]ret* (69 21 03 29), *[inte]rets* (21 03 29 24,
  twice), *[inte]lligence* (21 69 69 14 72 37 21); and *bien [inten]tionnes* (21 3 29 14 44). 21 = *ce* reads in some
  twenty other places of this letter. Not adopted as a key value: marked as holes.
- **One-digit look-alikes not adopted** (the key is rebuilt here, so the README one-digit rule does not apply, and the
  images were not available to check them): *[la] neutralite* (42 *ra* for 41 *la*), *[jetter]* (06 49 71 92; the image
  shows 4 where *jetter* needs 29), *l'e[x]tremite* (93 *il* for 97 *x*), *d['au]tres* (09 *ne* for 04 *au*), *tout [ce]*
  (41 *la* for 21 *ce*), *rai[s]ons* (29 *t* for 24 *s*).
- **Sigla** (clear signs of the copy, read from context; identifications in NOTES, "Sigla"): [S./.] Holland (the States
  of Holland, the Republic); [Q./.] France; [P./.] England; [B./.] England (a second sign, or a misread P, in this hand);
  [U./.] the Princess Governess (in *infraction des [U./.]z* a different sign, probably *traitez*); [T./.] and [C./.]
  *sa Cour* / *sa Majesté* where they follow *sa*, and [C./.] England in *les fonds de [C./.]*, *s'animera pour [C./.]*;
  [W./.] not settled (a Dutch speaker to d'Affry: the Grand Pensionary is likely); [E. C./.] the King of Great Britain
  (*ce monarque*).
- **Unread runs** (sizes estimated): f. 2 *ie p pr ce r* before *sa [T./.]* (2), *qui s[…]* (1), *de g c t r · a u e s ou e k
  que r ou u e* (5, probably *l'embarras ou elle se trouve*); f. 3-4 *a son · le me* (1), *l'aut et re ·* (1); f. 4 *asse ·
  su a on de* (1), *a ses qu z d n ou on on s* (2), *de pas il ti au* (1), *la clause i l an s* (2), *generau mu ·* (1), *de
  l'etat du re · p* (2), *doiue · o l e r* (1).
