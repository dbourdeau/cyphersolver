# eck1532mar: Leonhard von Eck to Philip of Hesse, Regensburg, February-March 1532, in his second key (catalogue 563)

Status: read in part, open avenues (676 of 711 cipher words read, 95.1 %: letter of 28 February 1532, 405 of 433, 93.5 %; letter of 19 March 1532, 271 of 278, 97.5 %). Key recovered based on adjacent plaintext: Eck's letter of 10 March 1532 in the same key and its contemporary clear copy in the same file. Names from the nomenclator of key 1 (targets/eck1532). Strict count of the read bar: every word with a mark is a hole.

## What it is

Hessisches Staatsarchiv Marburg (HStAM), Best. 3 (Politisches Archiv Landgraf Philipps) Nr. 1450, online at
digitalisate-he.arcinsys.de/hstam/3/1450/ (two-page microfilm openings). Three letters of Dr. Leonhard von Eck,
chancellor of the dukes of Bavaria (Wilhelm IV and Ludwig X), to Landgrave Philip of Hesse, written at Regensburg in the
weeks when the Emperor Charles V arrived there for the Reichstag of 1532, all in one key, here called Eck's second key:

- **Key letter**, 10 March 1532: cipher f.14r-15v (images 0015 right, 0016 left and right, 0017 left); contemporary
  clear copy in another hand f.16r ff. (images 0017 right, 0018, 0019), beginning "Gnediger furst und her, angestern ist
  meinen herren ein schreiben von dem konigk franckreich in der ziffer zukommen". Used to rebuild the key
  (pair_14r.txt); not counted in the read share.
- **Letter A**, Wednesday after Reminiscere [28 February 1532]: f.21r (image 0021 right, 28 lines), f.21v (image 0022
  left, 31 lines), f.22r (image 0022 right, 4 lines). Dated in cipher "datum mitwochs nach Reminiscere" (f.22r L03-L04).
  Reminiscere 1532 fell on 25 February (Easter 31 March), so the Wednesday is 28 February; the letter says the Emperor
  came to Regensburg "an heut" (today, f.21v L11-L12). The pencil date on the leaf reads 1 or 7 March. The calendar sum
  is ours; the date of the Emperor's entry (28 February 1532) is general knowledge, not from the sources, and was not
  checked here.
- **Letter B**, Tuesday after Judica [19 March 1532]: f.20r (image 0020 right, 27 lines) and f.20v (image 0021 left: 12
  cipher lines, the clear dating "Dat. Regenspurg ..." with Eck's monogram, then a 4-line cipher postscript, L13-L16).
  The dating line was taken from the brief of this target and not re-read here.

Neither counted letter has a gloss or a clear copy (three small letters stand over one word of f.21r L06).

## Key 1, key 2, key 3: three different keys

The same file holds Eck letters in three keys (one key, one entry):

- **Key 1**: the key sheet dated 11 February 1532 (Nr. 1450 images 0006-0010), used for Eck's letter of 8 December
  1532: `../eck1532` (key.tsv), write-up eck1532.html.
- **Key 2**: this folder (key.tsv, rebuilt from the 10 March pair).
- **Key 3**: the sheet in Nr. 1452 (images 0055-0056, ff. 52-53): the key of Eck's letters of August-October 1533 in
  `../eck1533` (key.tsv, contributed by Jacob Houtrouw; Nr. 1450 f.113, f.123 and Nr. 1452 f.101). Its values below
  are taken from ../eck1533/key.tsv and a look at image 0055 here.
- **A further key of Eck's**: the sheet of 17 December 1530 (Best. 3 Nr. 1448 f. 35), used for his letters of 10 January and 11 April 1531: `../eck1531`.

| | key 1 (11 Feb 1532 sheet) | key 2 (this folder) | key 3 (Nr. 1452 sheet) |
|---|---|---|---|
| a | π, crossed q, 14, γ | 4, open box, ɔ, hooked v, fork on a loop | π, β, Γ, 8 |
| d | μ/ψ loop, n with a tail | 4 with a cross-stroke, large V | 7, ω |
| e | 3, ϑ, ϯ, R | μ, ϶, n, Δ, π, small hook | o with a dash, #, 3, V with a bar |
| f | σ (o with a dash), Ψ | R | double cross, n |
| n | o, φ | z, 2, =, forked Y | φ, q |
| r | +, B | θ, ρ, small A, hump, tick | v, hill |
| s | A-like, round s, crossed oval θ | + | μ, flat-topped n |
| t | 9, 8 | k | 3/2 with a stroke, two circles on a stem |
| u | m, N, ¥, crossed k | 9, y, knobbed 8, hook, long s, ringed d, E | E, y, 9, flag |
| und | 2+o / 240 | 2ϯo (2 with a cross-stroke and o) | 2ϯo on the sheet (image 0055); "m sign with a ring" in ../eck1533 |
| Sachsen | 31 | 31 | 14 |
| Ferdinand | 13 | 13 | not on ../eck1533 |
| Wirtenberg | Θ | Θ | ring with a bar |
| Kayser | Λ-like with a bar | barred λ | not on ../eck1533 |
| Bayern | π with a hat | Π | 32 |

Conclusion: **three different keys.** The letter alphabets share almost nothing: the plain 4 is a in key 2 and c in key
3; θ is s in key 1 and r in key 2; + is r in key 1 and s in key 2; R is e in key 1 and f in key 2. What is shared: the
und sign (2 with a cross-stroke and o) stands in all three; and keys 1 and 2 have the same name signs (31 Sachsen, 13
Ferdinand, Θ Wirtenberg, the barred Λ/λ Kayser, a Π-like Bayern), which key 3 does not (Sachsen 14, Bairn 32). Key 2
looks like a new letter alphabet put on key 1's nomenclator; that is a reading of the table, not a fact from a source.

## The system and the key

Homophonic substitution with word division (the cipher keeps the spaces between words), a few signs for double letters
(ch, ff, ll, rr, ss, sch), two word signs (und, ich), the name signs above, and a null group before the salutation of
the key letter. Early New High German, Bavarian spelling (p for b: pei, poten, pergen; the V-sign for b is also written
for w, as in the copy hand's own "burde", "basser").

key.tsv has 89 entries: 65 letter and double-letter signs, 3 word signs (und in two forms, ich), 7 name signs with values
(France, Kayser, Sachsen, Ferdinand, Wirtenberg, Bayern, and Mentz from the Nr. 294 sheet), the reversed E (NAME_V = wall, see "Two name signs" below), 1 name or matter sign without a value (NAME_KNOB), 9 signs seen once (Q1-Q3, Q5-Q10; Q2 and Q3 valued n and d from Brice Dudout's review, the rest with no value), the null and UNK (a sign not read). Its source column says, for each, whether the value comes from the 10 March pair
(cipher word against copy word, with counts on f.14r), from the key 1 nomenclator, or only from context in the counted
letters ("context", 15 signs, 3 of them found in the second look). Seen in the transcriptions: 74 distinct signs in
letter A, 55 in letter B, 59 in the key letter (docs/_check_profile.py --measure).

How the key was rebuilt: f.14r (26 cipher lines, 920 signs, 193 cipher words counting the null group) was transcribed sign by sign and set word by
word against the copy (pair_14r.txt). Every cipher word lines up with a copy word in the same order, nothing added or
dropped except one word the encipherer struck out (f.14r L17); about 85 % of words give the copy's word exactly, the rest
differ in spelling (genediger, ziffr, uf for uff, unterlassen, stundan, sezen). The copy gives the King of France for
"++" (franckreich after "konigk", franzos after "der", three times) and "der Keyser" / "der K." for the barred λ (f.14r
L16, L20). f.14v-15v were not transcribed sign by sign, and the copy was read only as far as f.14r reaches (f.16r and
f.16v l.1-4), by one reader.

Not told apart by shape on these images, and so labelled by the word: the plain 4 (a) and the 4 with a cross-stroke (d);
the reversed c ɔ (a) and ϶ (e). The ɔ/϶ choice decides a or e in about 1 word in 10; the plain/crossed 4 choice in a
few. This is the main way the plaintext guided the transcription.

## How it was transcribed

Plaintext-guided, not blind. Four Claude sessions (Anthropic Claude Opus 5.5) worked from line strips cut from the
deskewed images (each line in three overlapping pieces, enlarged 2.4x), with the key, reading each cipher word and
letting the German word the signs spell confirm the reading; where the signs as seen did not give a word they were
kept and a doubt was written:

1. key letter f.14r with the clear copy beside it (pair_14r.txt);
2. letter A, f.21r; 3. letter A, f.21v and f.22r; 4. letter B, f.20r and f.20v (a first pass of f.20r L01-L22 by the
   session that opened the target was given as a hint and re-read sign by sign);
5. a fifth session took a second look at 33 doubtful words of f.21r on crops enlarged 3-4x, comparing each sign with
   the same signs on f.20r and f.21v, and changed 22 words' signs (scratchpad record; the changes are in the doubts
   below). It found two y-like signs under one label (the small slanted y = u; a large forked Y = n, now N4), a
   three-legged k (K2), and a tall round 3 for w (W3) that is not the compact p of "poten".

No reader was blind to the language, and none of the counted letters has a copy to check against. No person has
checked the signs; the read share rests on these readings.

## Reading and counts

decryption.txt is key.tsv applied to transcription.txt with nothing edited (decode.py). reading.md divides and
punctuates it and marks every departure: `[abc]` letters the key does not give, `[abc?]` signs that give no word,
`[..]` unread, `[ᛉ]` a name sign without a value. `python docs/_replay.py eck1532mar`: 702 words with a key
value, 678 exact (96.6 %), 19 marked, 0 unmarked, 2 unread, 9 open codes; units 3,293 of 3,306 exact; "reproduces
(every difference marked)". The replay counts a word as exact when the reading keeps the key's letters inside a `[?]`
mark; the strict count below does not.

Strict count (every word carrying a mark is a hole; names with a value are read): letter A 433 cipher words, 28 holes,
405 read (93.5 %); letter B 278 cipher words, 7 holes, 271 read (97.5 %); together 711, 35 holes, 676 read (95.1 %,
0.6 of a word above the bar; letter A alone stays below it).
Letter A is under 95 %, so the target is read in part. Before Brice Dudout's review (below) the count was 661 of 711
(93.0 %); his review's own figure, 402/433, 270/278, 672/711, is the same as this recount. The holes are listed under Remaining gaps.

What the letters say (translation.md):

- **Letter A (28 Feb 1532).** Eck has Philip's letter about the negotiation Wilhelm von Haber conducted with him, and
  the dukes approve. They will not have any mediation admitted in the matters of the election and Württemberg, because the
  two electors are partisan mediators; the Emperor and Ferdinand, once the election is conceded to them, would do nothing in
  the other matters, and the allied electors and princes, the kings of France and England and the other adherents would
  lose. France has written to the dukes that the King of England sent a trusted bishop to him and pressed the suit made to
  both kings; both kings wait only for the Emperor to leave Germany. The Emperor reached Regensburg today and will open
  the Reichstag in haste; the dukes cannot send councillors to the diets at Coburg and Frankfurt; all business should
  be put off to the Reichstag. The dukes will write the same to Saxony tomorrow. (The election is that of
  Ferdinand as King of the Romans, from the sense; not established.)
- **Letter B (19 March 1532).** The dukes have weighed Philip's letter, as their answer to Saxony shows; the agreed diet
  can no longer be refused and must be attended by Saxony and Hesse; the dukes cannot come in person and will send
  councillors, Weissenfelder or Eck. The dukes sent Eck to Regensburg on letters of the Emperor, who has undertaken to settle the long-standing
  neighbourly disputes between Ferdinand and Bavaria. He sends a letter from France to the dukes, asks what can be expected
  from Saxony about the young [prince] of Württemberg, and in a postscript asks Philip to use the enclosed new cipher,
  "dan die izig verkert werden sol" (for the present one is to be changed).

## Key sheet Nr. 294 and blind copies (Brice Dudout's review, 25 Dec 2026)

From the review comment on PR #3872 (prepared with Claude agents for Brice Dudout; not rechecked here except where a
doubt below says "image"):

- **Key sheet.** HStAM Best. 3 Nr. 294, image 2: a loose sheet in the file of the 1532 Schweinfurt instruction,
  catalogued "Chiffernschlüssel". It gives most letter signs of key.tsv with the same values, doubles (ff, ss, rr, ch,
  ll), a row of nulls (among them `::`) and one name, Mentz (a loop at the foot, a stem and three bars). Of the 15
  context-only signs it confirms A5, C1 and U3 (key.tsv cites it); it does not show ICH, K2, N3, N4, P3, R3, R4, R5, U4,
  UND2 or W3; it has one l sign (L2 may be L1); it lacks the plain 4 (a), 7 (w) and sch, which rest on the 10 March pair.
  The sheet's e cell is damaged; the review filled it with ɔ = e.
- **Blind copies.** The review's agents had copied both letters blind (no plaintext) on 19-20 Dec 2026, before this PR.
  Aligned with transcription.txt line by line (protocol hashed before the comparison): signs agreeing 0.867 and 0.845
  (letter A, two copies), 0.898, 0.736, 0.694 (letter B, three copies), against at most 0.257 for 200 shuffled tables;
  letters, the blind copy decoded with the sheet against key.tsv on this transcription, 0.838, 0.794, 0.836, 0.675,
  0.618, against at most 0.247. The plaintext-guided transcription is largely borne out by copies made without the
  plaintext. All readers are Claude models.
- **Marked words.** Thirteen words were seen by the review and by a new blind reader given the shapes but no values or
  text; they are taken into transcription.txt and reading.md (doubts below, "in the review"), giving the strict count
  above. Of the words that were not marked, two change (dis → das, wegk → wege) and one goes the other way: "so"
  (f.21r L06) is a sign with no value (Q10).

## Two name signs (27 Dec 2026, Brice Dudout with Claude)

- **Reversed E = "wall" (Wahl, the election).** It stands alone on f.15r, a page of the key letter not transcribed
  before. At L11-L12 the cipher gives "ire gnaden gedenken wol das es allein der [sign] halber ist, aber des [Kayser]
  meinung und begeren zu vernemen", and the clear copy (f.17r) has the same sentence with "der wall halber ist",
  "wall" interlined over a struck word. At L14-L15 it stands again ("was mir der [sign] halben begegnet"), where the
  copy writes only "derhalben ... begegnen": there the copy gives no separate word, so the value rests on one place.
  Controls in the same sentences: the barred lambda answers "keiser" and 31 answers "Saxen". pair_15r.txt.
- **The "I-shaped sign" is the two-crosses sign, "franckreich".** Enlarged, both instances (f.21v L01, f.20v L02) are
  one bar crossed by two uprights, the sign of f.14r L02, whose value the key already had from the copy. The letter I3
  has two bars. This is a transcription correction, not a new value.
- The criterion was written and hashed before the f.14r-15v images were opened for this search; it asks for the same
  shape, an alignment fixed by key-read words on both sides, no disagreement between places, and known name signs as
  controls. One model reader, not blind (the earlier guess "election" was on the page); no person has checked it.

## Transcription doubts

- ɔ / ϶ (A3 or E2) and 4 / crossed 4 (A1 or D1) (all pages) - read: by the word; checked: image, decode, transcription; the shapes are not separable on the binarised images (f.14r alignment and f.21v reader agree); about one word in ten depends on it.
- Q1 (f.21r L02 w1) - read: unread sign before "halb"; checked: image, decode, transcription; a large filled flag with a bar, perhaps a struck sign; the second look read the last sign as B1, giving "[..]halb" ("der handlung halb").
- W3 (f.21r L02 w3 "Wilhalm", L10 w6 "wurden") - read: W3 = w; checked: image, decode, transcription; first read as P2 (p); the second look compared it with the p of "poten" (f.20r L02): a taller round two-bowled 3 with a long tail, not the compact flat-topped p.
- P1 (f.21r L03 w5) - read: "enpfangen"; checked: image, decode, transcription; first read as N2 + A1; one P1 sign on the second look.
- G1 (f.21r L03 w7 "solg") - read: G1; checked: image, decode, transcription; no CH sign written; the reading marks sol[ch].
- U3 (f.21r L04 w5 "durub", L08 w6 "vosen") - read: U3; checked: image, decode, transcription; first read G1; neither word is German as keyed (sense: darob; grossen?); marked.
- Q2 Q3 (f.21r L05 "fre[u]ndlich") - read: n, d; checked: image (in the review, not here), decode, transcription (the review's blind copies); first left without value; Brice Dudout's review of PR #3872 (25 Dec 2026, Claude agents; no person checked the signs): n and d are written, the u is not; marked fre[u]ndlich.
- E1 (f.21r L05 "vertreulich") - read: E1 (μ); checked: image (in the review, not here), decode, transcription (the review's blind copies); first read as a small upsilon (Q4) with no value; the review reads it as μ.
- K1 H1 O3 N4 E3 N2 (f.21r L06 w1 "khonen") - read: khonen; checked: image (in the review, not here), decode, transcription (the review's blind copies); first read K1 G1 O3 E1 E5 N1 ("kgoeen"); the review: π, o with a stroke, φ, forked Y, ⊓, 2. The three small letters written over the word are not explained.
- A1 (f.21r L06 w7 "das") - read: A1 (plain 4); checked: image (in the review, not here), decode, transcription (the review's blind copies); first read I2 ("dis").
- Q10 (f.21r L06 w8) - read: no value; checked: image (in the review, not here), decode, transcription (the review's blind copies); first read S1 O3 ("so"); the review: a two-barred cross with a small o attached, not + φ. Perhaps the other partisan elector (the review's guess); marked [..].
- MENTZ (f.21r L06 w10, alone) - read: Mentz; checked: image (in the review, not here), decode, transcription (the review's blind copies); first read as the ll sign ("[a]ll"); the review: a loop at the foot, a stem and three bars, against two bars in "wolgefallen" just above, the name sign Mentz of the key sheet Nr. 294 (below). The three-barred LL of f.21r L26 ("alle", inside a word) is not affected.
- NAME_V (f.21r L07 w4, L22 w5) - read: wall (Wahl); checked: image, decode, transcription; a reversed E with a tail (second look; first read as V1); value from the 10 March pair, see "Two name signs" below.
- N4 (f.21r L10 w3, L13 w6, L17 w6, L20 w1, L28 w3) - read: n (dan, dan, khonen, trenen, danoch); checked: image, decode, transcription; first read as U2 or Q5; the second look separated the large forked Y from the small slanted y.
- K2 (f.21r L13 w7 "kheiner", L17 w6, L28 w5) - read: one sign k; checked: image, decode, transcription; first read as K1 + E5 ("keheiner").
- E2 (f.21r L14 w5 "versehen") - read: E2; checked: image, decode, transcription; first read U1.
- E3 (f.21r L15 w7 "wege") - read: E3 (⊓); checked: image (in the review, not here), decode, transcription (the review's blind copies); first read K1 ("wegk").
- NAME_KNOB (f.21r L15 w6) - read: no value; checked: image, decode, transcription; first read as the barred λ (Kayser); the second look: a tall wavy stem with two knobs, not the λ of L21 and f.21v L08, L11.
- U1 (f.21r L16 w1 "durch") - read: U1; checked: image, decode, transcription; first read W1.
- LL (f.21r L18 w5 "allers") - read: LL; checked: image, decode, transcription; first read G1 ("argers"); no clear word either way; marked.
- O4 (f.21r L19 w1 "verbonten", L24 w7 "verwonten") - read: O4 = o; checked: image, decode, transcription; both readers; the reading marks [u] and [a].
- S1 (f.21r L19 w4, L25 w3 "fursen") - read: S1, no t; checked: image, decode, transcription; the second look: the long + is the ordinary s (it stands before a separate t in "churfursten", "ist"), not an st sign; marked furs[t]en.
- E1 (f.21r L19 w6 "ainander") - read: E1; checked: image, decode, transcription; first read B1.
- UNK (f.21r L20 w3) - read: unread; checked: image, decode, transcription; a solid blot, perhaps a struck sign.
- I2 N2 E2 N2 (f.21r L22 w3 "inen"), D1 (L22 w7 "wirdet") - read: as given; checked: image, decode, transcription; first read I3 M1 E2 N2 and G1.
- B1 E2 (f.21r L27 w8 "bewegt") - read: bewegt (B1 for w); checked: image (in the review, not here), decode, transcription (the review's blind copies); first read R5 R2 ("berrgt"); the review: ∀ μ ∀ ɔ g t.
- F1 (f.21r L28 w5 "zubede[n]cken") - read: F1; checked: image, decode, transcription; both readers see the R where n is wanted.
- FRANCE (f.21v L01, f.20v L02, first tabled as an I-shaped sign NAME_I) - read: franckreich; checked: image, decode, transcription; enlarged, each is one bar crossed by two uprights, the two-crosses sign of f.14r L02, not an I and not the letter I3 (two bars); see "Two name signs" below.
- S1 (f.21v L02 w5, alone) - read: "[s?]"; checked: image, decode; a lone + after "geschriben".
- UNK (f.21v L11, L26, L29) - read: unread; checked: image, decode; binding or blots; gelim[p]fens is marked.
- A3 (f.21v L04 "vertraut") and E6 (f.21v L04 "ime") - read: vertraut, ime; checked: image (here and in the review), decode, transcription (the review's blind copies); first read O3 and an unread sign; the review reads vertraut and ime; on the scan the sign is a ɔ with a stroke (the a of the key sheet) and the last a y-like hook.
- R1 (f.21v L10 "erkleren") - read: R1; checked: image (in the review, not here), decode, transcription (the review's blind copies); first read B1 ("erkleben"); the review reads erkleren; on the scan the sign is a small closed loop, not clearly a V.
- NULL, C1, E1 (f.22r L04 "Reminiscere") - read: Reminiscere, complete; checked: image (here and in the review), decode, transcription (the review's blind copies); first read with an unread sign after Re, G1 for c and an unread last sign; the review reads the 6-shaped c and the whole word; the small mark after Re is taken as no letter.
- I3 M1 E2 (f.21v L16 "ime") - read: as seen; checked: image, decode; the sense wants ire; marked i[r]e.
- F1 (f.21v L26 "lufts") - read: F1 (R); checked: image (in the review, not here), decode, transcription (the review's blind copies); first read H1 ("luhts").
- D1 + dot (f.20r L06 w1 "d.") - read: as seen; checked: image, decode; an abbreviation or a slip; marked.
- A1 (f.20r L18 "unterfangen") - read: A1 (plain 4); checked: image (in the review, not here), decode, transcription (the review's blind copies); first read I2 ("unterfingen").
- I3 I3, I2 D1 R1 (f.20r L22 "dreii idr") - read: as seen; checked: image, decode; two # signs where "drein" is wanted, and a word that makes no sense; marked.
- NULL (f.20r L23 "pis") - read: pis; checked: image (in the review, not here), decode, transcription (the review's blind copies); first read with an O3 after it ("piso"); the review: a small squashed sign is possible there, no letter.
- BAYERN (f.20r L19, the Π sign) - read: Bayern (key 1's π with a hat); checked: image, decode; a large Π; the same shape opens the postscript as "Eure" (f.20v L13, read E5); "zwischen Ferdinand und Bayern" fits the sense; the shape match with key 1 is weaker than for the figures.
- SCH I2 (f.20v L02 "zugeschikt") - read: zugeschikt; checked: image (here and in the review), decode, transcription (the review's blind copies); first read with an E2 between SCH and I2; on the scan there is none.
- G1 I3 E3 SS E1 N1 (f.20v L06 "giessen") - read: as seen; checked: image, decode; sense open (geniessen would need an n); marked.

## Remaining gaps

- letter A, 28 marked words (f.21r: [..]halb, ge[p]flegen, sol[ch], [e].f.g., [durub?], fre[u]ndlich, [..] (Q10), [vosen?], [c]churfursten, [ᛉ], [allers?], verb[u]nten, furs[t]en twice, [..], verw[a]nten, zubede[n]cken; f.21v: [s?], Kayser[s], abz[u]g, [..], [R]egenspu[r]g, i[r]e, alsd[an], [se?], [..], zubedien[..], gelim[p]fens) - blocker: workable; a blind or human check of the signs, and the forms the clerk wrote for lost letters.
- letter B, 7 marked words (f.20r: [d.?], vers[t]anden, drei[n], [idr?], halte[n], iungs[t]; f.20v: [giessen?]) - blocker: workable; same.
- name or matter signs without a value: NAME_KNOB (once), Q10 (once, f.21r L06, beside Mentz) - blocker: workable; not on key 1's list; a fuller transcription of the 10 March letter (f.14v-15v) or of other letters in this key may show them with the copy.
- the rest of the key letter, f.14v-15v, and its copy f.16v-17 - blocker: workable; not transcribed sign by sign; it would test the key on more copy and may give the open signs.

## Escalation

- [x] siblings: the leaves around the letters in Nr. 1450 (images 0015-0026) were opened; the 10 March letter in the same key has a clear copy and is the key source; Eck's letters in keys 1 and 3 are in ../eck1532 and ../eck1533.
- [x] clear-pages: no clear copy or gloss of letters A and B on their leaves; images 0023-0026 were opened by the session that found the letters and hold none (its notes); the 10 March copy is used.
- [x] known-keys: key 1 (sheet of 11 Feb 1532) and key 3 (Nr. 1452 sheet, ../eck1533) compared: different letter alphabets; key 1's name signs fit key 2 and are used (Sachsen, Ferdinand, Wirtenberg, Kayser, Bayern). A period sheet of key 2 itself, HStAM Best. 3 Nr. 294 image 2, was found in Brice Dudout's review of PR #3872 (25 Dec 2026, Claude agents; no person checked the signs) (see Key sheet Nr. 294 below).
- [x] print: J. Wille, Philipp der Großmüthige von Hessen und die Restitution Ulrichs von Wirtemberg (1882), full OCR searched: cites the 10 March letter "(dechiffrirt)", not these two; Küch's inventory: a calendar entry, no decipherment; DECODE: no record; Tomokiyo: nothing. Deutsche Reichstagsakten, Jüngere Reihe 10 (Regensburg 1532) was not checked (not online) (PRIOR_ART.md).
- [x] key-rebuild: the key was rebuilt from the 10 March pair (f.14r) and extended in context (15 signs); a second look at f.21r added N4, K2 and W3 and changed 22 words.
- [x] retry: the 33 doubtful words of f.21r were looked at again on enlargements (second look); letter B's doubts were not looked at a second time.

## Open avenues

- Transcribe f.14v-15v and align them with the copy f.16v-17: it would put the 12 context-only signs the Nr. 294 sheet does not show (ICH, K2, L2, N3, N4, P3, R3, R4, R5, U4, UND2, W3) on copy evidence and may show NAME_KNOB and Q10.
- Open the Nr. 294 key sheet here and copy it into this folder (Brice Dudout offered a TSV); it may give the name signs NAME_KNOB and Q10.
- The blind copies of Brice Dudout's review (below) are model copies; a person's look at the doubtful signs on crops is still to do (the eck1532 rounds are the model).
- f.20r L22 "aller bericht endhalten": taken as abstaining from any settlement (Bericht = Vergleich, FWB "bericht" sense 3, southern German legal usage), as Brice Dudout suggested; "report" is the other reading. The Emperor's offer to settle the Ferdinand-Bavaria disputes just before fits the settlement sense.
- Deutsche Reichstagsakten, Jüngere Reihe 10 (Aulinger 1992), for the letters or their content.
- The word glossed with three small letters (f.21r L06 w1) and the [ᛉ] sign.

## Image terms

HLA Verwaltungskostenordnung (landesarchiv.hessen.de/nutzen-forschen/kosten-gebuehren/verwaltungskosten-hla), Nr. 445:
"Nutzung und Weiterverwendung von im Internet veröffentlichten Reproduktionen zu nicht-kommerziellen Zwecken:
gebührenfrei". Crops on the page are credited "Hessisches Staatsarchiv Marburg, Best. 3 Nr. 1450 f. 20r (image 0020),
via Arcinsys Hessen", as on eck1532.html. Images were fetched from digitalisate-he.arcinsys.de at one request every
3 seconds; page images are not committed.

## Credits

Brice Dudout's review of PR #3872 (with Claude agents) found the Nr. 294 key sheet, made the blind copies and
corrected thirteen words; credit for the reading, the 10 March pair and the key table stays with this folder. Anthropic Claude Opus 5.5 sessions made the transcriptions, the alignment with the
copy, the key table, the second look, the reading, the translation and this folder, at the direction of the project
(Daniel Bourdeau). Prior work: catalogue entry 563 (Archivportal-D sweep), the key 1 folder ../eck1532 (William L. L.
Williams V and others, whose key 1 nomenclator gives the names), J. Wille (1882).
