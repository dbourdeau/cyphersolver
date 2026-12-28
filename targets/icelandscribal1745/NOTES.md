# icelandscribal1745: scribal cipher notes in Icelandic manuscripts on handrit.is, 1684-1849

Status: read in part, open avenues. **178 of 202 signs** in the six counted documents (88.1%) by the strict count, **127 of 202** (62.9%) from the image alone. By cipher words, the unit the README's open-avenues tier names, the same six documents give **39 of 53** (73.6%), under its 80%: the tier is reached only with the sign as the unit. Whether signs may be the unit for these short name notes is put to the maintainer (#4594); if words are the unit, the status becomes *in progress*.

Seven documents in six manuscripts of Landsbókasafn Íslands, all seen on handrit.is. Each is a short scribe's note written in cipher: a signature, a colophon, an owner's note, the end of a verse.

ÍB 45 4to 348r is not read. It is under the 60% floor, so it is left out of the count, as the README's open-avenues tier requires (rule 2). Counting it, the figure is 178 of 210 (84.8%). See *Scope* for why it stays in this target.

[Transcription](transcription.tsv) · [ÍB 45 transcription](transcription_ib45.tsv) · [keys](keys/) · [decryption](texts/decryption.txt) · readings and translations in [texts/](texts/) · [checks](verification/README.md)

## Documents and readings

| Document | Date, scribe (handrit.is record) | System | Reading | Signs: context / image | Words |
|---|---|---|---|---|---|
| Lbs 526 I-VI 8vo f. 137v | 1781, Jón Guðmundsson | standard runes | Jón Guðmund[s] son | 13/14 / 4 | 2/3 |
| ÍB 25 8vo ff. 2v and 4v | [1850?], "[Jón Jónsson Borgfirðingur?]" | Greek letters + runes | ritaði Jón, Jóns son | 20/20 / 9 | 6/6 |
| JS 61 4to f. 42r and signatures | 1849, Björn Björnsson í Görðum | number alphabet a=1 without j | the rest of a verse; B.B.S., B.B. | 50/50 / 36 | 23/23 |
| Lbs 2121 4to f. 65r | 15 Nov 1745, Jón Steingrímsson | the manuscript's rune row (line A); Lbs 4858 Yraletr (line B) | Byrjuð þann fimtanda [n]ovembe[r]. Anno 1745. Jón Steing[r]í[+]msson (sign 12 extra) | 39/47 / 31 | 3/7 |
| Lbs 2121 4to f. 115v | 1741-45, Jón Steingrímsson | the manuscript's rune row | Jón [S]tein[g]rím[ss]on á þe[ss]a [sögu]bók með rjettu o[g] hefur [h]ana [s]já[l]fur [s]krifað | 48/61 / 39 | 5/12 |
| Lbs 1304 8vo f. 44r | 1821, Tómas Jónsson | Lbs 4858 Yraletr | Tóma[s] Jóns[son] | 8/10 / 8 | 0/2 |
| ÍB 45 4to f. 348r | 1684, "[Styr Þorvaldsson]" | not found | not read | 0/8 / 0 | not counted |

The unit is the sign, a letter or a number: these notes are names and short phrases. Words are given for comparison. In the Lbs 2121 notes the word figure is low because the few values fixed in one passage only (s, g, l) recur in many words. Brackets mark letters that are not counted.

Translations:
- Lbs 526: "Jón Guðmundsson".
- ÍB 25: "written by Jón, Jón's son".
- JS 61: "Markús longed to find the maiden, wrapped in her desire; she was a woman … wrapped in comb-skin (?)". The sense of one phrase is unclear.
- Lbs 2121 65r: "Begun the fifteenth of November, 1745. Jón Steingrímsson".
- Lbs 2121 115v: "Jón Steingrímsson owns this saga book by right and has written it himself".
- Lbs 1304: "Tómas Jónsson".

## Counting (strict)

`python3 scripts/recount.py`. A sign counts when the named key gives it. Holes:
- lost or illegible signs;
- key output that makes no word;
- writer's slips;
- values fixed only by the record's name in the same passage (crib only);
- values recovered only inside the same passage.

Two columns:
- **context:** Andrew's rule of 26 Dec 2026. A doubtful sign counts when the image allows only a few shapes, listed before decoding; the key is independent of the passage; and only one shape makes sense.
- **image:** context minus every sign whose image allows a shape of another value. This uses the alternatives in our transcription, in the blind copy and in the checker's copy.

The README's own standard points both ways:
- "Doubtful signs are checked, not carried" (20 Nov 2026: image, decoded text in context, independent transcription) supports the context column.
- "Only sure words count as read" (19 Nov 2026) and the sign-check entry point to the image column.

So both are given.

## Per document

### Lbs 526 I-VI 8vo f. 137v (viewer image 283)
- **Record:** "Skrifaðar á Skildinganesi anno MDCCLXXXI [hér aftan við er villuletur, líkl. nafn skrifara]".
- **Signs:** `ᛁ ᚮ ᚿ / ᚵ ᚢ ᛑ ᛘ ᚢ ᚿ ᛑ RING_FOOT / ᛋ ᚮ ᚿ`.
- **Key:** standard runes (`keys/runes_standard.md`).
- **Blind copy:** the same shapes. The blind reader reached "Jón Guðmund[?]son" on its own.
- **Doubts:**
  - ᚮ or ᛂ;
  - ᚿ or ᛚ;
  - ᛑ or ᛐ;
  - 2.1: ᚵ, ᚴ, ᚠ or ᚦ.
  - In each case only one shape gives the name.
- **2.8 (staff with a loop at the foot):** no value in any outside rune row. It is *s* only by the sense, so it is a hole. The same shape is *s* in Lbs 2121 115v, but there too the value is fixed only inside that passage.

### ÍB 25 8vo ff. 2v and 4v (images 3, 7)
- **Record:** "Aftan við eru upplýsingar um skrifarann með villuletri".
- **Signs:** two witnesses that agree sign for sign: `ritaði Ιων | ᛁᚮᚿᛋ | σων` (on 4v the last word is `σ̃ον`).
- **Keys:**
  - Words 1 and 3: Greek letter values. Icelandic scribes used them for Icelandic words; cf. Lbs 319 8vo.
  - Word 2: standard runes.
- **Reading:** ritaði Jón, Jóns son. The blind reader read the runes "Jóns" on its own. It took words 1 and 3 for Latin cursive ("/wr", "s̃ar").
- **Doubts:** ν or r (a Latin r gives no word); the vowel of word 3 (ω, o or a); Ι or l; ᚿ or ᛚ.
- The reading fits the record's guess (Jón Jónsson) but does not prove that the writer is Borgfirðingur.

### JS 61 4to f. 42r (image 84); signatures on images 79, 85, 117
- **Record:** "Afgangurinn af vísunni er með dulmálsletri". The record also reads the signature "2.2.18." as "B.B.s. (Björn Björnsson?)". It gives "2.2. [eða D].18." for 42r and marks the initials of 42v and 58v as cipher. **The signature reading is the cataloguer's; the verse is read here.**
- **Signs:** `[clear: Markús finna fýsti snót, Fryg-] 7.4.1.17. S9.13̄.9. U1.6.9.13̄. Sú U1.17. k21.9.13̄= / 1. u12̄. k21.1.4.1.17. m14.18. K1.12̄.2.1. S10.9.13= / 9. U1.6.9.13.13. — 2.D.18.`
  - 38 numbers, plus 12 in the signatures: 2.2.18 (image 79), 2.D.18 (42r), 2.2. (42v), 2.2. and 1+1.1+1 (58v).
- **Key:** a=1 without j (`keys/number_alphabet.tsv`). It was chosen among the standard variants by fit (`scripts/decode.py --variants`).
  - Some initials stay in clear: S, U = v, k, m, K.
  - 13̄ = nn; 12̄ is the m-stroke.
- **Reading, as the cipher gives it:** "gðar sinni vafinn, sú var kvinna um kvaðar mós kamba skini vafinn".
  - The g of "Fryg-" is repeated across the line break.
  - "skini" has one n; the standard spelling is "skinni".
- **Doubts:**
  - the first number, 7 or 4;
  - 9 or g, in 7 places;
  - 6 or b, in 2 places;
  - U or C;
  - 1 or a struck 4 in "var";
  - how to split "m1418";
  - "D", which is the looped 2 of image 79.
  - Each has one sensible shape.
- Image 79 has "Endað 18/3 1849 B.Bjarnason" in clear. The record places that on 37v, so the folio of image 79 is not settled. B.B.S. fits Björn Bjarnason as well as Björnsson.

### Lbs 2121 4to ff. 65r (image 128) and 115v (image 231)
- **Record:** title "Sögubók"; scribe Jón Steingrímsson.
  - His name stands in clear after the texts on 28r, 63v and 94r, and on 108r ("Jón Steingrímsson með eigin hendi").
  - The bracketed "J[ón] S[teingríms]son" expands one J.S. signature (109r).
- **The cipher gives the same name.** It served as a crib; it is not an identification.
- Whether the scribe is the priest Jón Steingrímsson (1728-91), who was at the Hólar school from about 1744, is not established here.
- The Fraktur verse lines on both leaves are clear text and are not counted.
- The "four cipher numerals" read on 65r in an earlier survey of ours are the Fraktur capitals ANNO, with the year 1745 written small beneath.
- **65r line A:** `B ᛁ R ᛁ ARCH_FOOT SEVEN THORN_M PI_A LAMBDA LAMBDA FEOH ᛁ ᵖˢⁱ T PI_A LAMBDA SEVEN_BAR PI_A | LAMBDA_M STAFF_BAR2L ARCH_FOOT RING_MID PSI B RING_MID [?]`, 26 signs.
  - Row 18 of the frozen transcription is the staff of the Л before it, not a sign. A fresh capture without the cursor and the blind copy both show this.
  - Reading: **byrjuð þann fimtanda [n]ouembe[r]**.
- **65r line B:** `L þ M  R G C L M Z R L S N R R þ M`, then a faint 4-sign group.
  - Key: Lbs 4858 Yraletr. Reading: **ion steing[r]í[+]msson**: sign 10 stands for r but gives s, and sign 12 is an extra sign between í and m.
  - Sign 9 (Z, or T with a hooked foot) and sign 13 (N or Z) are doubtful.
  - Signs 10 and 12 give s and r where "grím" needs r and nothing: probably the writer's slip with the r↔s pair.
- **115v:** 61 signs. Reading: **[J]ón [S]tein[g]rím[ss]on á þe[ss]a [..]ubók með rjettu o[g] hefur [h]ana [s]já[l]fur [s]krifað**, followed by a monogram (JS).
  - The word before "bók" is proposed as **sögubók**: the record's title is "Sögubók", and the 108v preface begins "Þessa sögubók hefi ég saman skrifað".
  - Under the 26 Dec rule:
    - 1.23 (a ring-foot staff with a dot) is *s* only by a one-passage value, so it is a hole.
    - 1.24 is the ó-staff where "sögu" needs ö, a shape the image does not allow, so it is a hole.
    - g is not written.
    - 2.1 (arch-foot u, fixed on both leaves) counts.
- **The key of the rune row** (`keys/lbs2121_rune_row.tsv`), with the source of each value:
  - **Standard runes:** ᛁ, ᚮ, ᚿ, T, R, B, Ψ, ᚠ, ᚼ (six-armed star), K.
  - **Shape analogies, counted where the 26 Dec rule allows:**
    - ringed staff = e (dotted-i ᛂ);
    - one-bar staff = ó (one-branch ᚮ);
    - 7 with a bar = ð (dotted t);
    - mirrored P = þ.
  - **Recovered from non-crib words on both leaves:** Л = a; arch-foot = u/v; 7 = ð.
  - **Fixed in one passage only, not counted:** ring-foot s, dotted-P g, footed L = l, Λ = n.
  - **Crib only, not counted:** the diamond-foot s, from "Steingrímsson".

### Lbs 1304 8vo f. 44r (image 86)
- **Record:** Eiríks saga víðförla, colophon "Anno 1821", keyword Villuletur. Scribe Tómas Jónsson.
- **Signs:** after "Anno 1821.": `G þ n x ṡ  l þ m r ℛ`.
- **Key:** Lbs 4858 Yraletr. Reading: **Tóma[s] Jóns[son]**.
  - The table gives r for the final ṡ: a slip or a variant table, and a hole.
  - ℛ is an abbreviation flourish: a hole.

### ÍB 45 4to f. 348r (image 698): not read
- **Record:** "Villuletur: 348r", under the colophon "Anno 1684, þann 7. maii" of Þorsteins þáttur uxafóts. Hand I is "[Styr Þorvaldsson]" (bracketed); hand II is "[Sigurður Björnsson?]".
- **Signs** (`transcription_ib45.tsv`), set out as a cross:
  - row 1: `1? C D ʀ?`
  - row 2: `ɋ x ç`
  - row 3: `ꞓ`
  - The 1 may be t or ſ, and the ʀ is faded.
- **What was tried** (`keys/tables_tried_ib45.md`, `scripts/ib45_attempt.py`):
  - 84 tables: Lbs 4858 Yraletr; JS 149 fol. Ramvillingar; the Lbs 908 8vo 26v-27r villuletur column, viewed for this; every shift and atbash on three alphabets.
  - Every allowed shape and five reading orders.
  - Lbs 2306 8vo 1v and the rune rows are symbol alphabets and do not apply.
- **Result:** nothing fits. The only name fragment is "tyr", from shifts read in reverse, and it is chance: random sign sets give a four-letter name fragment in 4 of 20 trials.

## Scope
- **ÍB 45 4to 348r stays in this target and is not counted.**
  - It belongs to the same kind as the others: a scribe's cipher note recorded on handrit.is.
  - It is a different manuscript and hand, and the oldest note (1684). But so is every document here, and we did not want to remove the one we could not read in order to raise the figure.
  - Under the README's open-avenues tier, rule (2), a document under 60% is left out of the count, and the rest must reach 80%. By signs, the six others make 178 of 202 (88.1%), and none is under 60%. By words they make 39 of 53 (73.6%), under the 80%, and three of them (Lbs 2121 65r and 115v, Lbs 1304) are under 60%. With ÍB 45 counted, the figure is 178 of 210 (84.8%), and the tier would fail on the 60% floor.
- **Lbs 319 8vo ff. 138v-139v** (Icelandic in Greek letters, 1790s) is a separate lead and is not in this target. The display images are too small for its cursive signs, and full-resolution scans are needed.
- **Lbs 1977 8vo f. 30v** is catalogue entry 2583 and is not in this target.

## Transcription doubts
Each place with its alternatives, the reading, and the checks. The alternatives are also in `transcription.tsv` and in the blind copies in `verification/`.
- Lbs 526 1.1: ᛁ or ᛏ - read: ᛁ (j); checked: image, decode, transcription (blind copy)
- Lbs 526 1.2 and 3.2: ᚮ or ᛂ - read: ᚮ (ó, o); checked: image, decode, transcription (blind copy)
- Lbs 526 1.3, 2.6 and 3.3: ᚿ or ᛚ - read: ᚿ (n); checked: image, decode, transcription (blind copy)
- Lbs 526 2.1: ᚵ, ᚴ, ᚠ or ᚦ - read: ᚵ (g); checked: image, decode, transcription (blind copy, after a 6x zoom)
- Lbs 526 2.3 and 2.7: ᛑ or ᛐ - read: ᛑ (ð, d); checked: image, decode, transcription (blind copy)
- Lbs 526 2.8: loop-foot staff, no value in any table - read: [s], a hole; checked: image, decode, transcription (blind copy: 'not in the table')
- ÍB 25 words 1 and 3, last sign (4 places): ν or r - read: ν (n); checked: image, decode, transcription (second witness, blind copy)
- ÍB 25 word 3, vowel (2 places): ω, o or a - read: ω/ο (o); checked: image, decode, transcription (second witness, blind copy)
- ÍB 25 word 1, first sign (2 places): Ι or l - read: Ι (J); checked: image, decode, transcription (second witness)
- ÍB 25 word 2, third sign (2 places): ᚿ or ᛚ - read: ᚿ (n); checked: image, decode, transcription (blind copy)
- ÍB 25 2v word 2, second sign: ᚮ or ᛂ - read: ᚮ (ó); checked: image, decode, transcription (second witness, blind copy)
- JS 61 42r first number: 7 or 4 - read: 7 (g); checked: image, decode, transcription (blind copy, checker's copy)
- JS 61 42r digit 9 (7 places): 9 or g - read: 9 (i); checked: image, decode, transcription (blind copy, checker's copy)
- JS 61 42r digit 6 (2 places): 6 or b - read: 6 (f); checked: image, decode, transcription (checker's copy)
- JS 61 42r 'U' (3 places): U or C - read: U (v); checked: image, decode, transcription (blind copy, checker's copy)
- JS 61 42r 'var': 1 or a struck 4 - read: 1 (a); checked: image, decode, transcription (blind copy)
- JS 61 42r 'm1418': 14.18 or 1.4.18 or 14.1.8 - read: 14.18 (mós); checked: image, decode, transcription (blind copy, checker's copy)
- JS 61 42r signature 'D': D or a looped 2 - read: 2 (b), as the signature on image 79; checked: image, decode, transcription (blind copy)
- Lbs 2121 65r A 4: plain or dotted staff - read: i; checked: image, decode, transcription (blind copy)
- Lbs 2121 65r A 7: mirrored P (þ), q or d - read: þ; checked: image, decode, transcription (blind copy)
- Lbs 2121 65r A 9 and 15: ᚿ or K - read: ᚿ (n); checked: image, decode, transcription (blind copy)
- Lbs 2121 65r A 11: ᚠ, P or ᚴ - read: ᚠ (f); checked: image, decode, transcription (blind copy, same label as the 115v f)
- Lbs 2121 65r A 12a: small raised Ψ or an insertion mark - read: Ψ (m); checked: image, decode, transcription (blind copy)
- Lbs 2121 65r A 18: a sign or the staff of the preceding Л - read: staff of Л, no sign; checked: image (recapture without the cursor), decode, transcription (blind copy)
- Lbs 2121 65r A 19: Λ - read: [n], a hole (value fixed in one word only); checked: image, decode, transcription (blind copy)
- Lbs 2121 65r B 9: Z, or T with a hooked foot - read: T (g); checked: image, decode, transcription (blind copy)
- Lbs 2121 65r B 13: N or Z - read: N (m); checked: image, decode, transcription (blind copy: Z)
- Lbs 2121 115v 1.1: faint staff - read: ᛁ (J); checked: image, decode, transcription (blind copy)
- Lbs 2121 115v 1.11 and 2.9: plain or dotted staff (i or e) - read: i; checked: image, decode, transcription (blind copy)
- Lbs 2121 115v 3.2: ᚿ or K - read: ᚿ (n); checked: image, decode, transcription (blind copy)
- Lbs 2121 115v 3.12: K, or ᛁ + K - read: K (k); checked: image, decode, transcription (blind copy: I + C)
- Lbs 2121 115v 2.18, 3.8 and 3.15: ᚠ or ᚴ - read: ᚠ (f); checked: image, decode, transcription (blind copy)
- Lbs 1304 44r 1.5: ṡ - read: [s], a hole (Yraletr gives r); checked: image, decode

## Remaining gaps
- ÍB 45 4to 348r, 8 signs - blocker: too-short; no table we could reach fits, and eight signs with these alternatives are too few for a test. A table or a second note by the same hand would settle it.
- Lbs 2121 115v, the word before "bók" (proposed sögubók) - blocker: workable; the record title and the 108v preface support it. 1.24 is the ó-staff where ö is needed, and g is not written.
- Lbs 2121 115v, start of line 3 - blocker: illegible; torn edge.
- Lbs 2121 115v, the diamond-foot s (3 signs, crib only) - blocker: no-key-material; a second use of the sign outside the name would settle it.
- Lbs 2121, ring-foot s, dotted-P g and footed L (115v) and Λ = n (65r), values fixed in one passage only (8 signs) - blocker: no-key-material; another text in this rune row would settle them (the 110r verse initials and the 115r alphabet were not read for this).
- Lbs 2121 65r, the last sign of line A, signs 10 and 12 of line B, and the faint 4-sign group - blocker: illegible; a full-resolution scan. 10 and 12 are probably the writer's slip.
- Lbs 526 137v sign 2.8 - blocker: no-key-material; no outside rune row lists the loop-foot staff.
- Lbs 1304 44r, the final s and the abbreviation sign - blocker: illegible; a slip or variant table, and an abbreviation.
- JS 61 42r, the sense of "um kvaðar mós / kamba skini" - blocker: workable; this is a question of meaning, not reading: every word decodes.

## Escalation
- [x] siblings: the leaves next to each note and the other cipher notes named in the records were opened: JS 61 images 79, 85 and 117; Lbs 2121 65r and 115v together; ÍB 25 2v and 4v.
- [x] clear-pages: names in clear in the same manuscripts were used as cribs (Lbs 2121 28r, 63v, 94r, 108r per the record; JS 61 image 79). No clear copy of any note exists.
- [x] known-keys: every Icelandic table we could reach was tried on every note: Lbs 4858 8vo 15v, JS 149 fol. 221r, Lbs 908 8vo 26v-27r, Lbs 2306 8vo 1v, the standard runes, Greek values and number alphabets. The earlier scan's key leads for JS 61 and Lbs 2121 were followed up.
- [x] print: Hash 2017 (*Dark Letters, Illuminated*, Univ. of Iceland MA) lists the tables but not the cipher texts. No printed reading was found. The handrit.is records give the JS 61 signature reading (credited).
- [ ] key-rebuild: the one-passage values of the Lbs 2121 rune row need another text in the same row (the 110r initials and the 115r alphabet).
- [ ] retry: ÍB 45 with any further table that turns up.

## Open avenues
- Read Lbs 2121 4to 110r (verse initials) and 115r (an alphabet for verse initials) for a second use of the ring-foot s, dotted-P g, footed L and Λ. That would move up to 11 signs from hole to read.
- A full-resolution scan of Lbs 2121 65r and 115v, for the faint group, the last sign of line A and the torn edge.
- More villuletur tables for ÍB 45 4to: the remaining tables of Lbs 2306 8vo 1r-15v (58 entries), AM 247 8vo, AM 687 d 4to.
- A reader of Icelandic verse for "um kvaðar mós / kamba skini" in JS 61.

## Prior work
Checked on 27-28 Dec 2026:
- This repository: `gh search code` for villuletur, handrit, Lbs 526, Lbs 2121, JS 61, ÍB 25, Lbs 1304, Borgfirðingur, Steingrímsson and Guðmundsson finds nothing on these notes. handrit.is appears only in sweep notes as refusing scripts.
- The handrit.is records:
  - JS 61 reads its signature (credited above).
  - Lbs 2121 names its scribe in clear.
  - ÍB 25 guesses its scribe.
  - The others name the scribes and say "villuletur" or "dulmálsletur" without a reading.
- Hash 2017 catalogues the key tables, not these texts.

## Limits
- **Images and checks:**
  - All images are handrit.is display images, 1271-2032 px wide, viewed in a browser; no full-resolution scan was seen.
  - No person has checked the transcriptions or the readings.
  - The blind copies and the recount are by agents of the same model. An agent that built none of the package checked the counts, and they were corrected to the strict figure (`verification/README.md`).
- **The Icelandic word list** is not committed. Its recipe is the new source `is-1830-1920` in `lang/sources.json` (seven Gutenberg books and four Internet Archive OCR volumes of 1830-1920), so it misses many verse and older words. To build it: `python -m lang.corpora is-1830-1920` from the repository root; `docs/_check_reading.py` (and `scripts/decode.py --variants`, `scripts/ib45_attempt.py`) then build `lang/lexicons/is.json.gz` on first use (19,553 words; corpus SHA-256 50926275…4a9b90 on 28 Dec 2026). Without it the reading check gives the same verdicts and the same summary line, but names the Icelandic texts as Swedish, German or Italian.
- **The JS 61 key choice** is by fit among standard variants: 5 of 12 words in that list, against 0-2 of 12 for the other variants (`scripts/decode.py --variants`; 4 and 1-2 were given here before a rerun on 28 Dec 2026).

## Files and tools
- `transcription.tsv` and `transcription_ib45.tsv` are the frozen transcriptions (SHA-256 a407f44f… and 593b843f…, written before decoding). On 28 Dec 2026, after the review of #4594, only their first comment line, which named local capture folders, was changed to cite the handrit.is images; the frozen bytes are those of commit 271a43bdad2.
- `scripts/decode.py` decodes every note with the named tables; `--variants` compares the number-alphabet variants.
- `scripts/recount.py` gives the strict counts.
- `scripts/ib45_attempt.py` runs the ÍB 45 search, with its output in `verification/`.
- Python 3; no other software. `decode.py --variants` and `ib45_attempt.py` also need the Icelandic word list (above). The work was done by Andrew Beling with AI agents.
