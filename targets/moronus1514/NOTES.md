# Milanese instruction in cipher on Modena and Reggio, 22 March [1514?] (catalogue 496, "H. Moronus")

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Filed 8 Dec 2026 from issue #1497 by Andreas Jäger (JaegerAndi), with Claude Opus 5.5; maintainer review the same day
(round 23). Data: `contributor_jaeger/` (his Zenodo archive, doi:10.5281/zenodo.24960593, CC BY 4.0, unchanged; no
images). Our files: `reading_it.md`, `replay.py`, `validation.tsv`, `profile.json`, this file.

Outcome: **key recovered based on adjacent plaintext**, class **read in part** (116 of 127 cipher words, 91.3%; 11 holes, every one blocked by the physical loss or a single-use sign).

## The documents

- HHStA Wien, Reichskanzlei, Maximiliana 42-1-9-3, fol. 452r (AIS ID 4697527): the cipher, one page of 15 lines; verso
  show-through and the docket "22. Martij" only. "H Moronus" at the foot is a later pencil note, not a signature
  (McBratney, PR #1178; the contributor agrees).
- 42-1-9-2, fol. 451 (AIS ID 4697526): a clear-text slip of 12 lines in Italian, right edge torn, photographed lying
  on fol. 452. Same hand as the cipher's cover words (McBratney's agent and the contributor, from the images).

The catalogue entry was wrong in four points: one page of cipher, not two; Italian, not Latin (only the cover words are
Latin); "H. Moronus" is not a signature; and the letter is not to Maximilian I but, in the voice of a ruler ("noi et il
stato", "in nome nostre"), to an envoy who can speak to the Pope.

## The key and the reading

Contributor's key (`contributor_jaeger/key.tsv`): 73 letter signs for 19 letters (e 7; a, i, l 6; c, h, n, o, r,
s, t, u 4; m, p 3; b, d, f, g, q 2; 316 tokens), 6 group signs (44_ ss, K= con, fra in, zi ad, ambro si, oros si),
27 Latin cover words (51 tokens: Iubeo = N. S., fiet = S. S.ta, aget = Ces. M.ta, pastor = S. M.ta, multum = Duca de
Ferrara, silua = Modena, formosus = Regio, fallax = Parma, Iuxta = Piasenza, and particles such as hier/fel/Laz = et,
Antˢ/agaz/Gayfas = per), 5 nulls (potest, yot, fallor, nequaqz, abonde). Unvalued: Cesar (l. 11, once) and mag
(l. 11, struck through by the writer).

Every value comes from the alignment with the slip, except where both are lost; tokens.tsv gives the source of each
of the 398 tokens (369 slip, 25 key, 4 context).

The reading (`reading_it.md`, ours, from the contributor's `reading-it.txt` with the marks changed): the cipher
follows the slip word for word where both survive. Wording differs in four places (slip Francarse / cipher franchirse,
epse / esse, pratica / praticha, e / et written with the cover word hier). The contributor reads the slip's "mi pare"
(McBratney) as "ni pare", from the minim count against "termini" (slip l. 9); the cipher has n-i twice with two
different n signs. The cipher restores ten words or word ends lost at the slip's torn edge (c[on], alchun[e],
[nostre], quan[to], [de S. S.ta], habi[a], [a sua], [..li], [Regio], aduisat[ene]); the slip restores seven words lost
in the cipher (ci[tta], sarem[o], of[fe]riati, term[ini], [de], [et], subi[to]).

## Review, 8 Dec 2026

- **Method.** The slip is plaintext beside the cipher, filed and photographed with it. Is it a decipherment of the
  time? Probably not: it spells four words differently from the cipher (a decipherer copying from the cipher would
  write franchirse, esse, praticha), and it is in the hand of the cipher's cover words. It reads as the draft that was
  enciphered. Either way there is no key of the time: the key was rebuilt here from the alignment. That is **key
  recovered based on adjacent plaintext** (README Conventions; McBratney's note proposed the same), not read with a
  known key and not ciphertext-only. It is not "read from existing decipherment" either: the slip is torn and the key
  restores ten words it lost.
- **Replay.** `replay.py` (docs/_replay.py): 386 of 387 valued signs give the reading's letters; 7 words are marked as
  supplied from the slip; no unmarked difference. The one unread unit is the lost formo- of formosus.
- **Count.** 127 cipher words (reading words, with N. S., S. S.ta, Ces. M.ta and S. M.ta counted as one word each, Duca
  de Ferrara as three). Holes: [n]ostre (sign zp° occurs once, slip lost there: valued from the word), [?denari]
  (cover word Cesar, slip lost), [?quel]li (lost on both), [?Regio] (only -sus of formosus left, slip lost). The seven
  words the slip supplies where the cipher is lost (Ci<tta>, sarem<o>, of<fe>riati, term<ini>, <de>, <et>, subi<to>)
  also count as holes (coordinator's decision, 8 Dec 2026: supplied tokens are holes). 116 of 127 = 91.3%:
  **read in part**, every gap blocked from outside (counted as read they would give 123 of 127 = 96.9%). The contributor's own figure (118
  complete in the cipher, 7 from the slip, 2 conjectural) differs only in that he did not count nostre and Regio as holes.
- **Blind runs.** Not a held-out test in the README sense. Two runs of the same model got the cipher image and slip
  lines 1-6 and decrypted the rest; each got 27 of the 50 words of slip lines 7-12 exact (54%). Run 2 was frozen by a
  hash manifest (prompt and images, 7 Dec 2026 21:52 UTC, `contributor_jaeger/FREEZE.sha256.txt`) that was not posted
  to #1023, stamped or committed before the run, so the order rests on the contributor's record; run 1 has no isolation
  record. The key was not fixed before the test: each run built its own key from lines 1-6. The "34 of 35" figure is a
  subset chosen after scoring (words spelled in legible letter signs). The reading does not depend on these runs: the
  slip gives the plaintext.
- **Not checked here.** The images (AIS refused by the review network, 8 Dec 2026), so the transcription and the
  ni/mi call rest on the contributor's model; the dating (22 March [1514]) and the attribution to Massimiliano Sforza's
  chancery and to Girolamo Morone as recipient are the contributor's inferences from the literature he cites (Arcangeli,
  DBI 77; Frizzi IV p. 270; Muratori, Antichità estensi II p. 316; Guicciardini XII.7; Müller 1865 no. 92), not read
  from the document. Statistical validation not run (corpus not cached; the key was read off plaintext, not fitted).

## Prior art

- McBratney, PR #1178 (2 Dec 2026, integrated 3 Dec 2026): identified fol. 451 as the clear text, five cover-word
  values, slip transcription (`research/vetting_2026-12-02_mcbratney_loose_ends/moronus496_fol451_clear_tx.txt`); no
  reading claimed (58.6% on lines 12-15). Daniel Bourdeau, 3 Dec 2026: close the entry as plaintext extant once the
  images confirm the slip.
- Brackx, issue #175 (28 Oct 2026): item 3 a different system, not attempted.
- Contributor: no edition in the Morone volumes of Miscellanea di storia italiana II (1863) and III (1865) (full-text
  search). Not on DECODE. Preprint: Jäger 2026, doi:10.5281/zenodo.24960593; a HistoCrypt 2027 paper is in preparation.

## Transcription doubts

The contributor's 53 doubts (`contributor_jaeger/transcription_doubts.md`), each decided on the image (enlarged, by
his model) and the decode; the slip is the independent plain text. Not re-checked on the image here (AIS unreachable).

- -o- (l. 3 pos 15) - read: o; checked: image, decode; o blotted within the stroke, looks like a struck-through 8; stroke and word (conditione) support -o-
- zp° (l. 4 pos 19) - read: n; checked: image, decode; form clear, but attested only here and lost on the slip; n follows solely from the word nostre
- ce (l. 5 pos 1) - read: l; checked: image, decode; second letter with a small tongue, hence ce instead of cc (run 1); attested only here, value l from the slip
- x= (l. 6 pos 2) - read: a; checked: image, decode; only one distinct cross-stroke, two in l. 6 (apostolica), l. 10 and l. 12; same value a, treated as one sign
- Antˢ (l. 6 pos 26) - read: per; checked: image, decode; paper edge after Ant, superscript s lost; value per from the slip
- tus (l. 7 pos 1) - read: li; checked: image, decode; reading tus clear; whether a first part of the word stood at the lost end of l. 6 (like formo|sus l. 13/14) is open
- ▽ (l. 7 pos 10) - read: a; checked: image, decode; head rounder here than in l. 8, 12 and 14, almost a q with a top stroke; value a in all four places
- dp (l. 7 pos 29) - read: c; checked: image, decode; faded, p loop only partial; upstroke and foot match l. 5 and l. 14
- zp (l. 8 pos 17) - read: e; checked: image, decode; attached to aur; long hairline to the left like zp° (l. 4), but without dot and without tall shaft, so neither zp° nor Lp; attested only here, value e from the slip
- y= (l. 8 pos 26) - read: p; checked: image, decode; almost closed at the top and thus close to o= (l. 4, m); the bowl remains open, word sapendo requires p
- to (l. 8 pos 29) - read: d; checked: image, decode; faded, head of the t and top stroke of the o run together; co would be conceivable, sapendo requires d
- niger (l. 8 pos 31) - read: che; checked: image, decode; only nig before the paper edge; word known from l. 7 and l. 11
- pp_ (l. 9 pos 4) - read: i; checked: image, decode; attested only here; form clear, value i from the slip
- r° (l. 9 pos 21) - read: p; checked: image, decode; superscript sign open on the right like c, closed o in l. 7 and l. 14; value p in all three places, treated as one sign
- II (l. 9 pos 24) - read: s; checked: image, decode; attested only here, in the water stain, but form clear; value s from the slip
- oo (l. 9 pos 26) - read: r; checked: image, decode; second o preserved only as top stroke with remnant of the curve; saremo requires r
- par (l. 9 pos 27) - read: e; checked: image, decode; heavily faded and attested only here; letters p a r recognisable, value e from the slip
- 4o (l. 9 pos 28) - read: m; checked: image, decode; only the 4 with cross-stroke preserved, 4- (i) graphically possible; saremo requires m
- ó (l. 10 pos 21) - read: a; checked: image, decode; faded, o with upstroke recognisable; word pare from the slip
- oo (l. 10 pos 22) - read: r; checked: image, decode; faded, both o's and top stroke recognisable; word pare from the slip
- L4 (l. 10 pos 23) - read: e; checked: image, decode; faded, shaft interrupted; word pare from the slip
- bistan (l. 10 pos 24) - read: gli; checked: image, decode; heavily faded, abbreviation stroke above a visible; word as in l. 4 and l. 13
- L° (l. 10 pos 25) - read: o; checked: image, decode; faded, L and superscript sign recognisable; slip offeriati
- b (l. 10 pos 26) - read: f; checked: image, decode; at the tear and attested only here; no cross-stroke as in ƀ recognisable, value f only from the slip
- cb (l. 11 pos 7) - read: u; checked: image, decode; bowl blotted, middle shaft as in l. 3 and l. 5; qualche requires u
- ll- (l. 11 pos 13) - read: u; checked: image, decode; attested only here, distinguished from ll' (s) by the cross-stroke to the right; value u from the slip
- Cesar (l. 11 pos 17) - read: ?; checked: image, decode; reading Cesar clear; value open, see klartext.md (e)
- prin (l. 11 pos 19) - read: in; checked: image, decode; reading prin clear; attested only here, in is the only slip word before termini
- mag (l. 11 pos 20) - read: ?; checked: image, decode; under a heavy stroke, letters mag probable; the slip has no further word here
- § (l. 11 pos 21) - read: t; checked: image, decode; faded, left lead-in stroke heavier than in l. 14; termini requires t
- p- (l. 11 pos 22) - read: e; checked: image, decode; faded, p and cross-stroke recognisable; termini requires e
- Bᶜ (l. 11 pos 23) - read: r; checked: image, decode; faded and attested only here; superscript sign open like c, not o (run 1: B°); value r from the slip
- 4o (l. 11 pos 24) - read: m; checked: image, decode; 4 and remnant of an o at the edge; termini requires m
- ó (l. 12 pos 10) - read: a; checked: image, decode; at the paper tear, o and upstroke preserved separately; dare from the slip
- x= (l. 12 pos 13) - read: a; checked: image, decode; cut through by the tear, upper and lower parts displaced; ala from the slip
- bor (l. 12 pos 14) - read: l; checked: image, decode; cut through by the tear, b o r recognisable; same sign clear in l. 13
- tt (l. 12 pos 21) - read: c; checked: image, decode; faded, two shafts and bar clear; loco requires c
- qo (l. 12 pos 22) - read: o; checked: image, decode; at the foot of the shaft a stroke runs to the upper right, which simple q (l. 1, l. 8) does not have; loop otherwise lost; slip loco
- Gayfas (l. 13 pos 12) - read: per; checked: image, decode; initial letter closed at the bottom like G or 6, unlike the open C in Cesar (l. 11); Caiphas probably meant
- ó (l. 13 pos 14) - read: a; checked: image, decode; o open on the right, almost c with upstroke; hauere requires a
- L4 (l. 13 pos 16) - read: e; checked: image, decode; in the stain, shaft and cross-stroke recognisable; hauere requires e
- silua (l. 13 pos 19) - read: Modena; checked: image, decode; faded, final a only partial; word as in l. 2, slip Modena
- formosus (l. 14 pos 1) - read: Regio; checked: image, decode; only sus at the beginning of the line; restored after l. 2 and after Modena [et Regio] da S. M.ta
- dp (l. 14 pos 16) - read: c; checked: image, decode; loop faded, looks like df; praticha requires c
- q_ (l. 14 pos 17) - read: h; checked: image, decode; faded, understroke from the left clear as in l. 12; h not supported by the slip
- 3 (l. 14 pos 18) - read: a; checked: image, decode; in the stain and attested only here; value a from pratica
- p- (l. 14 pos 25) - read: e; checked: image, decode; only p before the edge, cross-stroke lost; stringetela requires e
- tur (l. 15 pos 21) - read: s; checked: image, decode; faded, tur recognisable; slip subito
- po (l. 15 pos 22) - read: u; checked: image, decode; faded, po recognisable; slip subito
- π+ (l. 15 pos 23) - read: b; checked: image, decode; π and + stand apart; because sf (i) follows, both together stand for b; whether one sign or b plus null is open
- sf (l. 15 pos 24) - read: i; checked: image, decode; in the stain; tall curve, cross-stroke and long foot to the left like sf in l. 3, 5, 7, 11, 13; subito requires i
- [?] (l. 15 pos 25) - read: ?; checked: image, decode, transcription; only shaft remnants in the dark stain; the decode needs t for subi-to and the slip has subito; kept as lost, the slip supplies it
- [?] (l. 15 pos 26) - read: ?; checked: image, decode, transcription; only a stroke at the tear, possibly part of the preceding sign; the decode needs o and the slip has subito; kept as lost, the slip supplies it

## Remaining gaps

- Ci<tta>, sarem<o>, of<fe>riati, term<ini>, <de>, <et>, subi<to> - blocker: illegible; the cipher signs are lost at
  the tear or in the stain, and the slip gives the words (counted as holes). An image check, not reachable from the
  review network on 8 Dec 2026, could confirm the extent of the losses but cannot restore the signs.
- Cesar (l. 11), read [?denari] - blocker: no-key-material; legible cover word that occurs once and the slip is torn away at the same place.
- [?quel]li (ll. 12-13) - blocker: illegible; lost at the torn edge of both the cipher and the slip.
- [?Regio] (l. 14) - blocker: illegible; only -sus of formosus survives and the slip is lost there.
- [n]ostre (l. 4) - blocker: too-short; the sign zp° occurs once and the slip is lost there.

## Escalation

- [x] siblings: 42-1-9-2 (fol. 451) is the clear text; 42-1-9-1, -4, -5 are other writers and systems (Fürst; de Burgo).
- [x] clear-pages: fol. 451 used throughout; the verso of fol. 452 has the docket only.
- [n/a] known-keys: no key of the period for this cipher is known; the slip gave the key.
- [x] print: Morone volumes of Miscellanea di storia italiana II-III searched by the contributor: no edition.
- [x] key-rebuild: every sign valued from the slip; the two unvalued cover words occur once with the slip lost.
- [x] retry: two blind runs and the replay; nothing left that a second occurrence or the slip could settle.
