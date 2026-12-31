# Jean du Bellay (London) to Montmorency, 1529 — BnF fr. 3077 and fr. 3078 (catalogue item 4)

Status: already in print (Le Grand 1688, Scheurer 1969), written up (docs/dubellay.html). The 22 Oct 1529 opening is in Scheurer (photographs of the pages seen by chikchikchak on 31 Dec 2026); it was read here from the leaf in part on 23 Oct 2026 and throughout on 31 Dec 2026 (last section). The 30 June 1529 letter was transcribed and read from the leaf on 31 Dec 2026.

**22 Oct 2026, reading audit** (George Lasry's test): the 22 Oct 1529 entry is *decoded, not read*: the repository has only Le Grand's clear part; the ciphered opening is Scheurer's (Google Books snippets). The leaf fr. 3005 f. 165 is now reachable through the Gallica IIIF, so the opening can be deciphered here with the 1529 key.

**23 Oct 2026, re-read (b26):** fr. 3005 is Gallica ark `btv1b90599952`; ff. 165r-166r are canvases 259-261 (the signed original, 34 + 35 + 5 cipher lines, no decipherment on or near the leaf). Read sign by sign with `key_p21.tsv`: [`texts/22oct1529_reading.md`](texts/22oct1529_reading.md) (partial reading), English [`texts/22oct1529_en.md`](texts/22oct1529_en.md), value transcription `texts/22oct1529_transcription.txt`, sign values `texts/22oct1529_corrections.tsv`, log [`texts/22oct1529_reread_log.md`](texts/22oct1529_reread_log.md). The first five lines agree with Scheurer's snippets word for word. The first half reads as sentences: Wolsey's Italian servant asks du Bellay to intercede; Tuesday the seal was taken, his goods inventoried, those who handled his affairs for twenty years called to account; he chose the King over Parliament; the charges are the pilleries, lese-majesty, the legation, bringing Ferrara into the league at Amiens without the King's knowledge, a bond given to the King of France, the war on the Emperor; "ilz pretendent luy faict perdre la teste", and unless the King and Madame help him it stays there. The rest (f. 165v ll. 21-35, f. 166r ll. 1-5) keeps unread stretches. New sign values: cup = a, barred cup = s, ƕ = f, tall ϙ = m, barred triangle = l, x on a stem = e; R = faict, V = bien, 4 = madame confirmed; ꝑ (five places) and ℋ (two) are the two Kings by sense only (flagged). Score 0.51 (explicit holes 0.69): kept *decoded, not read*.

Split on 14 Oct 2026 under the one-key rule (George Lasry, 14 Oct 2026). This entry is Bayonne's cipher of 1529. The
catalogue item's sixth letter, fr. 3077 no. 23 of 28 Oct 1528 (DECODE R4254; copy Clair. 328 f. 291, R2287), is in du
Bellay's *first* cipher, which Bourrilly and de Vaissière recovered (1905) and George Lasry solved again (2022): a
different cipher, with its own entry, [`targets/dubellay1528/`](../dubellay1528/NOTES.md), page `dubellay1528.html`.
Its DECODE queue records (R4254, R2287) and the Bourrilly and Lasry credits moved there. The sections below keep
the 1528 letter where it was part of the identification of the item.

Earlier status (before the 22 Oct 2026 reading audit): found already solved (9 Oct 2026). Every cipher passage of the item, and the two by-products once thought
unread (16 June 1529, fr. 3078 p. 21; the opening of 22 Oct 1529, fr. 3005 f. 165), is printed in clear: Le Grand 1688,
Bourrilly 1905, and Scheurer, *Correspondance du cardinal Jean du Bellay* t. I (1969), no. 12 p. 41 (16 June) and
pp. 111-112 (22 Oct). The 16 June block was deciphered here from the leaf with the re-derived key (lines 0-6, about
181 of 194 signs, four left open) before Scheurer's text was seen; Scheurer then confirmed it and gave three word signs and the last
line. See section 6. Written up 9 Oct 2026: docs/dubellay.html (read from existing decipherment).

Working notes, 17 Sept 2026. Images: Gallica IIIF `btv1b90599292` (fr. 3077, 200 canvases) and `btv1b9060311s`
(fr. 3078, 177 canvases); in fr. 3078 canvas = page number (the volume is paginated, not foliated: p. 21 = canvas 21).
Downloads in `img/` (gitignored; `fetch_thumbs.py`, `fetch_pages.py`). Gallica dropped connections for most of the
session and returned 429 after ~30 requests; only fr. 3078 pp. 21–27, 31–32 were obtained at full size, no fr. 3077 page.

## 1. What the catalogue item is

The BnF notice (OAI record, `ref/oai_*.xml`) gives day and month only; the volumes are bound by day-month across
years. Identification from Le Grand's *Histoire du divorce* t. III (1688, Preuves, MDZ bsb10280117, OCR in
`ref/legrand3_*.txt`), Brewer's *Letters and Papers* IV (BHO, `ref/lp4_1529_dubellay_full.txt`) and the leaves:

| notice | date | L&P IV | Le Grand III | leaf | cipher state |
|---|---|---|---|---|---|
| fr. 3078 no. 3 "lettre chiffrée, XVIe de juing" | **16 June 1529** | not calendared | not printed | p. 21 (one page, 8 lines of cipher) | **never read**: DECODE R3688 "Non-decrypted"; not in Bourrilly 1905, Le Grand, L&P |
| fr. 3078 no. 4 "lettre chiffrée, XXIIe de juing" | 22 June 1529 | not calendared | pp. 327–332 (Béthune 8603 f. 25) | pp. 25–27 | contemporary **interlinear decipherment** on the leaf, word by word |
| fr. 3078 no. 5 "avec chiffre, XVe de juing" | 15 June 1529 | 5679 | pp. 323–326 | p. 31–33? (DECODE R3690 "partially decrypted") | printed in clear |
| fr. 3077 no. 18 "avec chiffre, XVIIIe de septembre" | 18 Sept 1529 | 5945 | pp. 354–359 | f. 113 (DECODE R4252 "Decrypted"; Friedmann's key NAF 4206 no. 5 "refers to fr. 3077 fol. 114") | printed in clear |
| fr. 3077 no. 20 "lettre chiffrée, IIIIe d'octobre" | 4 Oct 1529 | 5983 (+ BL Add. 28579 f. 178) | pp. 359–363 | f. 125? (DECODE R4253 "Decrypted") | printed in clear |
| fr. 3077 no. 23 "avec chiffre, XXVIIIe d'octobre" | 28 Oct **1528** | 4879 | (Le Grand III 188–192) | pp. 145–147 = canvases 143–145 (read on the leaf: "Monseigneur, je croy que me pensez si peu paresseux…") | Bourrilly 1905 no. 156 prints the 15 cipher lines in clear with the key they recovered ("la royne a dict à quelqung … l'Empereur ne cessera jamais qu'il n'ayt ruiné le roy d'Angleterre"); Lasry 2022 re-solved the key; DECODE R4254 "Non-decrypted" is stale |
| — (not in the catalogue item) | **22 Oct 1529** | 6019: "the beginning of the letter is in cipher, undeciphered" | pp. 377–379: "le commencement de cette lettre est en chiffre non déchiffré" | original not in fr. 3077 (Le Grand cites Béthune 8530, a different volume); copy fr. 3005 f. 165 | **opening unread since 1529**; Tomokiyo: "unsolved, in Bayonne's cipher (1529)" |
| fr. 3078 no. 17 "avec chiffre, XVIIe d'octobre" | 17 Oct 1529 (Wolsey's fall) | 6011 | pp. 369–375 (Béthune 8603 f. 113) | pp. 113–117 (DECODE R3691 "partially") | printed in clear; L&P's abstract includes the cipher passages |
| fr. 3078 no. 19 "avec chiffre, XXVIIe d'octobre" | 27 Oct 1529 | 6030 | pp. 379–381 (f. 133) | pp. 133–134 (DECODE R3692 "Decrypted") | printed in clear |

So the catalogue's "no decipherment noted" is Omont's inventory language. **All six letters of the catalogue item
are in print in clear**: fr. 3078 nos. 5, 17, 19 and fr. 3077 nos. 18 and 20 (15 June, 17 Oct, 27 Oct, 18 Sept, 4 Oct 1529) in
Le Grand 1688, from the Court's decipherments (Brewer 1875 abstracts them), and fr. 3077 no. 23 (28 Oct 1528) in
Bourrilly 1905, whose editors recovered its key. The item is therefore closed as *found already solved*. What the
sweep of the two volumes turned up beyond it: the whole cipher block of **16 June 1529** (fr. 3078 p. 21) has never
been read, and the opening of **22 October 1529** (not in these volumes; copy fr. 3005 f. 165) is marked undeciphered
by Le Grand, Brewer and Tomokiyo.

The 1528 letters are a different matter: Bourrilly and de Vaissière, *Ambassades en Angleterre de Jean du Bellay*
(1905, archive.org `ambassadesenangl00dube`, OCR in `ref/bourrilly1905.txt`) print the whole first embassy
(Sept 1527 – Feb 1529) in clear, recovered the lost key of du Bellay's *first* cipher themselves (letter of 28 Oct 1528,
fr. 3077 pp. 145–147, their no. 156 n. 6: "nous en avons retrouvé la clef qui était perdue"), and note that the
ciphered stretch of 21 Oct 1528 is "en chiffre dans le texte" (printed in clear). George Lasry re-solved the 1528
cipher in 2022 (Tomokiyo, GL.htm, "Bayonne's Cipher (1528–1529)", Clair. 328 f. 291 = the same 28 Oct letter).

Scheurer, *Correspondance du cardinal Jean du Bellay* t. I (1969) covers 1529–1535 and must print these letters; it
is on archive.org only as a lending copy (`correspondancedu0000remy`, text and search-inside blocked, HTTP 401/403)
and Google Books returned 429 all session. **Not checked.** If Scheurer read p. 21 or the 22 Oct opening, the
"never read" claims above fall.

## 2. The cipher and its key

"Bayonne's Cipher (1529)" (Tomokiyo, francis.htm, reconstructed from Clair. 333 ff. 24, 27 of June 1530; image
`ref/tomokiyo_francisBayonne.png`): a homophonic symbol alphabet (2–4 signs per letter, no k/v/w; u = v), a few
nulls, word signs for *roy* and *madame*. Paul Friedmann's 19th-century reconstruction is BnF NAF 4206 no. 5
(DECODE R9467, image not public). Tomokiyo lists the same cipher in Clair. 329 f. 139 (30 June 1529), Clair. 330
ff. 16, 71, 85 (18 Sept, 17 Oct, 27 Oct 1529, the copies with decipherment), fr. 3040 f. 68 (30 June, "undeciphered"),
Clair. 312 f. 325, Clair. 313 ff. 339, 343, fr. 3005 f. 165 (22 Oct, "unsolved").

The key was re-derived here from the leaf itself: the 22 June letter (pp. 25–27) carries the Court decipherer's
interlinear reading over every cipher sign, and Le Grand prints the clear text, so glyph and letter align one to one
(`img/c025_*`, `img/c027_*` windows). Readings confirmed on p. 25–27 (glyph → letter; T = Tomokiyo's table):

| letter | signs seen | notes |
|---|---|---|
| a | c, ∪, ⊔, ∩, ɔ | T has ɔ c ∪ ⊔; ∩ new ("desia", "de la") |
| b | * | T also ⊓ |
| c | Y (y-shaped, hooked), ⊐ | "icy", "rechercher" |
| d | ℘ (curled p), ⊏ | "desia", "viendra", "de" |
| e | ω, ✝ (cross with top serif), ✗ (x with descender) | "viendra", "et", "desia" |
| f | ═, ⫽ | "fin", "faire" |
| h | ρ (9-shaped), L | "rechercher" (both) |
| i | —o, o— (bar and small o, either order) | "faire", "qu'il", "fin", "desia" |
| l | △, ⧋ | |
| m | ◇, ◇ with small cross at lower right | "me", "ma part", "mon" |
| n | +◇, ◇+— (cross and diamond, cross left or bar right), —ᴜ | "fin", "viendra", "sont", "honestes" |
| o | 3, ε, **B** | B is not in T; "mon", "roy", "ont", "pou-oir" fix it |
| p | Λ, λ, H | "partie", "pour", "aporter" |
| q | ⊤ | "qu'il", "que" |
| r | ⊡ (dotted square), □ | |
| s | ᴜ—, —e (bar and e-loop), ᒐ (hook), cross with bottom curl | "desia", "assez", "honestes", "se" |
| t | ✧̂ (diamond with cross on top), ⚲ (circle on cross), cross with top hook | "partie", "et", "sont", "semblant" |
| u/v | 8, ℓ, y, ξ | "pour", "que", "trouvez", "vous" |
| x | ϖ | T; not confirmed here |
| y | π | "icy", "envoyé" |
| z | ¨j (j with two dots) | "assez", "qu'ilz" |
| words | V = bien; R = fault; —ʔ = paix; ᛏ = madame; ee = roy; ○ = les? ; ⊞ (boxed cross) = a name | V, R, paix new to T |

## 3. Reading of 16 June 1529 (fr. 3078 p. 21) — partial

Clear text (first reading) in `p21_transcription.md`: du Bellay writes about "l'evesché" he hopes for, "la menée
qu'on me veult f[aire], que je sçay depuys le retour de mon homme", and asks Montmorency "en renouveller quelque
mot" to the King and to send his decision by the next despatch. Eight lines (c. 190 signs) are in cipher.
With the key above the block reads in stretches:

- l. 0: … *(c|v)ous et(?) trouvez … la ou* (the sign after "trouvez" is ═ = f, giving "fon la ou"; "bon" expected)
- l. 1: *…ptez a vous, [j']ay en…e de faire*
- l. 2: *semblant [que] madame ne fust a … pour con-*
- l. 3: *-clure … la [⊞] luy ayt par-* (⊞, a boxed cross, is a person; "luy ayt parlé" likely)
- l. 4: *… importun(?) … [il] fault envoyé querir pou-*
- l. 5: *-voir; il ne fauldroit oublyer a le*
- l. 6: *faire …*
- l. 7: … then clear *toutesfois, messire, vous ne …*

About 60 % of the signs resolve to a letter that yields French; the rest are the diamond-cross family (m/n/t),
the two cross-with-hook signs (s/t) and three signs not seen on pp. 25–27 (ℒ, ⊞, ⊏ with an overbar). Glyph reading
at 4 262 px width is the limit; the per-glyph windows are in `img/c021_Q*`, `img/c021_Z*`.

## 5. Independent check on a catalogue letter: 17 Oct 1529 (fr. 3078 pp. 113–117) read on the leaf

Fetched at full size in a third pass. The letter is four pages almost entirely in cipher with no interlinear
decipherment (one word, *n'empesche*, glossed on p. 116); Le Grand's clear text therefore came from a deciphered copy
(Clair. 330 f. 71). The first cipher lines (p. 113, from "Au demourant") read with the key above, sign by sign:

    —o ∪ π | ω ◇₊ ✚̂ | 8 ✗ 3 o— □ | ⊞ | en ses | ω …          → j'ay est[é] veoir [le Cardinal] en ses e[nnuis]
    3 8 | ⊤ ℓ ω | △ o— ∪ π | ✧̂ □ ε ξ ω | △ ω | λ ⧋ ℓ o— | ρ □ ∪ ◇+ ✧̂ | exemple
                                                            → ou que l'y ay trouvé le plus grant exemple

Le Grand III 370: "Au demourant, j'ay esté voir le Cardinal en ses ennuis, où que j'y ay trouvé le plus grand exemple
de fortune". So the key reads the catalogue's 17 Oct letter directly from the leaf, independently of the 1688 print,
and fixes two more signs: the boxed cross ⊞ = *le Cardinal* (Wolsey), and ρ (open loop) = g beside the closed-loop
9-shape = h. With ⊞ = le Cardinal, p. 21 l. 3 reads *… le Cardinal luy ayt par[lé]*, i.e. the 16 June letter already
concerns Wolsey's intervention over the bishopric du Bellay hoped for. The 27 Oct letter (pp. 133–134) carries the
decipherer's interlinear reading over some twenty cipher lines (`img/c133_L*` windows cut, not yet read): the crib to
finish the p. 21 variants.

## 4. What is checked, not checked, and next

Checked: BnF notice items against Le Grand, L&P and the leaves for fr. 3078 pp. 21–27, 113–117, 133–134 and fr. 3077 canvases 128–150 (dates 16, 22 June 1529 read
on the leaf); Bourrilly 1905 for every 1528 date (all printed in clear); DECODE records R3688–3693, R4252–4254,
R9467, R2287; Tomokiyo francis.htm and GL.htm; Le Grand III pp. 318–400; L&P IV May 1528 – Nov 1529 du Bellay entries.
Not checked: Scheurer 1969 (lending copy); fr. 3077 leaves (Gallica down); Clair. 330 copies with decipherment;
fr. 3005 f. 165; NAF 4206 (restricted).
User must verify: the partial reading of p. 21 word by word against the leaf, and whether Scheurer prints p. 21.

fr. 3077 canvases 128–150 were fetched at 2000 px in a second pass (`img/p3077_2000`): 131–133 = 12 Oct 1529 in
clear, 135–138 = 16 Oct 1529 in clear, 143–145 = 28 Oct 1528 (pp. 145–147, the first-cipher letter, 15 lines of
cipher, Bourrilly no. 156), 149–150 = 1 Nov 1528. No 22 Oct 1529 leaf is in this stretch, consistent with Le Grand's
Béthune 8530 reference pointing to another volume.

Next: (1) finish p. 21 with the pp. 26–27 windows (`img/c027_L*`) to pin the diamond-cross and hooked-cross variants;
(2) the 22 Oct 1529 opening from fr. 3005 f. 165 (Gallica ark to find) with this key; (3) Scheurer t. I for both.
(Superseded by section 6: Scheurer prints both.)

## 6. Second pass, 9 Oct 2026 (DECODE login, Scheurer snippets)

**Access.** The DECODE cookie now works. Record pages saved in `decode/R*.html`; images (gitignored) in
`img/decode/`. No DECODE record of this group carries a DOC transcription. R9467 (Friedmann's key, NAF 4206 no. 5)
has **no image uploaded at all** (the record page lists no file; not an access problem). R3688 (p. 21) has the page
plus three high-resolution crops of the cipher lines (P2-P4, 2,500-3,200 px), which the transcription below uses.
Also fetched: R3689 (22 June, pp. 23-25, with interlinear), R3691 (17 Oct), R3693 (p. 165), R4229 (fr. 3040 f. 68).
Gallica IIIF and SRU now answer 403 (Cloudflare challenge) to scripted requests, so fr. 3005 f. 165 and fr. 3077
were not fetched. Tomokiyo's table re-downloaded to `ref/tomokiyo_francisBayonne.png`.

DECODE search (harvest `research/catalogue_harvest/decode/list.json`) for du Bellay / Bayonne / fr. 3077 / 3078 / 3040 /
3005 / Clairambault 328-333 / NAF 4206 turned up one record not in the table above: **R4229, fr. 3040 f. 68**
(London, "dernier de juing" = 30 June 1529, four pages, about two of them in cipher, status "Non-decrypted"). It is
**printed in clear** by Le Grand III 333 ff. (from "Vol. 1042 f. 68"; it opens "vous verrez par les Lettres du Roy
partie de ce que vous sçaurois mander ...") and calendared in L&P IV 5742 (30 June, "à la Haye"). Tomokiyo's Clair. 329
f. 139 is the deciphered copy of the same date. So R4229 is also found already solved. NAF 4206 nos. 1-19
(R9463-R9481) are Friedmann's keys for other French envoys 1528-1549; only no. 5 concerns this cipher.

**16 June 1529 (p. 21) deciphered on the leaf.** Re-transcribed sign by sign from the DECODE crop (`p21_signs.txt`,
194 signs, measured with `--drop-first`) and deciphered with the key of section 2 plus Tomokiyo's table. Before any printed text was
found, the reading stood at: *si vous [?] trouvez bon l'advis que piecza vous ay envoé de faire semblant que madame
ne fust allée pour conclure, et qu'estant là [boxed cross] luy ayt par importunité [R] envoyé querir pouoir, il ne
[ℒ] faudroyt oublyer a le faire dater de ce temps là et du lieu ... roy*. Signs fixed in this pass: ẍ (x over x) = l
(Tomokiyo; "allée"); ⊑ (bracket with inner bar) = q, written for *que*; ⊽ (triangle on a crossed stem) = i
("piecza", "importunité"); the diamond family splits as diamond with stem or tail = m, diamond on a cross = t,
diamond with a side cross = n; -ʊ- and ʊ = s; ꝺ = d ("l'aduis", "faudroyt", "dater"); the y-shaped sign with a long
descender = u/v ("vous"), distinct from the upright Y = c; "=" stands for b in "bon" (f elsewhere: a slip or a
homophone); the long stroke in line 1 that looked like a hooked s is the descender of ξ from the line above.

Scheurer's edition then turned out to print the whole block (Google Books snippet view, id `eNw8AAAAIAAJ`, p. 41,
letter no. 12, "[1529], 16 juin. Londres. A Anne de Montmorency"): "Monsr, si vous trovez bon l'advis que piecza vous
ay envoyé de faire semblant que Madame ne fust allée pour conclure et que ostant madame Marguerite luy ait par
importunité faict envoié querir povoir, il ne vous faudroyt oublier a le faire dater de ce temps la et du lieu ou
sera le Roy. Toutesfoiz, Monsr, vous ne luy en ferez semblant ...". This agrees with the leaf reading word for word
and supplies: ℒ = *vous*; R = *faict* here (the 22 June interlinear glosses R as *faut*, so R is the word sign
fault/faict); the boxed cross with a loop at its centre = *madame Marguerite* (Margaret of Austria, negotiating the
Cambrai peace with Louise of Savoy; the context supports it); line 7 = *ou sera le Roy*. The sign before *Roy* is ꝛe,
Tomokiyo's word sign for *roy*. The ꝡ sign (line 0 after *vous*, line 7 after *roy*) has no counterpart in the print in
either place: a null. Three signs in line 7 between *lieu* and *ou* (ρ with a triangle foot, ȸ, a small x) have no
counterpart either; ȸ is probably Tomokiyo's ƒ-shaped null, the other two are unexplained. The smudged sign before
*roy* stands where the print has *a le*.

Two small disagreements with Scheurer: the signs give *et qu'estant là madame Marguerite* (⊑ ✗ -ʊ- t a n t l a [MM]),
where the snippet shows "et que ostant madame Marguerite" (misprint or OCR slip); and "envoyé" in line 1 is
enciphered *envoe* (no y sign). The boxed cross on p. 113 (17 Oct) was read as *le Cardinal* from Le Grand in section
5; the p. 21 sign has a loop at the centre of the cross, so the two are probably different word signs. Not re-checked
on p. 113 in this pass.

Measured: 194 signs; 191 have an established value (letter, word sign or null) = 98.5 %. (The first count, 167, was
wrong: `--measure` skips lines starting `==`, and line 6 opens with the sign `=`; the lines now carry labels L0-L7.)
Before Scheurer, lines 0-6 (181 signs) had all but four values: ꝡ, ℒ, R and the boxed cross; every plaintext word of the
block is read and agrees with Scheurer. Unexplained: ρ-with-triangle and small x in line 7, and the smudged sign.

**22 Oct 1529 opening: also in print.** Scheurer pp. 111-112 prints the letter from its opening: "Monseigneur, la ou
je vouldroye, si ne me sçauroye-je guarder d'accorder au cardinal d'York sa requeste qu'il me faict faire par ung sien
serviteur italien qui luy est demouré seul feal ..." (the servant is Agostino, Wolsey's physician, per his note),
running on to "... bien asseurez d'avoir maint tour de corde ..." and then "Escripvant ceste lectre, ay sceu que monsr
le Legat vient d'estre mys hors de sa maison", where Le Grand's clear text begins. So the passage Le Grand (1688),
Brewer (1875) and Tomokiyo call undeciphered was read by 1969 (from which copy, or by Scheurer himself, is not visible
in the snippets). Not compared with the cipher: fr. 3005 f. 165 is on Gallica only (403 to scripts this session) and
has no DECODE record.

**Contamination.** Readings existed in print for every piece: Le Grand 1688 (four 1529 letters and 30 June), Bourrilly
1905 (28 Oct 1528), Scheurer 1969 (16 June block, 22 Oct opening). The 16 June block was deciphered here from the
leaf before Scheurer was found (lines 0-6), so that reading is independent; ℒ, R in this place, the boxed cross and
line 7 came from the print.

## DECODE queue

- R3688 (fr. 3078 p. 21): date 16 June 1529 (not 1520-1540); status Decrypted: deciphered text printed in Scheurer,
  Correspondance du cardinal Jean du Bellay t. I (1969), no. 12 p. 41; attach `p21_signs.txt` and the plaintext above.
- R4229 (fr. 3040 f. 68): Jean du Bellay to Montmorency, London, 30 June 1529 (not 1526-1529); printed in clear in Le
  Grand, Histoire du divorce III (1688) pp. 333 ff.; L&P IV 5742 (30 June 1529); deciphered copy Clair. 329 f. 139
  (Tomokiyo). Status Decrypted (in print).
- R3689-R3692, R4252-R4254: dates (records say 1520-1540 / 1626-1629) are 22 June 1529 (pp. 23-25, interlinear),
  15 June 1529 (pp. 31-33), 17 Oct 1529 (pp. 113-117), 27 Oct 1529 (pp. 133-134), 18 Sept 1529 (fr. 3077 f. 113),
  4 Oct 1529 (f. 125), 28 Oct 1528 (f. 145); printed sources per the table in section 1. R4254: status Decrypted
  (Bourrilly 1905 no. 156; Lasry 2022). R3693 (p. 165): date not checked.
- R9467 (NAF 4206 no. 5): no image is attached to the record (not merely restricted).
- New record suggested: fr. 3005 ff. 165r-166r (Gallica btv1b90599952, canvases 259-261; 22 Oct 1529, London, Bayonne's
  cipher 1529), printed in Scheurer t. I pp. 111-112; attach texts/22oct1529_transcription.txt and the partial reading.
- R2287 (Clair. 328 f. 291, 28 Oct 1528): solved by Lasry 2022; text in Bourrilly 1905 no. 156; it is the 1528
  cipher, which is why the record's note says Tomokiyo's 1529 table does not fit.

## Independent verification by Brice Dudout (PR #572, 14 Nov 2026)

Brice Dudout (PR #572, `VERIFY_dudout_20261114.md`, `verify_dudout_20261114.py`).

16 June 1529 (p. 21). His decoder reads only `key_p21.tsv` and the sign half of each token of `p21_signs.txt`: 194
tokens, 191 give the value of their label, 3 are outside the key (line 7). All 216 decoded letters occur in order in
`texts/16jun1529_decryption.md`; the decryption adds the v of *trouvez*, the second l of *allée*, *ue* after the que
sign (twice) and *le* at the end, which are the edition's spelling, not the cipher's. Re-run here: same figures. On
Gallica (btv1b9060311s f21) he reads the smudged sign of line 7 as the open a cup under a blot. Looked at here at full
size: a small rounded sign under a faint blot after `ω ⊡`, which fits the cup. The first transcription already had
"a?". Adopted: the cipher has *ou sera*; only *le* is not enciphered (`sera [le]` in the decryption). ρ with a triangle
foot and the small x stay without value.

22 Oct 1529 (fr. 3005 ff. 165v-166r, btv1b90599952 f260-f261). He re-read f. 165v ll. 24-25 and 29-30 and f. 166r
ll. 1-2 and keeps three shapes apart that the first transcription wrote alike: the cross with a slanted foot stroke
(e), the closed q-head on a crossed stem (t) and the hooked stem with no closed head (s). The row "ꝗ t / s
conflicting" of `texts/22oct1529_corrections.tsv` is therefore two signs. New readings: "saichant ne consentent de
ceste reques[t]e suz payne de le faire incontinent mourir", "la fureur de ses enemys qui luy ont ainsi tranportes",
"si avant des deux", "vous en". Checked here against the files, not sign by sign on the image: the twelve signs of
v25 as first transcribed (`♀ ω ⊡ ‡◇ ⊤ ℓ ‡◇ ᴖ ω ʊ 8 j̈`) give t-e-r-e-q-u-e-s-e-s-u-z with the values of `key_p21.tsv`
(♀ t, ω e, ⊡ r, ℓ u, ʊ s, 8 u, j̈ z), so the new line is a plain key decode. Canvas 260 was fetched and the lines
located; the three shapes were not told apart again here.

Read share of the 22 Oct reading (`v10_relabel.share` on `texts/22oct1529_reading.md`): 0.913 (471 words, 45 holes)
before, 0.922 (475, 40) after. Under 0.95: decoded, not read, as before. (`v10_relabel.measure` reports 1.0 for this
entry because the entry has no `reading` field and the measure falls on Le Grand's printed text: not a figure of
this reading.) Still open on those lines: v30 after "ont mais", w2 after "ce que".

## Remaining gaps

- 16 June 1529: one sign after "quelque mot a", in the clear text below the block; undeciphered in Scheurer p. 41 n. 3 too. blocker: too-short; it occurs once.
- 30 June 1529 (fr. 3040 f. 68): one person sign, *Norfolk* (L&P IV 5742) or *Anne Boleyn* (Scheurer 1969 p. 58). blocker: too-short; the sign occurs once, and it is not Anne's sign of 17 October.

## Escalation

- Siblings: DECODE swept for du Bellay / Bayonne / fr. 3040, 3077, 3078, 3005, Clair. 328-333, NAF 4206; R4229 found and
  identified (in print).
- Clear pages: 22 June interlinear (R3689) checked for R (= faut) and V (= bien); p. 21 clear text used as context.
- Known keys: Tomokiyo's table (re-downloaded) and the section 2 key applied; Friedmann's key (R9467) has no image.
- Print: Le Grand III, L&P IV, Bourrilly 1905 checked earlier; Scheurer t. I found by Google Books snippet search
  (phrases "faire dater", "semblant que Madame", "maint tour") and covers both by-products.
- Key rebuild: the p. 21 signs fixed in this pass are listed above.
- Retry: Gallica retried (403, Cloudflare); DECODE retried (works). 23 Oct 2026: Gallica reached through openapi.bnf.fr; the 22 Oct leaf read sign by sign (partial reading, b26).

## Assumptions for George's review

- Credit: George is no longer credited on this entry. His 2022 solution (Tomokiyo, GL.htm "Bayonne's Cipher
  (1528-1529)", on Clair. 329 f. 9, fitting Clair. 328 f. 291) is of du Bellay's first cipher, which none of this
  entry's documents uses; Tomokiyo distinguishes it from the 1529 cipher (Clair. 329 f. 139). The credit is on
  dubellay1528.
- Bourrilly's note (1905, p. 432) says the first cipher was also used in a letter of 28 May 1529; no document of
  this entry is of that date, so no 1529 letter here is assumed to be in the first cipher.

## 14 Nov 2026, full-texts audit: transcriptions of 22 June and 30 June 1529

The audit asks for the cipher as written beside each decryption.

- **22 June 1529** (fr. 3078, Gallica views 25-27 of btv1b9060311s; the leaves are numbered 23-25, which is DECODE R3689's
  "pp. 23-25"; the profile's "pp. 25-27" are the Gallica view numbers). No transcription existed (the signs had only been
  aligned with the interlinear to derive the key). Views 25-27 were fetched from `openapi.bnf.fr` and the cipher passages
  of the **first two pages** transcribed sign by sign: `texts/22jun1529_transcription.txt`, 16 lines, 252 signs. It is a
  single AI transcription, not checked by a person, and it was made with the decipherer's interlinear in view: signs of
  the diamond-and-cross family (m, n, t) and some cross signs follow the letter written above where the shape did not
  decide. Every line decodes with `key_p21.tsv` and the section 2 table to the word above it. Seen on the way, not in the
  section 2 table: one-sign words glossed *mais* and *c'est*; a sign of two uprights crossed twice glossed *duc de
  suffort* (twice); the boxed cross glossed *le cardinal d'Yort*; an o with a stroke for g (*charge*); the leaf writes
  *viendra il*, *aporter*, *noueles*, *honestes*, *demesler* and "c'est ce qu'il me semble" with *qu'il* in clear.
  **Not done:** the nine cipher lines of the third page (view 27, "ilz sont icy assez bien ... la medecine") are not
  transcribed; the image is reachable, the pass was not finished in this session.
- **30 June 1529** (fr. 3040 f. 68, DECODE R4229): no transcription, and the image was not reached. DECODE gives only
  thumbnails without a login; the Gallica ark of fr. 3040 is not recorded in the repository, Gallica's search answers
  403 to scripts and a web search did not give it. `transcription_missing` records this. The ark of fr. 3040 (then the
  IIIF route) or a logged-in fetch of R4229 unblocks it.
- No change to class, method, states or fraction_read.

## 31 Dec 2026, chikchikchak (with Claude Opus 5.6): 30 June transcribed, 22 October read through

**30 June 1529.** fr. 3040 is Gallica `btv1b9059870w`; f. 68r-69v = views 110-113. All the cipher was transcribed sign by sign:
`texts/30jun1529_transcription.txt` (842 signs, 5 marked doubtful), values in `texts/30jun1529_signs.tsv`; `python decode_signs.py` prints the
decode. 18 signs are hidden in the binding today. They come from Clairambault 329 f. 139 (`btv1b9000762t`, views 125-126): that copy
is not a decipherment, as Tomokiyo's list was understood here, but an 18th-century copy of the cipher itself, sign by sign.

- Le Grand's "[...] et [...]" is one person sign after two nulls. *Letters and Papers* IV 5742 (1875, in `ref/`) already has "du duc de Norfolc", from a
  transcript. So the name is not new.
- Le Grand's "quelque peu paoureux" is *quelque peu amoureux* in the cipher. The m is one of the signs taken from the copy; the a before it is
  visible on the original. **Not new:** Scheurer (1969) p. 58 already prints *amoureux* (seen the same day, see below).
- "a la Haye" (Le Grand; L&P repeats it) is *a haste*, in clear on the leaf. The other differences are listed in `texts/30jun1529_reading.md`.
- Letters: the double epsilon has two forms, two loops = u (*trouvant*, 22 Oct) and three loops = rr (*courrier*, *arrivant*, *verroient*, *arrivee*).

**22 October 1529.** `texts/22oct1529_reading.md` now builds sentences throughout: 442 cipher words, 14 marked places, 0.968 (0.922 before, on all words). It counts as read since the review of PR #5647 (31 Dec 2026). The changes and
their evidence are in the log and in the corrections file.

**17 October 1529, one blank.** Le Grand prints "ce Roy ne vivra gueres plus que [...], auquel". On the leaf (fr. 3078, view 117) the blank is the double-u
sign, which is *l'Empereur* on 30 June and fits on 22 October. Proposed; `texts/17oct1529_reading.md` was not changed.

**What this is not.** Both texts were in print before (Le Grand, L&P, Scheurer), so nothing here is a first decipherment. The readings are one AI
pass, made with the printed text or the earlier reading at hand, and no person has checked them.

**Lead for the print check.** Scheurer t. I can be borrowed at https://archive.org/details/correspondancedu0000remy (an account is needed; the
search inside refuses scripts).

## 31 Dec 2026, chikchikchak (with Claude Opus 5.6): 17 October, 22 June p. 3 and 16 June line 7

**17 October 1529, all the cipher.** `texts/17oct1529_transcription.txt`: 2243 signs, 582 cipher words, 9 signs marked doubtful, 13 cut at the inner margin and supplied; every sign has a
value (`python decode_signs.py 17oct1529`). The reading now follows the leaf from "Au demourant" to "d'en avoir pitié". Le Grand's print holds, with these corrections:

- "de la plus grant partie *luy ay couppé la broche*, voyant qu'il ne touchoit au bien des affaires du roy qu'on luy accordast": on most of Wolsey's requests du Bellay cut him short. Le
  Grand lost the words and ran two sentences together; L&P IV 6011 lacks them too. **Not new:** Scheurer (1969) p. 108 prints them.
- "qu'il *ne* seroyt ja besoing que je misse en chiffre" (clear on the leaf; Le Grand drops *ne*, L&P has the sense).
- "faict *rechercher*" for *requerir*, "le pis de son *cas*" for *mal*, and smaller ones listed in the reading. The blank after "plus que" is the double-u sign, *l'empereur* (so Scheurer p. 110).

**22 June 1529, view 27.** The nine cipher lines are transcribed (168 signs) and agree with the decipherer and with Le Grand. "Ung bon *juillet* preparatif" is enciphered
i-u-ll-e-t; before "la medecine" it is probably *julep*, not the month (a suggestion).

**16 June 1529, line 7: closed.** The three signs without value between *lieu* and *ou* occur on view 27 of the 22 June letter (ρ with a triangle foot l. 6, the barred sign l. 4, the small
r l. 7), and the decipherer passes over each. They are nulls. The boxed cross of p. 21 and the Cardinal's sign of p. 113 are different signs.

**30 June 1529 against Scheurer.** A photograph of Scheurer t. I pp. 58-59 shows that he had *amoureux* in 1969. He prints *Anne Boleyn* where L&P has Norfolk. The table is at
the end of `texts/30jun1529_reading.md`. He divides *eu refaicte*; the double u (below) gives *euvre faicte*.

**Scheurer pp. 41, 108-112 (photographs, 31 Dec 2026).** 22 October: the reading made here from the leaf agrees with his, *juges* and *non* are confirmed, *me desplaise* is corrected to *me deusse*. 17 October: his pp. 108-111 agree throughout and already have *couppé la broche*, *l'Empereur*, *rechercher* and *cas*, so none of the corrections of Le Grand is new. 16 June: his notes 2 and 3 report an undeciphered sign twice. The first is four signs, all nulls elsewhere; the second stays unread (`texts/16jun1529_decryption.md`).
Copies of 17 October named by Scheurer p. 111: BnF fr. 5499 ff. 147v-150, fr. 20456 pp. 293-298, Clairambault 330 ff. 71-72.

## 31 Dec 2026, after Brice Dudout's review of PR 5647: signs for double letters

He asked that every change between the key output and the reading be marked, for instance *baile* > *baillé*. Checking that showed that some values were wrong, not the readings. **The cipher has one sign for each of
these doubled letters:**

| Sign | Was | Is | Evidence |
|---|---|---|---|
| x with a diamond head | l | **ll** | 19 of 19 places on 30 June and 17 October (telle, malle, recullé, aller, elles ...); *aller*, *avaller* under the 22 June gloss; *allée* on 16 June |
| dash and cup | n | **nn** | 10 of 10 (ennuiz, ennemys, bonne, donnassent ...); *honnestes*, *tiennent* under the gloss |
| bar with an arch | m | **mm** | 2 of 2 (commission); *homme*, 22 October |
| double epsilon, two loops | u | **uu** | *trouué* twice, *trouuant*, *trouuez*, *nouuelles* (gloss), *euure* |
| h with a barred stem; tall hook with a loop; double epsilon, three loops | ff, ss, rr | same | as before |
| H | p | **pp**, probably | one place, *apporter* under the 22 June gloss |

Tomokiyo's table sets six of these signs apart in its last row (under f, l, m/n, s and u) without saying why. Outside check: with ll and uu in `key_p21.tsv`, Brice Dudout's decoder (`verify_dudout_20261114.py`) gives *trouuez* and
*allee* on 16 June, where it used to miss a letter in each.

On 30 June the sign is the uu one in "que j'eusse e-uu-r-e faicte": *euvre faicte*, not Scheurer's *eu refaicte*.

New files: `texts/30jun1529_decode.txt` and `texts/17oct1529_decode.txt` (key output, unedited), `check_marks.py` (compares a reading with the key output and counts the cipher words and the marks). The `reading_review`
blocks written by the author of the readings are removed.
