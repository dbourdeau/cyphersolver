# Mary Queen of Scots to Norfolk, "the 20th" [1570] — BL Cotton MS Caligula C II f. 74r

Status: in progress. f. 74r decoded with Tomokiyo's key, not yet read as sentences (reading audit, 22 Oct 2026).

**22 Oct 2026, reading audit** (George Lasry's test: can sentences be built and translated?): the line-by-line reading below has [..] holes, a stain or unkeyed signs in lines 1, 4-6, 8-10 and 12-17, so about half the sentences do not build: f. 74r is *decoded, not read*. Class read -> not read, method -> not solved, fraction_read unknown -> 0. The key, the dating and the gist stand.

**23 Oct 2026, re-read (REREAD_BRIEF batch b31, Claude Opus 5.5).** All 23 lines transcribed sign by sign
(`texts/f74r_signs.tsv`, corrections in `texts/f74r_corrections.tsv`), running text `texts/f74r_reading.md` + `_en.md`,
log `texts/f74r_reread_log.md`. Supplied words of the reading below that the signs do not carry are withdrawn
([g]entle -> [?lentle], be not [lost] -> demen, B[ishop of Ross], [to], [It], [lie?]). No key value adopted (13 unkeyed
signs, each once). CSP Scotland iii does not calendar f. 74. Scores 0.229 plain / 0.829 explicit holes / 0.714 with unkeyed
signs as holes; look-alike letters 3/1493. **Kept decoded, not read**: the opening, the *experiance* sentence, ll. 10-11
and l. 15 do not build, and legible runs in ll. 11, 15, 17, 20 are unresolved.

Marked undeciphered (cryptiana `mary.htm`, "Mary to Norfolk, 20th, 1570?"). Tomokiyo reconstructed the
key from ff. 66/69/75 and left a partial reading as an overlay image (`img/mary_CottonCaligulaCII_f74.png`)
and in an HTML comment. This directory completes the reading from the new BL IIIF images.

## Images
- Manifest: `https://bl.digirati.io/iiif/ark:/81055/vdc_100162985756.0x000001` (from searcharchives.bl.uk
  catalog/040-001102379). Image service is level 2 but refuses outputs over ~1024 px, so `fetch.py` /
  `region.py` stitch 1024-px tiles. f. 74r = canvas image `vdc_100163185275.0x00009B`-ish (see manifest).
- `img/f74r_text.jpg` = full-res text block (x 1000-6500, y 4900-9800 of the 7144x10328 image).
- `strips.py` cuts 23 slope-following line strips (`view/Lnn*.jpg`).

## Key (Tomokiyo, checked on f. 66r against its decipherment)
a ω, b φ, c Ш, d ∠, e 8, f 6/б, g A, h 3, i Π, k ǂ, l 4, m +, n a, o □, p 2, r ⊏, s H (#), t X, u/v ρ,
x Φ, y 7. Nulls g-like, m, small s, ῶ, Σ̃, ɓ, ₱. Word signs: and ⊧, but λ, for ⊞, friend ♁/б-cross,
have o (round), I 9o, in ④, is ᵻ, me, my, not ∥, our ε, that ᵹ, the X-slashed, to Z, will 4-barred,
with δ, would ƀ, you ʃ, your ∂; names: Q. of England V, B. of Ross IV, Murray L, Norfolk Rp.



### Reading (Mary's spelling kept; [..] = supplied/uncertain; {sign} = nomenclator sign not in the key)

1  I have, my oun good lord, [..] your friendl[y] [..] no [g]entle satisfaction, and fore
2  I will never take anithing in hand {⊕: unless?} some ver good mey come of it to me, anithing ex-
3  -ept I var sur it var to your veil as for myn; and if I mocht be so to us both, I would be sur
4  al schould not be in denger. For I have experiance [..] that [f]avour that me oune f[riend]s [...stain...] but no[t],
5  my oun lord, that your {a—} and myn friend[s] would not believe so to use a way can nothing content
6  the Queen of England. I find be that the cardinal is with that is veil mynded to help me; [..] for find meanes that
7  our caus[e] be not [lost] for falt of solisitation: vreit to the B[ishop of Ross] of your part, and I schal
8  be the nixt to [..] friendes, would al[so], as I kan, to persuad {⊘: a person} to hest [to] find meanes.
9  Be your sister Scrup or uther to caus [..] knou your mynd, for I have no meanes that he mey be
10 sur of forces, and had al friends in hand. [..] I trust God he will help us, as he be[gan] al-
11 -redy in delyvring us of our {o—} Murray. The Queen of England hes spok[en] courtusli to the B. of Ross of
12 you [..] schued, as if I would caus schut her friend a harkebus-schut. [It] would not hurt me, God be juge,
13 betvix us. I am asured that sche [..] sueves me the veyt [= Scots "wyte", blame] of Murray death {ø}; but God knoueth if
14 [..] her mynd would [..] at le[a]st you knou the treuth of this. God will, I trust, prosper us both, the
15 better that ve have som[e] [..] [..]les. That brut is that Murton is gon to[..]; but not for treuth it
16 I vreit [ane?] this: nicht to me Lord Talbot [..], not for treuth, it cometh from York. [..]
17 [..] I will end, and prey you not to constren you or hasard you to vreyt your self, but caus {⊗} but vreyt t-
18 -o ani uther in your nem, but you ar vel; and remembers your oune. I desyr no mor, for and [= if] I hear
19 nothing, I fear ever that som teales mak you ofendet at me. I schal, God veling,
20 never mak caus, but sens the last [lie?] I ever am in doubt of the lyk. I
21 prey him to preserve you from feynit friends, and send us mor confort, [and]
22 yet vi have had in this meantym in vel or vo, I schal ever remen yours feithful
23 til death. {Mary}. The tventi of this instant.

Dating: after Moray's murder (Linlithgow, 23 Jan 1570, harquebus shot) — Elizabeth suspects Mary ("gives me
the wyte of Murray death"); Morton rumoured on the move; Lord Talbot at hand (in 1570 the courtesy title of Shrewsbury's eldest son Francis, not Gilbert, who took it in 1582). So 20 Feb or 20 Mar 1570.

### Open points
- Unkeyed signs: ⊕ (l.2), ⊘ with inner b (l.8, a person), ø (l.13), ⊗ (l.17), {a—}/{o—} dash signs (ll.5, 11).
- l.1 "[..] your friendl[y] [b][ʃ']" and the "∠ s 3 ɹ" group after "lord" unread; l.4 end under a stain.
- ǂ standing alone = "and" (also k inside words: kan, spok, lyk, York); εʃ = "me"; б-with-bar = friend.

## Cecil's extract item 4 and proposed readings (issue #1406, Craig Vander Galien, 7 Dec 2026, round 20)

Craig Vander Galien (CraigVG, with AI tools under his direction) reports that f. 74r carries a small 4 above its first line, that the
endorsement on f. 74v carries a 4 above Norfolk's name, and that the paragraph numbered 4 in Cecil's extracts (f. 76v) follows the same
letter: it preserves the false report about Morton (Lord Talbot's news from York, Morton "too" gone, then the denial), in the same order
as ll. 15-16 here, and Mary's request that Banister write to spare the duke the trouble. Cecil's marginal year is 1569 old style; the
entry gives no month. He proposes (his table, readings not applied here):

| line | now here | proposed |
|---|---|---|
| 2 | `{⊕: unless?}` | **whatsomever**: the small plus goes with the crossed loop before *somever*; Tomokiyo's key already has that compound sign as *what* |
| 5, 11 | `{a-}`, `{o-}` | **enemy** (loop with long horizontal tail): "your enemy and myn" (l. 5), "our enemy Murray" (l. 11, Cecil's marginal Murray) |
| 9 | unread | **[?Lethington]** (Cecil, after Lady Scrope, seems to write *Lyddyngton*, probably William Maitland of Lethington); his earlier *Lyggyns* / John Liggins withdrawn |
| 15 | `gon to[..]` | **gone too** (Cecil: Morton also gone); removes the proposed gap after *to* |
| 17 | `{⊗}` | **Banister** at the crossed-circle name sign after *but caus*; a transcript of the Grafton cipher list (C III f. 104v) puts a crossed circle (upright cross, the letter's is oblique) above *Banister* |

His count for f. 74r: **393 of 435 sure words (90.34%)**, 20 probable, 3 restored, 19 unresolved, read in part; counted with bare gaps
once, words split across lines rejoined and one possible gap kept for the crossed oval at L13; L09 unresolved. Grading the edition by its
own uncertainty marks he gets 407 of 434 (93.78%). Both are under 0.95. Credit: Tomokiyo for key and interlinear reading, the
Cyphersolver contributors for the signs and open groups; his contribution is the match to item 4. He found no earlier explicit match in
the editions and searchable Edwards passages he examined.

Checked here: the readings fit the sentences they fill (l. 2 "never take anything in hand whatsomever good may come of it", l. 11
"delivering us of our enemy Murray", ll. 15-16 the Morton report). Not checked: any sign shape (the BL IIIF images at bl.digirati.io
are not reachable from the review environment, so f. 74r, 74v and 76v were not seen), the pairing of the 4s, the content of Cecil's
item 4, the Grafton list, and the 393/435 count (his word list is not in this folder). **Nothing was changed in
`texts/f74r_reading.md`, `f74r_signs.tsv` or the profile class**: each proposal is a new value for a sign that is unkeyed here, and
this folder's rule is that no key value is adopted from one occurrence without the image. If the match to item 4 holds, three of the
five unkeyed dash and plus signs (l. 2, 5, 11, 17) would get values, and the dating gains a second witness (Cecil's extract), which a
page would need. Class unchanged: decoded, not read.

## Cecil's item 4 read from the image (issue #4578, Andrew Sabo, 28 Dec 2026)

Cotton MS Caligula C II f. 76v (BL IIIF image service `vdc_100163185275.0x000098`, region x 1300-6500, y 1950-3450). The review opened this
region too and reads the same, with one change in the fifth line (*mentio[n]*, not *writeth*):

> [1569] at Tutbury, y^e first of this instant.
> She mentioneth y^e receipt of a frendly l[ett]re fro y^e D. of Norfolk.
> She mentioneth y^t hir and his enemy is now gon. [margin: w^ch semeth to be y^e E[rle] Murray]
> y^e lady Scroope is apoynted to gyve intelligence to Lyddyngton.
> mentio[n] y^t Murray is dead, and y^t y^e L. Talbott had it wrytten y^t night fro York y^t Morton shuld be also gon, but it is not so.
> She willeth y^t Banister may wryte to hir, for easyng of y^e Duke.

These are the points of f. 74r in the same order, so the match proposed in issue #1406 holds. Values that the extract suggests for signs without a
value. Each rests on one place and on a summary, not on a decipherment, so none is put into the key or the reading:

| line | sign | value | grade |
|---|---|---|---|
| 1 | {3̲2}, {ꝗ} | received, letter: "I have, my oun good lord, received your friendli letter" | probable (Sabo) |
| 9 | {rʒ} | Lethington, after "your sister Scrup" | probable (Vander Galien, Sabo) |
| 11 | {o—} | enemy: "delyvring us of our enemy Murray" | probable (Vander Galien, Sabo) |
| 5 | {a—} | enemy, by the order of Cecil's points; the sign differs from {o—} and the sentence does not build with it | possible |
| 17 | {⊗} | Banister | probable (Vander Galien, Sabo) |
| 16 | {∂} | had it [written], after "Lord Talbot" | possible (Sabo) |
| 2 | {⊕} | whatsomever; not in the extract | possible (Vander Galien) |

Open: {ʃ̊}, {⊔}, {∨}, {⊘}, {o°}, {ø}, {Ш—}.

**The date does not agree.** Cecil has "the first of this instant"; the letter ends "The tventi of this instant", and the signs for *tventi* are clear in our
transcription (l. 23). The letter is later than 23 January 1570. If Cecil is right it is of 1 February or 1 March 1570, if the letter is right of 20 February or 20 March.
His copy may have had another date, or one of the two has a slip. Not settled. A word search in the scanned text of Wright, *Queen Elizabeth and her Times* (1838;
archive.org) did not find the extract.

The class does not change: the stained sentences (ll. 4-6) and the runs in ll. 11, 15, 17 and 20 are still unread.

## Remaining gaps

- f. 74r ll. 11, 15, 17, 20: legible runs transcribed (texts/f74r_signs.tsv) but not resolved - blocker: not-attempted
- stain and blots in ll. 4, 6, 8, 10-14 - blocker: illegible
- unkeyed signs ⊕, ⊔, ∨, ⊘, o°, rʒ, ø, ⊗, three in l. 1, tail-dash family {a—} {o—} {Ш—} - blocker: no-key-material; each once on f. 74r; five have a probable meaning from Cecil's extract (f. 76v, see above), none is adopted; ff. 66, 69, 75 looked at in part only (issue #4578: a sign like ⊗ on f. 66r and one like ꝗ on f. 69r l. 1, not decoded in context)

## Escalation

- [ ] siblings: ff. 66, 69, 75 of Cotton Caligula C II searched only in part for the unkeyed signs (issue #4578); f. 76v (Cecil's extract item 4) read on 28 Dec 2026; f. 104v of C III (Grafton cipher list) named in issue #1406, not seen here
- [x] print: Cecil's extract item 4 (f. 76v) read from the BL image and compared with the proposals (issue #4578)
- [x] clear-pages: f. 66r's decipherment used to check Tomokiyo's key
- [x] known-keys: Tomokiyo's Mary-Norfolk key applied
- [x] print: CSP Scotland iii (Boyd 1903) searched 23 Oct 2026: siblings calendared, f. 74 not
- [n/a] key-rebuild: the key reads; the holes are in the reading
- [x] retry: 23 Oct 2026 sign-by-sign re-read of all 23 lines; still decoded, not read
