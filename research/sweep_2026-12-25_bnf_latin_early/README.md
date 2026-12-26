# BnF early Latin manuscripts sweep (25 Dec 2026)

Goal: ciphertext of the 5th to 9th centuries in the BnF Latin collections (Latin, Nouvelles acquisitions latines). Claude session,
model claude-opus-5-6. Catalogue terms, Bischoff 1954 read in full, and a pilot of targeted paging (12 books). Three rows in
`candidates.json`; nothing merged, vetted or promoted.

## Rows, best first
1. **Latin 7503 f. 92v** (Fleury, codex c. 820-850): 25 Roman numerals above a title, each the place of a letter in the alphabet.
   Bischoff read it in part. A fuller reading is proposed below.
2. **Bischoff no. 59**, "Nouv. Acq. Lat. 1489, f. 1r": "Salomon dyaconus et monacus" and about eleven signs, *ungelesen*. The one BnF
   piece of the period he calls unread. **The shelfmark is wrong**: NAL 1489 is a 15th-century paper Gui de Chauliac. Not located.
   First leaves of NAL 1442, 1448, 1490 and 1589 viewed: not there.
3. **Latin 12048 f. 264r** (Gellone Sacramentary, 8th c.): red line "ANNI D" and about seven odd signs. Bischoff: "probably" D(e)o gratas.

## Latin 7503 f. 92v, proposed reading
Read by eye from the colour scan (`btv1b52515976c`, view 190), 23-letter alphabet, i = 9, k = 10, t = 19, u = 20:

| no. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| numeral | viiii? | viiii | iii | iiii | viii | xii | viii | xviii? | viii | xviiii | xii | v |
| letter | (h) | i | c | d | h for i | m | h for i | s? | h for i | t | m | e |

| no. | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| numeral | vi | xvii | i | xviiii | v | xvii | xii | v | xx | xv + iii above | [x]vii? | i | xii |
| letter | f | r | a | t | e | r | m | e | u | s | ? | a | m |

**hic dimisit me frater meus ?am**, "here my brother left me ...". Bischoff has "hic dh.mh.pht me frater me ..... ga .... m".
What it rests on: nos. 5, 7 and 9 are written viii (h) where the sense needs viiii (i), the same slip three times; no. 8 is written over a correction (xviii or
xviiii: dimisit or dimittit); no. 1 looks like viiii but h is wanted. No. 23 is rubbed (r, s or i; "iam" would suit). It stands where the second
part of the Priscian begins, so a scribe's or reader's note about a colleague leaving is plausible. One reader, one session: a proposal, not a tested reading.

## Read already
| Shelfmark | What it is |
|---|---|
| Latin 2772 f. 62v | Bischoff: saec. X; BnF: codex early 9th c. Verse solution of the thirty-counters (Josephus) puzzle in four mixed systems. Read by Bischoff p. 22 n. 21 ("Bis duo sint albi post illos quinque nielli ..."). The count is by nines (4 white, 5 black, 2-1, 3-1, 1-2, 2-3, 1-2, 2-1), which fits his text |
| Latin 2824 f. 93v | Psalm 70:1-2, x to l for the vowels, Spanish hand, 9th c. (Bischoff no. 132). Seen |
| Latin 974 f. 110v, f. 25v | "Joseph diaconus scripsit ..." (next consonant for vowel, seen); "Stephanus" with two Aethicus letters (not viewed) |
| NAL 1443 f. 190v | Six-line subscription in place numbers written as dots, "Electus quamquam indignus levita scripsit ..." (Bischoff no. 142; not viewed) |
| Latin 4841 f. 32r, 528 ff. 77v and 83v, 11505 f. 213v | alphabets and sign lists, not ciphertext (not viewed) |

## Too late for this sweep, not viewed unless said
Latin 2335 f. 106 (11th c. note "en cryptographie", no reading in the notice; leaf seen at low resolution only), Latin 3528 f. 119v ("deux exemples de
cryptographie à résoudre", undated here), Latin 3277, 3236, 3516, 1366, 1306, 10207 (indexed under cryptography). Latin 9389 f. 223v (15th c., read), 1877 f. 12v
(key), 1993 f. 1 (14th-15th c. pen trials), 9666 (11th c. runic alphabet), 12971 f. 1 (seen in the 23 Sept 2026 scan), 229 (12th c. key).

## Paging pilot
First four and last five leaves, about 620 px a page, so a single short word in a margin could be missed.
Latin 2706 (film), 4404, 9427, 10910, 12048, 13246, 17655; NAL 1063, 1575, 1619, 1740, 2061. **No cipher.**
Latin 9427's first four labelled leaves are modern, so its opening was not checked. One thing for a specialist: Latin 10910
(Fredegar) f. 184v has two or three lines of signs among pen trials, probably Tironian notes or cursive; f. 184r is the known Lucerius note (715).

## Routes
- Bischoff, "Übersicht über die nichtdiplomatischen Geheimschriften des Mittelalters", MIÖG 62 (1954): https://www.mgh-bibliothek.de/dokumente/b/b023446.pdf (image scan, no text layer).
- BnF Archives et manuscrits: use single words. "écriture cryptographique" returns 0 although a notice contains it. Terms that worked: cryptographie, cryptographique,
  cryptographiques, cryptogramme, cryptogrammes, runique. "tironiennes": 94 hits, shorthand, not followed up.
- `openapi.bnf.fr`: full pages take about 4 s; a run of manifests was refused once and worked minutes later, so two at a time with a retry.
- Scripts: `shelfmark_lookup.py`, `contact_sheet.py`, `first_last_leaves.py`.

## Not done
- **Paging of the rest**: the pilot took 12 books. Lowe's *Codices Latini Antiquiores* V and Bischoff's *Katalog* III give the full lists.
- The right shelfmark of Bischoff no. 59: the 1981 reprint (*Mittelalterliche Studien* III, 120-148) or *Katalog* III.
- DECODE, Tomokiyo and Lasry for the three rows; literature on Latin 7503.
- Greek books before 900, Coptic, and papyri.
