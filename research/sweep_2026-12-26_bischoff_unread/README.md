# Bischoff's unread early pages sweep (2026-12-26)

Eight early pages that Bernhard Bischoff marked as unread or doubtful in "Übersicht über die nichtdiplomatischen
Geheimschriften des Mittelalters" (MIÖG 62, 1954, pp. 1-27). Each leaf was opened, transcribed and tested.

| # | Page | Date | Result | Row |
|---|---|---|---|---|
| 1 | Leiden, VLQ 63, f. 3r | 8th c. | Unread. One faint row of 12-14 signs, probably a sign alphabet and not a message | yes |
| 2 | Cologne, Dom 43, f. 56v | late 8th c. | Unread. Seven signs in an ornamental panel; too short to test | yes |
| 3 | St. Gallen, Cod. Sang. 270, p. 52 | 9th c. | Not a cipher lead: looks like miswritten plain Latin (my proposal) | no |
| 4 | Vatican, Reg. lat. 314, f. 117r-v | 9th c. | **Best lead.** A page and a half of Latin with most letters left out; only the opening of one formula was ever resolved | yes |
| 5 | Vatican, Pal. lat. 216, f. 70v | c. 800 | Mostly read by Bischoff (tentatively). The words at the two line ends, cut by the binding, stay open | yes |
| 6 | Deusdedit = Vat. lat. 3833, ff. 88v-90r | early 12th c. copy of 8th c. leases | Unread number signs. The copy is later than 1100 | yes |
| 7 | Wolfenbüttel, Weiss. 14, f. 40v | early 9th c. | Name read except its first letter: `?udinfridus` (second letter is my addition) | yes |
| 8 | Munich, Clm 14763, ff. 211v-212r | late 11th c. | Not a lead: known vowel cipher, read by Bischoff except one word | no |

No row has a `vetting` block, because Bischoff's reprint with additions (*Mittelalterliche Studien* III, 1981, 120-148)
could not be opened. It is the first thing to check for every row.

## Second pass: trying to solve them (same day)

| # | Page | Outcome |
|---|---|---|
| 4 | Reg. lat. 314 | **Dream list and character list read** against edited texts (Cambridge, CCCC 391, and the collective lunar of Tiberius A.iii and Sloane 475); the month notes are a zodiac-man text. Charter and most of the two formulas still unread; no source for them in 10.3 million words of printed letters and formulas, Zeumer's *Formulae* and Bischoff's Salzburg letters (1973) included. Now `targets/reglat314/` |
| 5 | Pal. lat. 216 | Prior reading found: W. Levison in Krusch's edition of the *Vita Landiberti*, MGH SS rer. Merov. VI (1913) p. 312, "+ Ego enhm(?) in dei nomen", last word unread. Nothing to add but the place of a name; the line ends are in the binding |
| 7 | Weiss. 14 | Red signs look like Greek minuscule letters (delta, iota, rho, sigma), which supports `?udinfridus`. The first sign looks like eta, so *Hudinfridus* is my proposal. No such name in the Weissenburg charters (Zeuss), the Weissenburg list in the *Libri confraternitatum*, or Förstemann |
| 3 | Sang. 270 | Steffens (pl. 53, French edition) calls it a writing exercise in another hand. Proposal: *... et dilectio assidue sit inter me uosque*, with c/e and u/n confused. Not a cipher |
| 8 | Clm 14763 | No change: *casus* stays my proposal for one word |
| 6 | Vat. lat. 3833 | Not solved. The sum on f. 89v cannot fix a sign: see below |
| 2 | Cologne 43 | Not solved, and cannot be from these signs alone: see below |
| 1 | VLQ 63 | Not solved. No match with the alphabets tried: see below |

- **The sum on f. 89v.** Two whole-solidus figures are missing, and a marginal note adds *Teganellum* at `ð Q2 auri sol`, a second
  unknown sign. With `UR` as a number of siliquae (24 to the solidus) and the two missing figures as whole solidi, 22 of the 23
  values from 1 to 23 still balance. Without the marginal item the sum would give 12, which is therefore not a result.
- **Editions of the leases.** Volumes 00 and 01 of the archive.org scans of the *Liber Censuum* were searched for the leases: no hit.
- **Cologne.** Among 3,433 seven-letter forms seen three times or more in two Latin editions, 1,025 have seven different letters and 87
  have the pattern with signs 1 and 3 equal. Any of them would fit, so no reading could be tested.
- **Sign alphabets.** St. Gallen, Cod. Sang. 876 pp. 278-280 (seen in Chrome) has Hebrew, Greek, Latin and Aethicus alphabets with letter
  names. Leiden: the first sign resembles the Aethicus *becah* and the Φ its *iosithu*, but the order and the other signs do not follow
  any of the four. Cologne: only the Φ matches. Other invented alphabets (Derolez) were not compared.
- **Routes.** e-codices now resets curl and opens in Chrome. The HAB catalogue page for Weiss. 14 gave a 504 and later did not load.

The sections below are the first pass; where they differ, this one holds.

## Routes

| Host | Leaves | How |
|---|---|---|
| Leiden Digital Collections | VLQ 63 f. 3r | curl gets an "Access Blocked / captcha" page; the item page opens in Chrome |
| Dombibliothek Köln | Cod. 43 ff. 56v, 94v; description page | IIIF by curl |
| e-codices | Cod. Sang. 270 p. 52 | IIIF, curl with `--http1.1` |
| DigiVatLib | Reg. lat. 314 f. 117r-v in normal and UV light; Vat. lat. 3833 ff. 88r-90r, and about ten more leaves of it to find the leases | IIIF by curl |
| Bibliotheca Laureshamensis | Pal. lat. 216 f. 70v | Chrome |
| HAB Wolfenbüttel | Weiss. 14 f. 40v and a few neighbours | curl |
| MDZ Munich | Clm 14763 images 00421-00426 | IIIF by curl; its search page gave an error |

- **Heidelberg.** DigiVatLib has no manifest for Pal. lat. 216 (404). `digi.ub.uni-heidelberg.de` showed a bot check and
  then "Access denied" in Chrome, so I stopped on that host. The Lorsch portal is a separate public site and opened
  normally, but its viewer may load images that Heidelberg hosts.
- **Size.** Clm 14763 is served at 1182 and 1272 px wide, under the 1,500 px asked for. Pal. lat. 216 was read on screen in the
  zoomed viewer, so its pixel width was not measured. The other leaves were seen at 1,767 px or more.
- No image is in git.

## Searches

- **Repository** (`known.py`, about 18 forms of the shelfmarks): hits only in the plan files. None of the eight is held.
- **DECODE** (8 terms): no relevant record. That search is shallow, so this is weak evidence.
- **Web** (12 searches: 10 on the eight pages, 1 on the month text, 1 on the dream lunar): no reading later than 1954 found.
- **Not opened:** Bischoff 1981, the CLA volumes, Derolez *Runica Manuscripta*, De Meyier 1975 (Leiden), Butzmann 1964
  (Weissenburg), Wilmart II 190 and Bethmann, *Archiv* 12, 274 (Reg. lat. 314), Fabre, Stevenson and Duchesne (leases),
  Svenberg 1936 (lunaria). "No reading found" means only that these searches found none.

## 1. Leiden, Universiteitsbibliotheek, VLQ 63, f. 3r

Bischoff no. 57: "Ungelesen; etwa ein Zeichenalphabet". One faint row, upside down in the lower margin. In order, with every
identification uncertain: circle with inner mark and ascender; R-like ligature with a stroked letter; m- or omega-like sign with a
Z-shaped tail; Є joined by a bar to three uprights; Z; Φ or barred O, then two uprights; barred D and a stroke; double loop;
IP ligature; q joined to y; 2-like sign with a dotted tail; C; Θ; slanting stroke with a small mark; barred p or q joined to uprights.

No gloss and no second row were seen. There is no repeated sign I can be sure of, which fits an alphabet better than a message.
Greek letter values were tried on the Φ, Θ, Z, C and Є signs and gave no word. The other simple systems need letters, so
they do not apply.

## 2. Cologne, Dombibliothek Cod. 43, f. 56v

Bischoff no. 58: seven signs. The library dates the book to the end of the 8th century or about 800, central Italy, and its
English description says: "Undeciphered cryptographs on f. 56v, inside shaft of initial T". They lie
sideways in the lower panel of the T of *Tobias*: C or open ring; cross with two bars; C; hooked dash; Φ; knot like ∞; S-curve.

- **Ornament or writing?** I compared the large initial on f. 94v, which is plain interlace from top to bottom. The T
  panel is filled quite differently, and a Φ and a double-barred cross are not leaf or interlace forms. That favours real signs,
  but leaf strokes, dashes and a twisted band share the panel, so ornament is not excluded. The smaller initials were not checked.
- Seven signs with none surely repeated cannot be tested by any method. Only a matching sign alphabet could read them.

## 3. St. Gallen, Stiftsbibliothek, Cod. Sang. 270, p. 52: no row

Bischoff lists it under anagrams (no. 5): "Nicht gelesen", with a plate in Steffens, *Lateinische Paläographie*, Taf. 53, which was
not opened.

Transcription: `sacitas et dileatio assidce sit int mcnosp`. An *l* stands above the *c* of `assidce`, there is a dot above and a
dot below the *o* of `nos`, and the last letter may be f.

- Next and previous consonant for vowels, one step forward or back, and reversal were run on `mcnosp`, `assidce`, `sacitas`
  and `dileatio`. None gives a word. As anagrams, only `sacitas` comes close (the letters of *castitas* less one t).
- **Proposal, not a reading:** plain Latin written badly, such as *castitas* or *sanctitas et dilectio assidue sit inter ... nos
  semper*. The *l* over `assidce`, the `mc` and the dots are not explained by it.

Most words are plain already, so it is not a cipher lead.

## 4. Vatican, Reg. lat. 314, f. 117r-v

Bischoff no. 7, omission of letters ("geheimschriftliche Absicht nicht sicher": he was not sure secrecy was meant). He
identified the parts: the months with day length and zodiac signs, a dream lunar, a charter, and two letter formulas. He
resolved only the opening of the first formula: *Almificus atque summus caelestis deus in sacrae religionis auctoritate [?]*.

The UV images on DigiVatLib make most of the leaf legible. Each word keeps a few letters, often the first, with points between
words. The transcriptions below are quick and many letters are uncertain. `/` is a line end, `...` is lost text.

**Months (117r, top).** Each entry has month, hours of daylight and sign. All twelve can be followed:

| Month | Hours | Sign | Month | Hours | Sign |
|---|---|---|---|---|---|
| `mmr` March | xi | `s art` Aries | `ms` September | xiii | lost |
| April (rubbed) | xii | `s ta` Taurus | `md` or `mo` October | xii | `s scrp` Scorpio |
| `mm` May | xiii (partly covered) | `s g` Gemini | `mn` November | xi | `s sgt` Sagittarius |
| `mi` June | xiiii | `scc` Cancer | `md` December | x | `s k..` Capricorn |
| `mi` July | xv | `s lo` Leo | `mi` January | ix | `s aq` Aquarius |
| `ma` August | xiiii | `s urg` Virgo | `mf` February | x | `ps` Pisces |

The hours rise and fall evenly from 9 in January to 15 in July, which confirms the order and Bischoff's identification.
Each sign has a note that is still unread. A phrase like `qn us qd es e imd` recurs in most of them, so it is the best crib target.

    [.]ETA mmr. h xi. s art. qil ic d d ux er mx cd. qn us. qf. e ... iut /
    [..] h xii. s ta rao. r ddb e pt. dq. ule. e. qn. us. qdc. es. erm d. crux /
    mm h x[iii] sg. qi unco ic e. sl. qn. us. qd. es. e id. bro. qfuut. mi h xiiii /
    scc. qn us qd es e imd. lat. f. lis. umd. e /
    [.]TA mi h xv. s lo. nns qunt. urs e. qn us. qd es. e imd. pet /
    ma h xiiii. s urg. qn us. qd es. e im. dumb eun. ux dc. ut e. ms h xiii /
    ... qf. ipr dun. q.. pr .. qd. trs. md h xii. s scrp. npt. fce /
    ux dc ul e. qn us qd s. e id. sp a. mn h xi s sgt. qn us qd es. e md /
    ... qf. e.. md h x. s k.. qiunc ic es sl. qn us. qd. es. ed. gn /
    ...num. mi h ix. s aq. eg. ipric. unt ue. emd. ussa eurla qn us. /
    mf h x. [s] ps. qn us. qd ic es. emd. pd. epl ne

**Dream lunar (117r, middle).** A run of moons with single words, then entries that repeat `qqu` or `qqud`, which I take as
*quicquid uideris*. Example lines, working from strips:

    [..]nus. l p. iu. is. fl. l t. anmi. l q. fr. l q. ifms. l s. adcs. l s. prd. l o. ignt /
    ... l p qq u. ig. cur. nh. db s. nb. nm. l s e t nb ef. ho. nian /
    ... nb. nm. l q. & q efh. snh. nc. spm. er md. e. ac. h. l s. qqu /

**Charter (117r, foot).** Badly rubbed: `In nomine sce ... tris uo par in ho sce ...`.

**Formula A (117v).**

    ALMFC ae sms clstds iscre rlgn [cancelled] ... uuilts erds acnu plrr... /
    Ad irdgn pr x dmnc grg ole p l t x uls ansmu fmlrum x trnl frltsa ... /
    gle ds slt smh fns lcns mnrt epcte nrrfces eem ucpb ubgrm actiqu ... ppa /
    ustne imma plerma qmh ua dtnat lags ude prr uie ub rtbr ... qrpuers /
    iustar ipsetr qd dem spemi ua qcra m ipdas ers dia gera lecnum nis /
    qmds ns q fer ns qser bm ignis qntm ulo delre sfo derts mgstrn idlene /
    ensar xtnn dinga it ula lerm qustrrm spa it fttmn spls etna /
    idlens unclm neraf ɔett dpct qd mdst qppgm itn dreo uips mcsre /
    ib ts qd ka mh uphe srulm usm an rmane dua mh smpet blm ssptm /
    uta gda intsce n dd gns ild pepe gre bngnt ue spo ui oatm ... /
    mi mmrs ee dgnmi ccdt mh d du uid smp du ontm ... hbr itm /
    itreo u slo tri tn quq id lto efcmi ano ipu onm grg qubsc x glto /
    ahrnt u erm prcb eigam mam ule cmdo ... dlgr t t ifa dutra /
    qm em ifrnscs eo afco q ulo slte prso

**Formula B (117v).** It ends just before the plain title `INCIPIU(nt) GLOSE POMPEGII FESTI`.

    Brtn upe errcnb gmm isrtm he pgllpm refrtm flrntr urbm uorm iders /
    nn ... rgtr apcb dcrtn urntm ate mis ottb splnde iacnto afrnte rdolntm /
    cuis mlfs fltbs armtm flgrns amm uq psltmmte dgni etes qm eg ia du te /
    srcps armsto mne clts emsm iam ioni gdo mdft ult rs drtn ... /
    qo pltm ercts plm plmls mx pas clerms x rtli gris inmrs eo qd fe ... /
    pipum qmh mga ɔtlt qs mstis inmrbla dna qmh imolm eqnt ic glri ... /
    ptfcta e p cncts csmi utris otbls ft he orts iu grtm mh ipndre nrnnsts p em /
    ero apt m

Letter substitution does not apply, because letters are missing and not changed. The two web searches for a parallel month
text and dream lunar found no text with this wording. The way forward is to match the consonant skeletons against edited dream lunars
(Svenberg 1936 and later) and formula collections. The dream lunar is the likeliest start, as such texts exist in many copies and
one match would show how this scribe drops letters.

## 5. Vatican, Pal. lat. 216, f. 70v

Two lines in red inside the text, between two chapters of a life of St Lambert:

    + F G P F N h a[cut by the binding]
    R(or K) M D N(with a bar) N P M F N : c u o a(or x)[cut by the binding]

- Next consonant for vowel gives `FGP` = *ego* and `NPMFN` = *nomen* exactly.
- Bischoff no. 11e has "vielleicht als † Ego enim in (?) dei nomen". That needs `h` to stand for *i* and `KM` for *in*.
- **Alternative, my proposal:** *Ego N. in dei nomen* is how a person signs, so `FNha..` could begin a name (*Enha...*). The
  letters after the colon could then be a title or a verb. Neither can be settled while the line ends are hidden.

A view into the gutter, or the description in CLA I 86, is needed.

## 6. The number signs in Deusdedit: Vat. lat. 3833, ff. 88v-90r

Vat. lat. 3833 is the only complete medieval copy, dated to the beginning of the 12th century by its editor, Wolf von
Glanvell (1905). **So the copy is outside the 7th to 11th century range.** The signs stand for sums of rent in Book III
cc. 214 ff., leases from the registers of Gregory II (715-731) and, from f. 89v, Zacharias. The last two are at the top of f. 90r,
where the text says `Hec Zacharias`. The editor printed dots for the signs and wrote that he could not interpret them. He
reports that Stevenson took them for Roman cursive numerals and that fractions are certainly among them.

Transcription. `ð` is a crossed d, `ſ` a long s, `Q` a q- or a-like sign, `UR` a joined u and R. All are shapes, not values.

- **88v:** ç ſQ siliquas; ð u sol; ð i sol; ð ſQ sol; ð iii 2(?) sol; ðQ siliquas; ð rQ siliquas; ð r(ſ?) siliquas; ð iii ſ auri [gap]
  sol; ð i sol; ð ii sol; ð ii ſ x sol; ii sol; ð [none] sol; c. 226 blank.
- **89r:** ð iii sol; ð i sol; c. 230 none; ð UR siliquas; ð /iQ sol; ð ii sol; ð i sol; ð 2Q siliquas; ð ii sol; ð iii 2Q sol;
  ð ii ſQ sol (twice); ð quinque sol; sol. cviiii; ð iii 2Q sol; q(?) UR sol; c. 242 none; ð UR sol; ð i sol; ð iii sol; ð i sol; ð x (continues).
- **89v:** ð x siliq; ð ii sol; ð ſ sol; ð [none] sol; ð u sol et aureum i; ð x iii ſ 2(?) sol; ð i sol; ð ii(y?) sol; ð rQ sol; ð ſQ sol;
  viii sil; ii aur; xi ð i sol; ð ii sol; ð iiii sol; ð ſ sil; ð [none] sol; ð UR sil; ð [none] sol; ð UR siliquas; ð UR sil; total ð iii UR sol.
- **90r:** ð ii auri sol (twice).

**Proposals, not readings.** `ð` is probably not a figure but a word such as *numero*: it stands before *quinque* written in full and
before ordinary i, ii, iii, u and x. `ſ` may be *semis*. `Q`, `2Q`, `rQ` and `UR` are the real unknowns. The entry with
several items and a total at the foot of f. 89v is the one place where a value could be checked by adding; the second pass above did it, and it does not fix
a value.

## 7. Wolfenbüttel, Weiss. 14, f. 40v

Two names on one line, in a book from Weissenburg. Bischoff read the black one as *adallandus*, the first scribe (ff. 1-40), and gave ". . dinfridus (?)" for the red one, which has eleven signs:

    1 h-like   2 –   3 б   4 ı   5 ꝛ   6 /   7 p   8 ı   9 б   10 –   11 q
    ?          u     d     i     n     f     r     i     d     u      s

Bischoff's values repeat consistently (3 = 9 = d, 4 = 8 = i). Sign 2 looks the same as sign 10, so I read it as u, which gives
`?udinfridus`. The first letter occurs once and stays open. Names such as *Hudinfridus* or *Ludinfridus* would be guesses. No
name list was checked.

## 8. Munich, Clm 14763, ff. 211v-212r: no row

    Alramech ctra xiii eiusde. L: brf ·:· t sub: fctb mpn. str. | t f prmb. S B L T : T X D . S L . T : T ·:· D .
    S c . s ⁝ s S T : | L I F .

Vowels are written as dots or as the next consonant. Bischoff read it: *libre ut subiecta monstrat forma, s. altitud. s. latitud. ... stelle*,
with only "arcaser (?)" doubtful. **My proposal for that word is *casus*** (c, one dot = a, s, dots = u, s), so *casus stelle*. The number of
dots is uncertain at this size. The system is known and the text is read, so it is not a lead.

## What is left

1. Bischoff 1981 for all eight, then CLA I 86 (Pal. lat. 216), Butzmann (Weiss. 14) and De Meyier (VLQ 63).
2. Reg. lat. 314: a careful transcription from the UV images, Wilmart's description, and a match against edited dream lunars and
   formulas. Ff. 116r-v and 118r-v also have special images on DigiVatLib, not viewed.
3. Vat. lat. 3833: compare with Fabre and Duchesne on the leases, and with the copies in Albinus and Cencius.
4. Seen in passing, not followed up: Cologne Cod. 43 f. 70r has a runic scratching according to the Handschriftencensus Rheinland.
