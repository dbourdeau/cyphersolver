# vatlat3102: Quaestiones Bernardi cum suis responsibus, Vatican Library, Vat. lat. 3102, ff. 28r-28v

Status: read in part (key recovered; every remaining gap is blocked from outside on the single surviving copy).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Count: 35 of 43 cipher words (81.4%) come straight from the key verbatim (247 of 296 cipher signs in exact words; 295 of 296 signs mapped across 18 distinct signs).** From the image shapes alone before resolving two context-disambiguated signs (`serenisimam` sign 6, `distillato` sign 5), 33 of 43 words (76.7%) read verbatim (or 32 of 43, 74.4%, if the expuncted `h` correction in `28v-01 animatio` is also treated as doubtful). All eight remaining words are blocked from outside on this unique 14th-century witness: five clear scribal omissions or slips (`a[l]bugo`, `arb[o]ris`, `genera[t]ur` twice, `[a]lbus`), one suspended medieval abbreviation (`sereniss[ima]`), one uncertain four-sign form (`sies`, likely `s[c]ies`), and one unresolved six-sign word (`g 3 t ? d l`). `python3 decode.py --check` reproduces every count and file.

[Reading](reading.md) · [English](translation.md) · [Key](key.tsv) · [Word by word](words.tsv) · [Transcription](transcription.txt) · [Key output](decryption.txt)

## The document

Vatican City, Biblioteca Apostolica Vaticana, [Vat. lat. 3102](https://digi.vatlib.it/view/MSS_Vat.lat.3102), ff. 28r (column b) and 28v (lower addition; cited under the older foliation ff. 27r–27v in Bischoff 1954). The manuscript is of the 14th century and contains Roger Bacon's *Perspectiva* ending immediately above our text (`Explicit perspectiva fratris Ro. Baconis`, f. 28r col. b). Directly below it, a 14th-century cursive hand adds twelve alchemical questions (*Incipiunt questiones Bernardi cum suis responsibus*) with a marginal reference mark leading to the answers on f. 28v. No images are copied into this repository (images are copyright of the Biblioteca Apostolica Vaticana and were consulted via the public DigiVatLib IIIF viewer).

## What was happening

Medieval Latin alchemy frequently framed the preparation of the philosophers' stone through the allegory of the *philosophical egg* (*ovum philosophorum*), incubated in gentle steady heat (*in stabulo equi*, horse-dung bath, or covered juniper embers) until the white elixir (*pullus albus*, silver-making tincture) and red elixir (*pullus rubeus*, gold-making tincture) are generated. Here, twelve numbered questions attributed to "blessed Bernard" (*beatus Bernardus*) ask about the vessels, earths, sealing of the shell (*apertura*, *foramen*), distillation of *aqua serenissima* and *aqua vitae* through an *alembic*, and incubation of the white and red chicks, while the answers on f. 28v key the materials to letter labels (`a–g`), non-alphabetic alchemical ideograms (`#`, arrow, crown), and juniper charcoal and ashes (*carbonum cum cineribus ianiperi*).

## How the cipher works

The scribe hides 43 key alchemical and allegorical nouns, adjectives, and verbs inside plain Latin prose using a systematic 18-sign monoalphabetic substitution based on vowel displacement with collision avoidance:

| Group | Plain | Cipher sign | Description |
|---|---|---|---|
| **Vowels** | `a, e, i, o, u/v` | `c, d, l, r, 8` | Each vowel is shifted onto a Latin letter or `8` (`u/v` sometimes open-topped like `6`) |
| **Displaced consonants** | `c, d, l, r, s` | `J, z, 3, R, y` | Consonants displaced by the vowels (plus `s`, which resembled round `8`) receive distinct graphic signs: square-top `J` = `c`, flat-top `z` = `d`, tall wavy `3` = `l`, descending hook `R` = `r` (contrasting with short round `r` = `o`), looped descender `y` = `s` |
| **Plain consonants** | `b, f, g, m, n, p, q, t` | `b, f, g, m, n, p, q, t` | Left unchanged |

Word boundaries are preserved. Double letters are written twice (though medieval orthography alternates single and double consonants: `galine`/`gallina`, `serenisimam`, `allembicum`, and `ianiperus`/`ianiperi` for *iuniperus*).

One worked word (f. 28r, Q6, `rubicundissimum`, with superscript `l` inserted over a caret by the scribe):

| Sign | `R` | `8` | `b` | `l` | `J` | `8` | `n` | `z` | `l` | `y` | `y` | `l` | `m` | `8` | `m` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain | `r` | `u` | `b` | `i` | `c` | `u` | `n` | `d` | `i` | `s` | `s` | `i` | `m` | `u` | `m` |

## Prior work

Bernhard Bischoff, "Übersicht über die nichtdiplomatischen Geheimschriften des Mittelalters," *Mitteilungen des Instituts für Österreichische Geschichtsforschung* 62 (1954), p. 6, no. 18, notes `Vatic. Lat. 3102 (saec. XIV) fol. 27r, 27v` in the alchemical *Quaestiones Bernardi* ("außer alchimistischen Symbolen chiffrierte Wörter, mit Zeichen für c, d, r") and cites William Romaine Newbold, *The Cipher of Roger Bacon* (Philadelphia, 1928, ed. R. G. Kent), Chapter XVI ("The Vatican Document", pp. 144–165, Plates XXVII–XXVIII), and John Matthews Manly, "Roger Bacon and the Voynich MS," *Speculum* 6 (1931), pp. 345–391.

We verified Newbold (1928), Ch. XVI directly from the open copy on Internet Archive (`bwb_P8-BYE-831`, pp. 144–165): Newbold reproduces ff. 28r–28v (old foliation ff. 27r–27v) as Plates XXVII–XXVIII, explicitly calls the enciphered words **"meaningless letter-groups"** (pp. 144, 148, e.g. reading `galine` as `gtzlnd`), and does **not** recognize or solve the 18-sign substitution cipher (instead feeding the Latin of f. 28r into his discredited anagrammatic Bacon-cipher method to read a purported treatise on Ramon Lull). Manly (*Speculum* 6, 1931, pp. 345–391) dismantled Newbold's Bacon-cipher method; because *Speculum* 6 (1931) is paywalled on JSTOR and not open on archive.org, we could not inspect Manly's full text to check whether he gave the substitution key for Vat. lat. 3102. Accordingly, prior publication of the substitution key remains recorded as `unknown` in `profile.json` and no first-break claim is made.

## Checks

- **Second blind AI pass:** A second AI pass transcribed and decoded all crops of ff. 28r–28v from the images alone, without seeing our notes, key, or readings. It recovered the same 18-sign key, spotted one enciphered word (`distillat`, f. 28r Q6) omitted in our first draft, caught five scribal omissions/slips (`abugo`, `arbris`, `generaur` twice, `lbus`) and the medieval spellings `ianiperus`/`ianiperi` and `carbonum`, and confirmed both open words on f. 28v (`g 3 t ? d l` and `y l d y`). Every discrepancy was re-checked on enlarged native-resolution crops from DigiVatLib.
- **Mechanical replay:** `python3 decode.py --check` confirms 35/43 exact words (81.4%), 8 holes, and 296 total cipher signs; `python3 docs/_replay.py vatlat3102 --check` confirms 0 unmarked differences between `key.tsv` on `transcription.txt` and `words.tsv` / `reading.md`.
- **Statistical controls:** `python3 control.py` (5,000 random key permutations over the 35 straight-read words on `la-latlib-letters.txt`: real `-2.118` vs null `-4.522`, `sd 0.238`, `z = 10.10`, `0/5,000` exceedances, `p = 0.0002`; standalone disjoint classical Latin fallback: real `-2.530` vs null `-3.411`, `sd 0.076`, `z = 11.56`, `0/5,000`, `p = 0.0002`) and `python3 docs/_validate.py vatlat3102` (`247` read tokens, `18` types, `la-letters` order 4: reading `-2.100` vs random keys `-6.585`, `z = 5.6`, `p = 0.005`, `n = 200`, and shuffled refit mean `-3.697`, max `-3.568`, `z = 15.9`, `n = 6`; **verdict: pass**).

## Transcription doubts

- 28r-07 (aquam) - read: 8 inserted superscript between q and c; checked: image (DigiVatLib native scan), decode, second blind AI transcription
- 28r-08 (serenisimam) - read: sign 6 as l (curves right into y, close to b; key and Latin uniquely fix l); checked: image, decode, second blind AI transcription
- 28r-10 (rubicundissimum) - read: l inserted superscript over caret before y y l m 8 m; checked: image, decode, second blind AI transcription
- 28r-12 (abugo for a[l]bugo) - read: abugo (3 omitted by scribe; counted as hole); checked: image, decode, second blind AI transcription
- 28r-14 (arbris for arb[o]ris) - read: arbris (descending hook R written for short r; counted as hole); checked: image, decode, second blind AI transcription
- 28r-21 and 28r-24 (generaur for genera[t]ur) - read: generaur (t omitted by scribe in both occurrences; both counted as holes); checked: image, decode, second blind AI transcription
- 28r-23 (lbus for [a]lbus) - read: lbus (initial c omitted by scribe; counted as hole); checked: image, decode, second blind AI transcription
- 28v-01 (animatio) - read: animatio (scribe wrote h and expuncted its right arch with a dot beneath to leave l); checked: image, decode, second blind AI transcription
- 28v-09 (g 3 t ? d l) - read: open hole (sign 3 looks like t, sign 4 like f or l, giving gltfei/gltlei); checked: image, decode, second blind AI transcription
- 28v-10 (distillato) - read: sign 5 as l (crossed by t-bar, giving an f-like appearance; key and Latin uniquely fix l) and signs 6-7 as tightly paired 3 3 (resembling a single wide 3 for distilato at low zoom, but 5x zoom resolves two parallel upper hooks and two descending tails matching 28v-11 allembicum and 28r-06 distillat); checked: image, decode, second blind AI transcription
- 28v-12 (y l d y) - read: sies (initial sign is looped y, not flat-top z; probable medieval s[c]ies or archaic sies; counted as hole); checked: image, decode, second blind AI transcription
- 28v-14 (y d R d n l y y) - read: sereniss (suspended medieval abbreviation for sereniss[ima]; counted as hole); checked: image, decode, second blind AI transcription
- f. 28v clear prose after *si male* (`Hoc`) and after *quasi mortuum* (`ut conseruet d[iutius]`) - read: after `si male` stands an ornate double-barred initial + `oc`/`or` (`Hoc`, possibly `{signum} or[...]`) before the virgule `/` and `aqua`; after `quasi mortuum` stands `u3` (`ut`/`uidelicet`) `conseruet` followed by a heavily abbreviated word beginning with uncial `d-` before `Explicit prima` (read tentatively as `d[iutius]`); checked: image (2.8× adaptive-threshold zoom)

## Remaining gaps

All eight holes occur on this unique consulted 14th-century witness, and no parallel clear copy of the *Quaestiones Bernardi* has been located:

- `28r-12` `a[l]bugo` (`c b 8 g r` -> `abugo`) - blocker: needs-physical-access; scribal omission of `3` (`l`) on the only consulted witness.
- `28r-14` `arb[o]ris` (`c R b R l y` -> `arbris`) - blocker: needs-physical-access; scribal slip writing descending `R` (`r`) for short `r` (`o`).
- `28r-21` and `28r-24` `genera[t]ur` (`g d n d R c 8 R` -> `generaur`) - blocker: needs-physical-access; scribal omission of `t` in both occurrences.
- `28r-23` `[a]lbus` (`3 b 8 y` -> `lbus`) - blocker: needs-physical-access; scribal omission of initial `c` (`a`).
- `28v-09` `[?]` (`g 3 t ? d l` -> `glt?ei`) - blocker: illegible; 6-sign cipher word after `#` has an ambiguous 4th sign (`f`/`l`) and does not decode to a recognizable Latin word; a second manuscript witness of the *Quaestiones Bernardi* is needed.
- `28v-12` `s[c]ies` (`y l d y` -> `sies`) - blocker: needs-physical-access; uncertain four-sign word (`sies` for *scies* or subjunctive *sies*); a second witness would settle the intended form.
- `28v-14` `sereniss[ima]` (`y d R d n l y y` -> `sereniss`) - blocker: needs-physical-access; truncated medieval suspension on the manuscript.

## Escalation

- [x] siblings: inspected surrounding folios of Vat. lat. 3102 (ff. 27r–29r); the cipher occurs only in the *Quaestiones Bernardi* addition on ff. 28r–28v.
- [x] clear-pages: no clear copy or interlinear gloss survives on ff. 28r–28v.
- [n/a] known-keys: the 18-sign vowel-displacement key is specific to this passage and recovered in full from the text.
- [x] print: checked Bischoff 1954 no. 18 and verified Newbold 1928 Ch. XVI (archive.org `bwb_P8-BYE-831`, pp. 144–165), who calls the cipher words "meaningless letter-groups" and does not read them; Manly (*Speculum* 6, 1931, pp. 345–391) is paywalled on JSTOR and not open on archive.org. No online clear edition of *Quaestiones Bernardi* was found.
- [x] key-rebuild: all 18 signs are fixed across multiple words (minimum 2 occurrences for `f`, 4–36 for all others).
- [x] retry: every doubtful sign and scribal slip was re-checked on native-resolution crops and against a second blind AI pass.

## Credit

- **Bernhard Bischoff (*MIÖG* 62, 1954, p. 6, no. 18):** catalogued the cipher in Vat. lat. 3102, ff. 27r–27v (modern ff. 28r–28v), citing Newbold (1928) and Manly (1931).
- **Andrew Beling (ajbeling), with AI agents (29 December 2026):** full transcription from DigiVatLib scans, 18-sign key table, mechanical replay, statistical validation, reading, and English translation. No person has checked the images or the reading.
