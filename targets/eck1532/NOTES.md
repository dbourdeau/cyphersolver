# eck1532: Leonhard von Eck to Philip of Hesse, Augsburg, 8 December 1532 (catalogue 563)

Status: read, 278 of 290 words, 95.9 % (Daniel Bourdeau's decision, 28 Dec 2026; two counts, see Second copy: 275 of 290 words by the rule fixed beforehand, 94.8 %; 278, with a human reader's later look at three signs, which is also what the replay gives; 12 marked words, none unread). 48 cipher lines on f.140r-140v, 1,239 signs; homophonic key with nomenclator from the 1532 key sheet in the same file. Letters 1,230 of 1,239 units exact (99.3 %).

## What it is

Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv Landgraf Philipp) Nr. 1450, one of the four files of catalogue 563. The file is digitised (digitalisate-he.arcinsys.de/hstam/3/1450/); the catalogue's "Not digitised" no longer holds for this file.

- Cipher: f.140r (scan 0148, right page, 28 lines) and f.140v (scan 0149, left page, 20 lines of cipher, then the clear date "Ex augusta octava Decembris Anno xxxij" and a monogram).
- Contemporary clear copy (the Hessian chancery's decipherment), another hand: f.142r-142v (scans 0150 right, 0151 left), signed "Ec[k]" (clear_copy.txt).
- Key sheet, dated 1532 Febr 11: scans 0006, 0008, 0009, 0010 of the same file.
- A further key of Eck's, on the sheet of 17 December 1530 (Best. 3 Nr. 1448 f. 35), is in `../eck1531` (letters of 10 January and 11 April 1531).

Writer: Dr. Leonhard von Eck (c.1480-1550), chancellor of the Bavarian dukes Wilhelm IV and Ludwig X, writing from Augsburg to Landgrave Philip of Hesse. The letter is a confidential news report from the anti-Habsburg side, written in the months after the Treaty of Scheyern (May 1532), which joined Bavaria, Saxony and Hesse with France against Ferdinand's election as King of the Romans.

What it says: Saxony has arranged a meeting at Candlemas (2 February 1533) "against Coburg"; Eck urges that Hesse and Bavaria confer beforehand. Saxony has an embassy with the Emperor at Mantua; the Emperor has summoned Bavaria there to settle its quarrel with King Ferdinand, with gracious offers, but Bavaria will not go. The King of Poland has sent an embassy to the Emperor to make peace between Ferdinand and Hungary (John Zápolya). Last Saturday a French embassy came to Bavaria and offered to pay "the money" (the French subsidy); it has left and is to bring it. "The young [prince] of Württemberg" (Christoph, son of the exiled Duke Ulrich, who fled the Habsburg court in 1532) has disappeared, but Eck hopes he will find his way. The Palatinate has told Bavaria of its alliance with its neighbours; Eck supposes Hesse is one of them, and asks to be told who among the princes is in the League and how the alliance is framed, so that he might advise Bavaria to join it, provided it does not hinder "the election matter" and "the Württemberg matter". The Emperor courts Bavaria hard and now has the League (the Swabian League) to extend, with commissaries; Bavaria has refused. He asks Philip to let no one know he wrote.

Context (general, not from this file): Charles V passed the winter of 1532-33 in Italy (Mantua, then Bologna with Clement VII). The Swabian League ran out in 1534 and was not renewed; Bavaria's refusal is part of that end. Duke Ulrich was restored in Württemberg by Philip of Hesse in 1534.

## The system and the key

A homophonic substitution with a nomenclator, Early New High German, no word division. key.tsv lists 86 entries: 2-4 signs for most letters, signs for ch, ff, ll, sch, nn, rr, ss and st, word signs (ich, und, will, hab, hat, ist, auch, das), name signs (Babst, Kayser, Franckreich, Bayern, Sachsen, Hessen, K. Ferdinand, Wirtenberg, Engelland, Ungarn, Pfaltz, Meintz) and 14 nulls (one entry, NULL). 59 distinct signs occur in the letter.

The key sheet is in the same file (scans 0006-0010, dated 11 February 1532). The crossed oval (θ), 58 times in the letter and always where the clear copy has s, is on the sheet as the main sign for s (scan 0009, column s), as Brice Dudout pointed out; it is entered as S3. An earlier version of this folder had it as taken from the clear copy only. Three 4-shaped signs (a, f, i) and the hooked ψ-sign (d, and ch) are told apart in places only by the clear copy; NOTES "Transcription" and the doubts below say where.

Method claim: key recovered based on adjacent plaintext. The key sheet gives most values; the clear copy in the same file confirms them and gives the one missing sign. The reading is the key's output; the copy was used to mark letters the key does not give, never to change a sign.

control.py: with the key, 1,228 of 1,512 letters fall in German words of 4+ letters (modern lexicon, so a floor); 2,000 keys with the single-letter values shuffled among the letter signs (word, name and double-letter signs kept): mean 374, maximum 641, none as high.

## The clear copy

The copy (f.142r-142v) follows the cipher closely. Where they differ:

- f140v.L09: cipher and copy both have "raten mochte". An earlier version of this folder said the copy lacked the word; that was a gap in our reading of the copy. W. Williams settled the first sign by shape before the word was known to him.
- f140v.L05: both have "so uer auch / Souer auch e.f.g. nit zugegen"; the first reading of the copy ("Dann [?]") was wrong.
- f140r.L11: the cipher has "zwischen K. Ferdinand und Bayern", the copy "den konig Ferdinand und Bayrn".
- f140r.L21: cipher "pei Bayern gehebt", copy "an Bayrn gehabt".
- f140v.L06-L07: the copy has "mich verstendigen, wer von fursten in dem bund".
- f140v.L11: the copy has "Keiser plelt sehr umb Beyern, hat ytz den bundt zuerstrecken". The first reading of the copy ("Pfaltz steet umb ein itz den pund") was wrong, and the first cipher transcription had followed it; the blind readers, who saw Bayern and hat, were right.
- The copy's "Pro secundo", "Pro tertio", "Pro quarto", "Pro quinto" are not enciphered, but they are on the cipher page: f.140r has "pro secundo", "pro tertio", "pro quarto" and "pro quinto" in clear Latin, on lines L07 (before "Ist Bayern bericht"), L15 (before "So hat"), L19 (before "So[ll]en e.f.g.") and L24 (before "Ist der iung") (seen on scan 0148 for the write-up, 21 Dec 2026). transcription.txt and reading.md hold the cipher signs only and leave these clear words out; the word count is not affected. An earlier version of this note said they were not in the cipher letter.
- Spelling: the cipher writes "konik", "uorergangne", "eruolgen", "wirdet", "wegk", "wellen", "zu Kayser", "puntnus", "wirtenwergisch", "unterteniger", "niemanz", where the copy has "konig", "vorgangne", "erfolgen", "werde", "weg", "wollen", "zum Kayser", "pundtnus", "wirtembergisch", "underthaniger", "niemants". The reading keeps the cipher's spelling.

clear_copy.txt is a first-pass diplomatic reading by one reader (Claude) with holes marked [?].

## How it was transcribed

Three readers worked from the same images, two of them blind:

1. Claude transcribed all 48 lines with the clear copy beside it (a plaintext-guided first pass).
2. A second Claude session transcribed the same pages blind: it saw the images and a list of sign names and shapes, never the copy or any decoded text (1,214 signs, 185 with alternatives).
3. The Gemini agent of the AI Relay transcribed the pages blind as well (48 lines).

The first pass and the blind readings differed in 308 places; four systematic differences were settled by the clear copy (θ = s; the three 4-shaped signs; ψ for d and ch; "4o" as the IST sign or i + n). The other 119 differences went to a third Claude session as a tie-breaker, which judged each by shape against the key sheet, decoding nothing: 54 for the first reading, 55 for the second, 8 for another sign, 2 could not be told. The answers were applied as given.

W. Williams then answered 19 questions on the 15 closest calls (two rounds), blind, and a third round of 17 on the signs behind the remaining marked words: each question showed the whole line with a red arrow on the sign, a close-up, and examples of the candidate signs from the same page or the key sheet; captions named no words. Round 1 arrows on three questions missed their sign; they were redrawn and asked again in round 2.

## Human image check

William L. L. Williams V, 19 December 2026, three rounds (15 + 4 + 17 questions; round 3 with the A/B order shuffled). Agreed with the tie-breaker: f140r.L01 (upright with two bars, h), f140r.L08 (n-arch, d), f140r.L11 Bayern sign (bar with legs meeting under it), f140r.L22 (round body with upstroke, g), f140r.L25 (two bars, h), f140v.L03 (y with hooked foot, ch). Settled by his notes: f140r.L16, a separate backward-c sign (ff) between q and 9; f140v.L10, a B-shaped sign (r) between q and 3; f140r.L14, no extra sign before the crossed oval (the mark is the hooked dash already counted). Round 2: f140v.L09 first sign is the B-shaped r sign ("raten"), not the 6-shaped b. Round 3 changed five signs (tag, warumb, uertrag, gestelt, sollen; see doubts) and confirmed the rest. Could not tell, or matched neither example: f140r.L02 (x-sign, w or k), f140r.L23 (blot between πe and 4), f140r.L27 (looped d), f140r.L19 (z with dash), f140v.L12 (triangle with tall stroke).

## Fuller reading, 21 December 2026

After the merge the two open lines and the marked words were read again on enlargements, against the key sheet and the same signs elsewhere in the letter.

- f140v.L06 ends "uerstendigen, wer uon" and f140v.L11 reads "Kayser plelt ser umb Bayern, hat izt den pundt". Both were read from the signs first; the copy was then read again at these places and has the same words.
- Changed by sign shape and confirmed by W. Williams in a blind round (eye check 4, 21 Dec 2026; 11 signs, whole line with an arrow, a close-up, two examples, order shuffled, no words named): f140r.L03 E3 (gegen) and Z2 (angesezt), f140r.L27 E3 (seinen), f140r.L28 H1 (khan), f140v.L02 D2 (gedacht), f140v.L10 H1 (zukhomen), f140v.L19 N2 (untertenigklich).
- He could not tell four: f140r.L08 (Mant[u]a), f140r.L14 (uormal[s]), f140v.L14 (alle[s]) and f140v.L18 (p[itt]e). These keep the earlier sign and stay marked.
- Changed by shape, not put to a blind check: f140v.L06 (the last fourteen signs), f140v.L11 (the Kayser sign and the i of izt), f140v.L12 (one double-s sign, not two round s) and f140r.L24 (the k-shaped l sign where the word needs u, so "[u]erloren" is now marked).
- f140r.L04 "pos sein" stands as the key gives it (it had been marked p[esser]).
- The reader of these enlargements (Claude) knew the text by then, so this pass was not blind.

## Second copy from colour scans, 27 December 2026

Brice Dudout, with Claude agents. The key, the reading and the earlier transcription are the work of William L. L. Williams V.

**Two counts. By the rule fixed beforehand: 275 of 290 words sure (94.8 %), under the 95 % bar. With a human reader's look at three signs, made after the measurement: 278 of 290 (95.9 %),** which is what the replay prints. The second count departs from the rule, which allowed no second round; it does not replace the first. `fraction_read` holds 0.959 and its source line gives both.

- Material: colour scans, 300 dpi, of ff. 140r and 140v, received from the archive and not reproduced here. The earlier copies were made from the black and white film.
- Method: the rules were written and hashed first (SHA-256 89bb98c77973b6ef9bce29837757eabb805d5c86537273816fa2df1e105be170). Two AI agents, separately, copied 22 lines by shape (the 14 lines with holes and 8 without) under neutral codes. They had no key, no text, no language, and were not told which signs were in doubt. Both are models of one family and can share an error; a person has looked at three of the signs only (below).
- Not blind: the agent who prepared the strips and wrote the rules knew the text and had seen both pages reduced.
- Controls: each copy gives the published sign at 211 of 218 places of the 8 lines without holes (96.8 %; the rule asked for 90 %).
- Closed, both copies agreeing without a doubt mark: f140r.L08 U1 (*Mantua*), f140r.L14 S3 (*uormals*), f140r.L19 LL (*Sollen*), f140v.L18 I2 (*pite*, for the copy's *pitt*).
- Changed with no word gained: f140r.L16 one E1 more (*abgefertiget*), f140v.L13 A2 for A4 (both a), f140v.L12 B2 for F1 (the word stays a hole: [c]ommissari).
- Not closed: f140v.L14 *alle[s]*, both copies have the sign for s but one marks it doubtful. f140v.L07 *[in]*, both describe a long slanted stroke and a small n; it looks like the word *In* in ordinary writing, but neither copy calls it so.
- The slips of the writer stay holes: both copies confirm the signs of *anhe[n]gig*, *erpiete[n]*, *[p]otschaft*, *[u]erloren*, *so[ll]e*, *N[u]n*, *mein[u]ng*, *furs[t]en*, *hochs[t]en*.
- **Against us.** In three *e.f.g.* (f140r.L20, f140r.L28, f140v.L05) both copies gave the code of the *Franckreich* sign for the g. By the rule these three words are holes, hence 275. The cause is our list, which described *Franckreich* as "# with very long level bars, standing alone", after key.tsv. The key sheet (scans 0008 and 0010) has two uprights with **one** bar for *Franckreich* and two uprights with **two** bars for g. At the real *Franckreich* of f140r.L20 both copies describe "two short uprights crossed by one long level bar". So g stands in the transcription and the description in key.tsv is corrected. This was seen after the measurement.
- **A human reader's look at the three signs, after the measurement (27 December 2026).** f140r.L20 sign 3, f140r.L28 sign 25 and f140v.L05 sign 20 were shown on the colour scan, among three control signs, with one example each of g (G1), *Franckreich* and h (H1) from the key sheet, and "none"; one pass, order shuffled, no values or words named. The rule for the answers was written and hashed before them (SHA-256 22c2b90c4035dd4d8c9a18b44107bd0b54f5cddb9e3a608906b1178cdb44b34d). The reader chose G1 at all three places, got the three controls right, and says the expected reading was not seen before answering. So the published G1 of William L. L. Williams V is kept. **This departs from our rule**, by which two agreeing copies change the sign.
- Limits of that look: one person, on our side, not an outside check; the three places were chosen because the change broke a word we expected; the choice was between three shapes. The other signs of the second copy were not shown.
- The i of f140r.L16 and f140r.L24 is drawn as a small box with a tail; it is on the key sheet under i (scans 0008, 0009).
- At the end of f140v.L05 the last two signs of *zugegen* (E2 N1) are not visible on the colour scan, where the line runs into the binding; they rest on the earlier transcription.

## Transcription doubts

- W1 (f140r.L02, "widerumb", the sign after the Sachsen sign 31) - read: W1 (tie-breaker); checked: image, decode, transcription; W. Williams could not tell w from k on the crop; w gives "widerumb", as in the copy.
- R2 (f140r.L23, "pringen") - read: R2; checked: image, decode, transcription; a blotted sign; W. Williams could not tell; the reading needs r here.
- E3 (f140r.L27, "seinen") - read: E3; checked: image, decode, transcription; an earlier round left it open; W. Williams (eye check 4): the 3-shaped e.
- LL (f140r.L19, "sollen") - read: LL, before Q2; checked: image, decode, transcription; W. Williams on the film: neither the hooked dash (ll) nor the key's z-with-dash; both blind copies of the colour scan: the hooked dash.
- SS (f140v.L12, "commissari") - read: SS; checked: image, decode, transcription; read before as two round s signs; W. Williams (round 2): neither example.
- E3 (f140r.L03, "gegen") - read: E3; checked: image, decode, transcription; W. Williams chose G2 in round 3 and E3 in eye check 4, with better-centred examples; E3 kept.
- FF where the copy has ll (f140r.L25 "soffe") - read: FF; checked: image, decode, transcription; the reading marks [ll]; of the two other "sollen", f140r.L19 has LL (above) and f140v.L12, is an ɔ with a dash, the key's LL (tie-breaker and W. Williams agree; "sollen" now reads exactly); the r25 sign is a bare ɔ like the ff of "uerhoffe" in the same line (W. Williams, round 3), so the clerk wrote the ff sign for ll there.
- R2 (f140r.L09 "warumb", f140r.L11 "uertrag") and A4 (f140r.L02 "tag") - read: R2, R2, A4 (W. Williams, round 3); checked: image, decode, transcription; the tie-breaker had read the Wirtenberg sign, E4 and D1 here; W. Williams, blind and with examples of both, chose the r and a signs; that reading is kept and the disagreement recorded.
- clerk's forms confirmed (f140r.L12, L14, L21, L28; f140v.L12, L14, L15, L18) - read: as transcribed; checked: image, decode, transcription; round 3 confirmed the signs and the copy still differs (clerk's slips or forms the key does not give): f140r.L12 M1 for n (erpiete[n]); f140r.L21 A1 for p ([p]otschaft); f140r.L28 and f140v.L15 L1 for u (N[u]n, mein[u]ng); f140v.L14 N1 for s (alle[s]); f140v.L12 F1 for c, f140v.L18 Q2 for i (W. Williams: neither or can't tell); f140r.L14 the sign before g (W. Williams: neither the null nor the crossed oval; the tie-breaker: crossed oval, s).
- K2 H1 (f140v.L10, "zukhomen") - read: two signs, k and h; checked: image, decode, transcription; W. Williams (eye check 4): the h sign.
- end of f140v.L06 (T1 E1 N1 D1 I2 G2 E3 N1 W2 E1 R2 U4 O1 N1) - read: uerstendigen wer uon; checked: image, decode, transcription; the line runs towards the binding.
- L1 (f140r.L24, "lerloren") - read: L1; checked: image, decode, transcription; no crossbar seen on the stem; the reading marks [u]erloren.
- U1 (f140r.L08) and S3 (f140r.L14) - read: U1 and S3, before D2 and NULL; checked: image, decode, transcription; W. Williams (eye check 4, on the film): can't tell; both blind copies of the colour scan give U1 and S3.
- I2 (f140v.L18, "pite") and B2 (f140v.L12) - read: I2 and B2, before Q2 and F1; checked: image, decode, transcription; both blind copies of the colour scan.
- N1 (f140v.L14, "allen") and D2 (f140v.L07, "[in]") - read: as before; checked: image, decode, transcription; see Second copy; both words stay marked.

## Remaining gaps

- 12 marked words, mostly one letter each (anhe[n]gig, erpiete[n], [p]otschaft, so[ll]e, [u]erloren, N[u]n, furs[t]en, [in], [c]ommissari, alle[s], mein[u]ng, hochs[t]en); by the strict rule of the second copy three e.f.g. are holes as well (15) - blocker: workable; most are letters the clerk left out or wrote with another sign, confirmed in four image rounds and by two copies of the colour scans.
- clear_copy.txt is a first pass by one reader with holes - blocker: workable; a palaeographer's reading of f.142r-142v.

## Escalation

- [x] siblings: the whole of HStAM 3 Nr. 1450 was opened (key sheet scans 0006-0010, the cipher letters of 26 Aug, 8 Sept and 8 Dec 1532); the Gemini agent also searched Nr. 1451 and 1452 for clear copies of the August and September letters (none found).
- [x] clear-pages: the clear copy of this letter is on f.142r-142v and is used throughout.
- [x] known-keys: the key sheet dated 11 Feb 1532 in the same file; the 1530 "Beyerische Ziffern" of PA 1448 and the PA 1452 sheets were compared by the Gemini agent and are different keys.
- [x] print: web searches found no edition or calendar of this letter (PRIOR_ART.md); Wille 1882 (Restitution Ulrichs) works from this correspondence and is digitised, but its text was not searched (open avenue).
- [ ] key-rebuild: one sign added (θ = s); the ll forms and the g-like e are open.
- [x] retry: the doubtful signs were tried again in four blind image rounds; f140v.L06 and L11 were read again on 21 Dec 2026 and now read.

## What could still move

275 of 290 words by the rule fixed beforehand (94.8 %), 278 with the human reader's later look at the three g signs (95.9 %; the replay gives the same). The 12 marked words are single letters or short pieces; most are the clerk's own slips, which no better reading of the ink can remove. What could still move: a person's look at the colour scan for f140v.L14 (the last sign of alles) and f140v.L07 (whether In is ordinary writing); and Wille 1882, which may quote the letter.

## Cross-check by Brice Dudout (PR #2804, 21 Dec 2026)

Brice Dudout read the key sheet of 11 February 1532 independently and compared it with key.tsv. The two agree on all 14 nulls, the 8 double-letter signs, the 12 name signs and most letters. On the points raised:

- s: θ is on the sheet under s (scan 0009, checked). S3 now cites the sheet; the reading does not change.
- i: the entry I3, first listed as one sign ("cross over a 6"), is two signs on the sheet, a small cross (I3) and a 6 with a thin closed loop (I4), almost like B2, which has a single stroke (seen by Andrew Beling, with AI agents, 26 Dec 2026). Neither is used in this letter. No change to the reading.
- r / i: on the sheet a plain cross stands under i and a cross with a small loop under r. In this letter the cross is r throughout (as the clear copy shows); I3, the i form, is not used in the letter. No change to the reading.
- auch: he confirms the word sign ‡o as *auch* from its six uses here.
- w at f140r.L02: the sheet has a plain X for w, which gives weak support to *widerumb*. The doubt stays listed.
- g[e]gen at f140r.L03: he supported the e. The later blind check (eye check 4) agrees, and the word now reads exactly.

## Credits

- Brice Dudout (bdudout): independent reading of the key sheet and cross-check of key.tsv (PR #2804 review, 21 Dec 2026); second copy of 22 lines from colour scans, with Claude agents, and a human reader's look at three signs (27 Dec 2026).

William L. L. Williams V directed the work and answered the image questions. Google Gemini (AI Relay) made a blind transcription and searched the neighbouring files. Anthropic Claude made the first transcription, the clear-copy reading, the key table, the tie-breaker and blind passes, the reading, translation, control and this folder. Prior work: research/leads.json lead 1624 (the Eck "chiffrierter Briefwechsel", HStAM 3 Nr. 2550 and 2547) and the catalogue entry 563.

## Review of PR #3018, 21 December 2026

The reviewer (AI agent, for the maintainers; not a person) compared f140v.L06 and L11 with the scan and opened f. 142v of the clear copy: both new readings hold. The end of clear_copy.txt was corrected: the copy closes "geschriben Aus Augspurgk den Acht[en] decembris"; the Latin line "Ex augusta octava Decembris Anno xxxij" stands under the cipher on f. 140v, not in the copy.

## The same key in another letter (26 December 2026)

Hieronymus Łaski wrote to Landgrave Philip in this key on 23 May 1532: [`../laski1532`](../laski1532) (Andrew Beling, PR #4280). There the b-shaped 6 (B2) stands twice where the words need i.
