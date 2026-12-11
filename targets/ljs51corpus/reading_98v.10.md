# 98v.10 (f. 98v l.10-13, catalogue 3942): a proposed reading, not adopted

Status as of 4 Dec 2026: **a proposed reading found by a model-run search and checked by a second model session. No Arabist and
no person has checked the Arabic of the last line, and no written solution exists to compare with.** The outcome stays "not
solved": the key below is not adopted in `keys_eye/98v.10.json` ("key": {}), and the class of the target does not move.
Two of the 17 shapes (S15 in خبرتها, S17 in the last verb) are unresolved, and five shapes occur once.

## The proposal (Daniel Bourdeau, 3 Dec 2026, from a Claude search session)

51 signs, 12 groups, labels of `keys_eye/98v.10.json`. One letter per sign, one sign per letter, 17 letters.

    S1 ل  S2 ي  S3 ف  S4 ر  S5 و  S6 ه  S7 م  S8 ا  S9 ض  S10 ط  S11 ج  S12 ع  S13 ت  S14 ق  S15 خ  S16 ب  S17 ث

Decoded (reproduced here from the by-eye record with this key, 51 of 51 signs):

    لي · فروه · لم · ارضها · طولا · جعلت · عرضها · عتيقه · خبرتها · فاعجب · ور?ت · ارضها

Four lines of short rajaz, rhyming a a b a:

    لي فروةٌ لم أرضَها / طولاً جعلتُ عرضَها / عتيقةٌ خبرتُها / فاعجبْ ورثتُ (or وردتُ) أرضَها

"I have a fur cloak I was not pleased with; I made its width into length. It is old and I have tried it. So marvel: I have
inherited (came to) its ground." The compiler's own verse, by his words on line 9 (من نظمي), so no outside copy is expected.

The first proposal for the last verb, رثّت ("its ground has worn thin"), was Claude's later choice for sense. It is
withdrawn: it fails the rhyme (below).

## Evidence as reported (not re-measured here: the scripts and controls, `solve_98v/`, are not in the repository yet)

- A letter 5-gram search scored the reading -174.7 (with وردت in group 11). None of 100 shuffles that kept groups 4, 7 and
  12 scored as well: 60 in one test (300 search runs each; best shuffle -178.5), then 40 new ones (best -178.7 against 1,200
  runs for the real cipher). A rival key scored -175.4 on the real cipher, and a variant search allowing shared letters put a
  different text first (-176.4). On 24 known verses the same search got 9 at least 90% right, so the score alone does not settle it.
- Blind model checks: a separate Claude session rated six unlabelled strings (this one 7 and 6 out of 10, the others 0 or 1);
  a second, designed after the reading was known, rated 20 (real verse 8 to 10, this reading with وردت 6, a rival key 3, the
  best shuffles 1 to 3). Both judges are models.
- The pattern: groups 4 and 12 are identical and group 7 differs only at its first sign (أرضها / عرضها / أرضها); S6 S8 is ـها four times.

## Check by Brice Dudout (comment of 3 Dec 2026 08:24 UTC, PR 1184)

A separate Claude session that had not seen the proposal transcribed the four lines from the 2339 x 2959 px image of f. 98v
(the size of the OPenn master 0084_0201); Dudout mapped its labels to ours and checked every difference on the image.
**This is another model's review; no Arabist has checked it.**

- Signs and groups hold: the same 51 signs and 12 words. Three differences went back to our labels on zoom: S5 is one sign
  (all three occurrences have the inner stroke); S9 in group 7 is the two triangles (the left one filled with ink), and its
  detached dot has no match under groups 4 and 12; there is no divider at the ends of lines 11 and 12 (a count of 14 groups
  comes from cutting there). The last sign of line 11 (S13) is faint, with the shape of the other S13s.
- Words in every group; ة is written with S6 (فروه, عتيقه) and ت always with S13.
- Metre: each line two feet of rajaz (mustafʿilun x2; mustafʿilun mafāʿilun; mafāʿilun x2; the last the same with وردتُ).
  Line 3 not rhyming is normal for two verses of short rajaz (a a b a). أرضها in lines 1 and 4 is a pun (jinās tāmm: the
  verb from رضي, then a noun), not a repeated rhyme word (īṭāʾ). Line 2: جعل takes two objects, طولاً is the second, fronted.
- **رثّت fails.** It makes أرضها the subject, so the rhyme letter takes ḍamma where lines 1 and 2 have fatḥa (iṣrāf), and it
  spoils the pun. ورثتُ and وردتُ keep the fatḥa and both scan.
- **S17 (ث or د) is unresolved**; ورُحتُ also scans without better sense. With ورثتُ a rare sense of أرض ("shivering, ague",
  Lisān al-ʿArab s.v. أرض, citing Ibn ʿAbbās) could give the joke of an old fur that no longer warms: his guess, not a reading.
  With وردتُ the close is weak ("I came to its land" does not follow from a coat).
- **S15 (خ / ص / س) is unresolved**: صبرتُها ("I put up with it") and سبرتُها ("I tested it") scan like خبرتُها; none of the letters is in the key.
- S7 (م) is safe (لن would need أرضى and break the metre); S10 (ط) and S14 (ق) fit best but occur once each.
- One sign per letter is an assumption: other LJS 51 ciphers use two shapes for ا.
- No outside copy known to him; line 9 calls it the compiler's own verse.
- His advice: publish the last verb as unresolved.

## State and what is open

- Read bar: not met. The unresolved S15 and S17 words and the five singletons (S7, S10, S14, S15, S17) rest on sense, metre and
  the score; under the 19 Nov rule only sure words count, and the last verb is not sure. The target class and method are unchanged.
- Open: S17 (ث / د); S15 (خ / ص / س); a check of the Arabic of lines 2 and 4 by an Arabist; whether أرض is natural for the
  fabric of a fur; a copy of the verse elsewhere (a search of the poetry corpus the way 12v.8 and 12v.11 were found);
  publishing the scripts and controls (`solve_98v/`).
